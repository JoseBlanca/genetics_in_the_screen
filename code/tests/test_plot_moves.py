"""Tests of the plot moves (code/analysis/plot_moves.py). Each story is written as the coders write it."""

from collections.abc import Mapping, Sequence

import pytest

import plot_moves as M
from plot_moves import Move

type Item = dict[str, object]


def _person(pid: str, **values: object) -> Item:
    base: Item = {
        "id": pid,
        "kind": ["human"],
        "origin": "natural",
        "genetic_status": ["none"],
        "variant_origin": "not_applicable",
        "knows_origin": "not_applicable",
        "changes": [],
        "narrative_role": "supporting",
        "story_end": [],
    }
    return base | values


def _act(order: int, act: str, agent: str, patients: Mapping[str, str], **values: object) -> Item:
    """`patients`: id to role, with a `!` after the role of those harmed."""
    base: Item = {
        "order": order,
        "unit": M.WHOLE_WORK,
        "act": act,
        "agents": [agent],
        "instigator": ["none"],
        "agency": "intentional",
        "patients": [
            {
                "id": pid,
                "role": role.removesuffix("!"),
                "outcomes": [{"valence": "harm"}] if role.endswith("!") else [],
            }
            for pid, role in patients.items()
        ],
        "purpose": ["not_stated"],
        "motive": ["not_stated"],
        "technique": ["not_applicable"],
        "trait": ["none"],
        "by_heredity": "no",
        "defies": ["none"],
        "success": "achieved",
    }
    return base | values


def _relate(a: str, relation: str, b: str, known: str = "known") -> Item:
    return {"a": a, "relation": relation, "b": b, "known_at_start": known}


def _find(people: Sequence[Item], actions: Sequence[Item], relations: Sequence[Item] = ()) -> dict[Move, int]:
    facts = {
        "imdb_id": "tt1",
        "title": "Work",
        "units": [],
        "participants": people,
        "relations": relations,
        "actions": actions,
    }
    return dict(M.find_moves(M.parse_work(facts), M.WHOLE_WORK))


GERM = _person("GE", kind=["microbe"])
TRUTH: Item = {"id": "KN", "abstract": "knowledge"}
MAKER, CLONE, VICTIM = _person("MA"), _person("CL", origin="cloned"), _person("VI")
MAKE = _act(1, "create", "MA", {"CL": "product"}, technique=["cloning"])


def test_a_clone_made_then_killing_its_maker_then_dying() -> None:
    people = [_person("MA", story_end=[{"action": 2, "fate": "death"}]), CLONE, VICTIM]
    people[1] = CLONE | {"story_end": [{"action": 3, "fate": "death"}]}
    actions = [
        MAKE,
        _act(2, "damage", "CL", {"MA": "affected!"}),
        _act(3, "damage", "VI", {"CL": "affected!"}),
    ]
    assert _find(people, actions) == {
        Move.BEING_MADE: 1,
        Move.CREATION_HARMS: 2,
        Move.TURNS_ON_MAKER: 2,
        Move.MAKER_FALLS: 2,
        Move.CREATION_DIES: 3,
    }


def test_harm_to_someone_else_is_not_turning_on_the_maker_but_harm_to_the_makers_people_is() -> None:
    harm = _act(2, "damage", "CL", {"VI": "affected!"})
    assert Move.TURNS_ON_MAKER not in _find([MAKER, CLONE, VICTIM], [MAKE, harm])
    relation = _relate("VI", "works_under", "MA")
    assert Move.TURNS_ON_MAKER in _find([MAKER, CLONE, VICTIM], [MAKE, harm], [relation])


@pytest.mark.parametrize(
    "change",
    [{"purpose": ["protect"]}, {"success": "failed", "patients": []}],
    ids=["to protect", "nobody harmed"],
)
def test_a_creation_that_defends_others_or_harms_nobody_does_no_harm(change: Item) -> None:
    harm = _act(2, "damage", "CL", {"VI": "affected!"}) | change
    assert Move.CREATION_HARMS not in _find([MAKER, CLONE, VICTIM], [MAKE, harm])


def test_a_heros_fight_with_the_antagonist_is_not_a_creation_doing_harm() -> None:
    harm = _act(2, "damage", "CL", {"VI": "affected!"})
    villain = VICTIM | {"narrative_role": "antagonist"}
    assert Move.CREATION_HARMS not in _find([MAKER, CLONE, villain], [MAKE, harm])


def test_harm_done_before_the_being_is_altered_is_not_a_creations() -> None:
    actions = [
        _act(1, "damage", "CL", {"VI": "affected!"}),
        _act(2, "modify", "MA", {"CL": "affected"}, technique=["engineering"]),
    ]
    moves = _find([MAKER, _person("CL"), VICTIM], actions)
    assert moves == {Move.BEING_ALTERED: 2}


def test_altering_oneself_is_a_self_experiment_only() -> None:
    actions = [_act(1, "modify", "MA", {"MA": "affected"}, technique=["engineering"])]
    assert _find([MAKER], actions) == {Move.SELF_EXPERIMENT: 1}


def test_an_alteration_stopped_before_it_happens_does_not_count() -> None:
    actions = [_act(1, "modify", "MA", {"VI": "affected"}, technique=["engineering"], success="stopped")]
    assert _find([MAKER, VICTIM], actions) == {}


def test_an_outbreak() -> None:
    actions = [
        _act(1, "create", "MA", {"GE": "product"}, technique=["engineering"]),
        _act(2, "free", "VI", {"GE": "affected"}),
        _act(
            3, "care", "VI", {"MA": "affected"}, purpose=["heal"], technique=["biologic"], trait=["disease"]
        ),
    ]
    assert _find([MAKER, VICTIM, GERM], actions) == {
        Move.GERM_MADE: 1,
        Move.GERM_LOOSE: 2,
        Move.CURE_SOUGHT: 3,
    }


def test_a_germ_that_sickens_someone_is_loose() -> None:
    actions = [_act(1, "damage", "GE", {"VI": "affected!"}, agency="nonvolitional")]
    assert _find([GERM, VICTIM], actions) == {Move.GERM_LOOSE: 1}


def test_ordinary_medicine_is_not_a_cure() -> None:
    actions = [_act(1, "care", "MA", {"VI": "affected"}, purpose=["heal"])]
    assert _find([MAKER, VICTIM], actions) == {}


@pytest.mark.parametrize(
    ("change", "found"),
    [
        ({"act": "prevent", "technique": ["none"], "by_heredity": "yes"}, True),
        ({"act": "create", "technique": ["natural_reproduction"], "purpose": ["shape_heredity"]}, True),
        ({"act": "create", "technique": ["assisted_reproduction"], "purpose": ["reproduce"]}, False),
        ({"act": "argue", "purpose": ["shape_heredity"]}, False),
    ],
    ids=["sterilised for heredity", "bred to a plan", "an ordinary child", "only talk"],
)
def test_breeding_plan(change: Item, found: object) -> None:
    moves = _find([MAKER, VICTIM], [_act(1, "use", "MA", {"VI": "affected"}) | change])
    assert (Move.BREEDING_PLAN in moves) is found


def test_made_out_of_love_or_to_stand_for_a_lost_loved_one() -> None:
    loving = MAKE | {"motive": ["love"]}
    assert Move.FOR_LOVED_ONE in _find([MAKER, CLONE], [loving])
    dead = _person("DE")
    stands = _relate("CL", "continues", "DE")
    assert Move.FOR_LOVED_ONE not in _find([MAKER, CLONE, dead], [MAKE], [stands])
    married = _relate("MA", "partner_of", "DE")
    assert Move.FOR_LOVED_ONE in _find([MAKER, CLONE, dead], [MAKE], [stands, married])


def test_growing_a_loved_ones_cells_counts_and_injecting_oneself_does_not() -> None:
    grow = _act(1, "use", "MA", {"VI": "source"}, purpose=["replicate"], motive=["love"])
    assert Move.FOR_LOVED_ONE in _find([MAKER, VICTIM], [grow])
    inject = _act(1, "modify", "MA", {"MA": "affected"}, technique=["engineering"], motive=["love"])
    assert Move.FOR_LOVED_ONE not in _find([MAKER], [inject])


def test_a_warning_counts_when_it_is_about_the_genetic_work() -> None:
    assert Move.WARNING_IGNORED in _find([MAKER, CLONE], [MAKE | {"defies": ["warning"]}])
    other = _act(1, "damage", "MA", {"VI": "affected!"}, defies=["warning"])
    assert Move.WARNING_IGNORED not in _find([MAKER, VICTIM], [other])


def test_a_creation_used_rejected_and_freed() -> None:
    actions = [
        MAKE,
        _act(2, "confine", "MA", {"CL": "affected!"}),
        _act(3, "reject", "VI", {"CL": "affected!"}),
        _act(4, "free", "CL", {"CL": "affected"}),
    ]
    clone = CLONE | {"story_end": [{"action": 4, "fate": "freedom"}]}
    assert _find([MAKER, clone, VICTIM], actions) == {
        Move.BEING_MADE: 1,
        Move.CREATION_USED: 2,
        Move.CREATION_REJECTED: 3,
        Move.CREATION_LOOSE: 4,
        Move.CREATION_FREE: 4,
    }


def test_attacking_a_creation_that_has_already_done_harm_is_defence() -> None:
    attack = _act(3, "damage", "VI", {"CL": "affected!"})
    harm = _act(2, "damage", "CL", {"VI": "affected!"})
    assert Move.CREATION_REJECTED in _find([MAKER, CLONE, VICTIM], [MAKE, attack])
    assert Move.CREATION_REJECTED not in _find([MAKER, CLONE, VICTIM], [MAKE, harm, attack])


def test_a_born_mutant_counts_as_the_creation_only_when_treated_for_the_genes() -> None:
    mutant = _person("MU", genetic_status=["trait_variant"], variant_origin="new_mutation")
    caught = _act(1, "confine", "VI", {"MU": "affected!"})
    assert _find([mutant, VICTIM], [caught | {"by_heredity": "yes"}]) == {Move.CREATION_USED: 1}
    assert _find([mutant, VICTIM], [caught]) == {}


def test_a_truth_comes_out_when_what_was_hidden_is_told() -> None:
    hide = _act(1, "conceal", "MA", {"KN": "topic"})
    tell = _act(2, "reveal", "VI", {"KN": "topic"})
    assert _find([MAKER, VICTIM, TRUTH], [hide, tell]) == {Move.TRUTH_OUT: 2}
    other: Item = {"id": "K2", "abstract": "knowledge"}
    about_other = _act(2, "reveal", "VI", {"K2": "topic"})
    assert _find([MAKER, VICTIM, TRUTH, other], [hide, about_other]) == {}


def test_learning_ones_origin() -> None:
    tell = _act(2, "reveal", "MA", {"KN": "topic", "CL": "addressee"}, trait=["identity"])
    clone = CLONE | {"changes": [{"trait": "knows_origin", "value": "yes", "after": 2}]}
    moves = _find([MAKER, clone, TRUTH], [MAKE, tell])
    assert moves[Move.ORIGIN_LEARNT] == 2
    assert Move.ORIGIN_LEARNT not in _find([MAKER, CLONE, TRUTH], [MAKE, tell])


def test_a_blood_tie_is_tested_when_kinship_is_hidden_from_someone() -> None:
    test = _act(
        1, "discover", "MA", {"KN": "topic", "VI": "source"}, trait=["ancestry"], technique=["molecular_test"]
    )
    assert _find([MAKER, VICTIM, TRUTH], [test]) == {}
    known = _relate("MA", "genetic_parent_of", "VI")
    assert _find([MAKER, VICTIM, TRUTH], [test], [known]) == {}
    secret = _relate("MA", "genetic_parent_of", "VI", "secret_to_both")
    assert _find([MAKER, VICTIM, TRUTH], [test], [secret]) == {Move.BLOOD_TIE_TESTED: 1}
    for_a_drug = test | {"trait": ["disease"]}
    assert _find([MAKER, VICTIM, TRUTH], [for_a_drug], [secret]) == {}


def test_ordinary_medicine_against_a_germ_that_is_loose_is_a_cure() -> None:
    actions = [
        _act(1, "damage", "GE", {"VI": "affected!"}, agency="nonvolitional"),
        _act(2, "care", "MA", {"VI": "affected"}, purpose=["heal"]),
    ]
    assert _find([MAKER, VICTIM, GERM], actions) == {Move.GERM_LOOSE: 1, Move.CURE_SOUGHT: 2}


def test_character_is_on_trial_when_the_idea_the_work_tests_is_argued() -> None:
    idea: Item = {"id": "ID", "abstract": "idea", "claim": "mind", "built_to_test": "yes"}
    argue = _act(1, "argue", "MA", {"ID": "topic"})
    assert _find([MAKER, idea], [argue]) == {Move.CHARACTER_ON_TRIAL: 1}
    assert _find([MAKER, idea | {"built_to_test": "no"}], [argue]) == {}
    assert _find([MAKER, idea | {"claim": "body"}], [argue]) == {}


def test_an_illness_is_inherited_only_when_the_variant_is() -> None:
    test = _act(1, "discover", "MA", {"VI": "source"}, trait=["disease"], technique=["molecular_test"])
    ill = _person("VI", genetic_status=["disease_variant"], variant_origin="inherited")
    assert _find([MAKER, ill], [test]) == {Move.INHERITED_ILLNESS: 1}
    assert _find([MAKER, ill | {"variant_origin": "induced"}], [test]) == {}


def test_the_project_destroyed() -> None:
    halt = _act(1, "halt", "VI", {"MA": "affected"}, technique=["cloning"])
    assert _find([MAKER, VICTIM], [halt]) == {Move.PROJECT_DESTROYED: 1}
    assert _find([MAKER, VICTIM], [halt | {"success": "failed"}]) == {}


def test_someone_who_made_nothing_does_not_fall_as_a_maker() -> None:
    people = [MAKER, CLONE, VICTIM | {"story_end": [{"action": 2, "fate": "death"}]}]
    assert Move.MAKER_FALLS not in _find(people, [MAKE, _act(2, "damage", "MA", {"VI": "affected!"})])


def test_a_bond_counts_as_an_ending_only_late_in_the_story() -> None:
    bond = _act(2, "accept", "VI", {"CL": "affected"})
    rest = [_act(order, "argue", "VI", {}) for order in (3, 4, 5)]
    assert Move.CREATION_FREE in _find([MAKER, CLONE, VICTIM], [MAKE, bond])
    assert Move.CREATION_FREE not in _find([MAKER, CLONE, VICTIM], [MAKE, bond, *rest])


def test_a_unit_has_its_own_moves_and_knows_what_was_made_in_the_others() -> None:
    facts = {
        "imdb_id": "tt1",
        "title": "Series",
        "units": [{"label": "one"}, {"label": "two"}],
        "participants": [
            person
            | {"narrative_role": [{"unit": "one", "value": "minor"}, {"unit": "two", "value": "minor"}]}
            for person in (MAKER, CLONE, VICTIM)
        ],
        "relations": [],
        "actions": [
            MAKE | {"unit": "one"},
            _act(2, "damage", "CL", {"MA": "affected!"}) | {"unit": "two"},
        ],
    }
    work = M.parse_work(facts)
    assert M.find_moves(work, "one") == {Move.BEING_MADE: 1}
    assert M.find_moves(work, "two") == {Move.CREATION_HARMS: 2, Move.TURNS_ON_MAKER: 2}


def test_every_move_has_a_rule() -> None:
    assert list(M.RULES) == list(Move)


def test_an_act_by_nobody_known_still_makes_its_move() -> None:
    clone = CLONE | {"story_end": [{"action": 2, "fate": "death"}]}
    actions = [MAKE | {"agents": ["not_stated"]}, _act(2, "damage", "none", {"CL": "affected!"})]
    assert _find([clone], actions) == {
        Move.BEING_MADE: 1,
        Move.CREATION_REJECTED: 2,
        Move.CREATION_DIES: 2,
    }


def test_a_making_whose_plan_failed_still_happened_when_the_being_is_in_the_story() -> None:
    failed = MAKE | {"success": "failed"}
    assert _find([MAKER, CLONE], [failed]) == {}
    later = _act(2, "argue", "CL", {"MA": "addressee"})
    assert _find([MAKER, CLONE], [failed, later]) == {Move.BEING_MADE: 1}


def test_an_alteration_whose_plan_failed_still_happened_when_it_left_its_mark() -> None:
    failed = _act(1, "modify", "MA", {"VI": "affected!"}, technique=["engineering"], success="failed")
    assert _find([MAKER, VICTIM], [failed]) == {Move.BEING_ALTERED: 1}


def test_a_failed_release_that_hurts_people_lets_the_germ_loose() -> None:
    release = _act(1, "free", "MA", {"GE": "affected", "VI": "affected!"}, success="failed")
    assert _find([MAKER, VICTIM, GERM], [release]) == {Move.GERM_LOOSE: 1}
    averted = _act(1, "free", "MA", {"GE": "affected", "VI": "affected"}, success="stopped")
    assert _find([MAKER, VICTIM, GERM], [averted]) == {}


def test_an_attack_by_the_creation_counts_though_nobody_is_hurt() -> None:
    attack = _act(2, "damage", "CL", {"MA": "affected"}, success="stopped")
    assert _find([MAKER, CLONE], [MAKE, attack]) == {
        Move.BEING_MADE: 1,
        Move.CREATION_HARMS: 2,
        Move.TURNS_ON_MAKER: 2,
    }


def test_the_creation_hurt_while_others_are_freed_is_not_loose() -> None:
    rescue = _act(2, "free", "MA", {"VI": "affected", "CL": "affected!"})
    assert _find([MAKER, CLONE, VICTIM], [MAKE, rescue]) == {Move.BEING_MADE: 1}


def test_applying_a_genetic_treatment_is_altering() -> None:
    use = _act(1, "use", "MA", {"VI": "affected!"}, technique=["engineering"])
    assert _find([MAKER, VICTIM], [use]) == {Move.BEING_ALTERED: 1}
    assert _find(
        [MAKER], [use | {"patients": [{"id": "MA", "role": "affected", "outcomes": [{"valence": "harm"}]}]}]
    ) == {Move.SELF_EXPERIMENT: 1}


def test_altering_a_partner_to_heal_them_is_for_a_loved_one() -> None:
    cure = _act(1, "modify", "MA", {"VI": "affected"}, technique=["engineering"], purpose=["heal"])
    assert Move.FOR_LOVED_ONE not in _find([MAKER, VICTIM], [cure])
    assert Move.FOR_LOVED_ONE in _find([MAKER, VICTIM], [cure], [_relate("MA", "partner_of", "VI")])


def test_those_a_failed_alteration_left_as_they_were_are_not_altered() -> None:
    failed = _act(
        1, "modify", "MA", {"MA": "affected!", "VI": "affected"}, technique=["engineering"], success="failed"
    )
    assert _find([MAKER, VICTIM], [failed]) == {Move.SELF_EXPERIMENT: 1}


def test_a_story_with_few_coded_actions_is_left_out() -> None:
    def make_facts(n_actions: int) -> Item:
        return {
            "imdb_id": "tt1",
            "title": "Work",
            "units": [],
            "participants": [MAKER, CLONE],
            "relations": [],
            "actions": [MAKE | {"order": order} for order in range(1, n_actions + 1)],
        }

    enough, few = M.parse_work(make_facts(M.MIN_ACTIONS)), M.parse_work(make_facts(M.MIN_ACTIONS - 1))
    assert M.select_stories([enough, few]) == ((enough, M.WHOLE_WORK),)
