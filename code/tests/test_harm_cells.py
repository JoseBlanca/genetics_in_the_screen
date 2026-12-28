"""Tests of the table of the harm and the problems in seeking and in applying knowledge (code/harm_cells.py)."""

import json
from collections.abc import Collection, Mapping
from dataclasses import replace
from pathlib import Path

import pytest

import changed_beings as B
import harm_cells as C
import research_storylines as R

NA = "not_applicable"


def _harm(
    who: str, foresight: str = "intended", domain: str = "life", role: str = "affected"
) -> dict[str, object]:
    outcome = {"domain": domain, "valence": "harm", "foresight": foresight}
    return {"id": who, "role": role, "consent": "agreed", "outcomes": [outcome]}


def _no_harm(who: str, role: str = "affected") -> dict[str, object]:
    outcome = {"domain": "life", "valence": "none", "foresight": "intended"}
    return {"id": who, "role": role, "consent": "agreed", "outcomes": [outcome]}


def _act(order: int, doer: str, *patients: Mapping[str, object], **slots: object) -> dict[str, object]:
    usual: dict[str, object] = {
        "order": order,
        "unit": NA,
        "act": "use",
        "agents": [doer],
        "instigator": ["none"],
        "purpose": ["heal"],
        "experimental": "no",
        "success": "achieved",
        "caused_by": [],
        "field": ["medical_research"],
        "patients": list(patients),
    }
    return usual | slots


def _make_story(
    *actions: Mapping[str, object],
    own: Collection[int] = (1,),
    cell: C.Cell = C.Cell.MEDICAL_RESEARCH,
    warnings: Collection[C.Warning] | None = None,
    changed: Collection[str] = (),
    unchanged: Collection[tuple[int, str]] = (),
) -> C.Story:
    """A story whose work is blamed, unless `warnings` says otherwise, for everything in it."""
    path = Path("tt1/facts.json")
    acts = tuple(R.parse_act(act, path) for act in actions)
    blamed = [C.Warning(code="A7", acts=frozenset(act.order for act in acts), how="shown")]
    return C.Story(
        cell=cell,
        imdb_id="tt1",
        unit=NA,
        title="A",
        acts=acts,
        harms=C.parse_harms(actions, path),
        animals=frozenset({"BEAST"}),
        changed=frozenset(changed),
        unchanged=frozenset(unchanged),
        bystanders=frozenset(),
        workers=frozenset({"DOC"}),
        own=frozenset(own),
        of_field=frozenset(own),
        of_other_cell=frozenset(),
        warnings=tuple(blamed if warnings is None else warnings),
        n_of_other_fields=0,
    )


def _count(*actions: Mapping[str, object], **slots: object) -> tuple[str, str]:
    row = C.make_row(_make_story(*actions, **slots))  # ty: ignore[invalid-argument-type]
    return row.by_own_acts, row.harm


MAKE = _act(1, "DOC", _no_harm("CLONE", "product"), act="create")
WEAPON = _act(1, "DOC", _no_harm("CLONE", "product"), act="create", purpose=["weapon"])


@pytest.mark.parametrize(
    ("foresight", "kind"),
    [
        ("unforeseen", "unforeseen"),
        ("foreseen", "accepted"),
        ("intended", "sought"),
        (NA, "unforeseen"),
        ("contested", "unclear"),
        ("not_stated", "unclear"),
    ],
)
def test_the_foresight_of_the_fields_own_acts_says_what_the_harm_is(foresight: str, kind: str) -> None:
    assert _count(_act(1, "DOC", _harm("PAT", foresight))) == (kind, kind)


def test_harm_meant_by_somebody_who_does_not_practise_is_outside_the_work() -> None:
    assert _count(_act(1, "COP", _harm("DOC"), purpose=["punish"])) == ("outside", "outside")
    assert _count(MAKE, _act(2, "THIEF", _harm("PAT"), purpose=["acquire"], caused_by=[1])) == (
        "none",
        "outside",
    )


def test_harm_the_practitioner_means_in_an_act_that_is_not_the_work_is_outside_it() -> None:
    assert _count(MAKE, _act(2, "DOC", _harm("PAT"), purpose=["evade"], caused_by=[1])) == ("none", "outside")


def test_harm_not_meant_by_somebody_else_after_the_work_is_unforeseen() -> None:
    assert _count(MAKE, _act(2, "COP", _harm("PAT", "unforeseen"), caused_by=[1])) == ("none", "unforeseen")


def test_what_a_made_being_does_is_unforeseen() -> None:
    assert _count(MAKE, _act(2, "CLONE", _harm("PAT"), purpose=["punish"], caused_by=[1])) == (
        "none",
        "unforeseen",
    )


def test_what_a_being_made_as_a_weapon_does_to_others_was_sought_and_to_its_makers_was_not() -> None:
    to_others = _act(2, "CLONE", _harm("PAT"), purpose=["weapon"], caused_by=[1])
    to_makers = _act(2, "CLONE", _harm("DOC"), purpose=["punish"], caused_by=[1])
    assert _count(WEAPON, to_others) == ("none", "sought")
    assert _count(WEAPON, to_makers) == ("none", "unforeseen")


def test_what_an_animal_or_nobody_does_after_research_is_unforeseen() -> None:
    assert _count(MAKE, _act(2, "BEAST", _harm("PAT"), purpose=["food"], caused_by=[1])) == (
        "none",
        "unforeseen",
    )
    assert _count(MAKE, _act(2, "none", _harm("PAT", NA), caused_by=[1])) == ("none", "unforeseen")


def test_what_nobody_does_after_a_treatment_is_no_harm_of_it() -> None:
    actions = _act(1, "DOC", _no_harm("PAT")), _act(2, "none", _harm("PAT", NA), caused_by=[1])
    assert _count(*actions, cell=C.Cell.MEDICAL_PRACTICE) == ("none", "none")
    itself = _act(1, "none", _harm("PAT", NA))
    assert _count(itself, cell=C.Cell.MEDICAL_PRACTICE) == ("unforeseen", "unforeseen")


def test_harm_not_caused_by_the_work_is_left_out() -> None:
    assert _count(MAKE, _act(2, "THIEF", _harm("PAT"))) == ("none", "none")


def test_later_harm_counts_only_when_a_warning_was_given_for_it() -> None:
    killing = _act(2, "CLONE", _harm("PAT"), purpose=["punish"], caused_by=[1])
    other = C.Warning(code="A7", acts=frozenset({1}), how="shown")
    assert _count(MAKE, killing, warnings=[other]) == ("none", "none")
    assert _count(_act(1, "DOC", _harm("PAT", "unforeseen")), warnings=[]) == ("unforeseen", "unforeseen")


def test_harm_in_defence_is_left_out_only_against_somebody_who_had_harmed_before() -> None:
    killing = _act(2, "CLONE", _harm("PAT"), purpose=["punish"], caused_by=[1])
    defence = _act(3, "COP", _harm("CLONE"), purpose=["protect"], caused_by=[2])
    too_early = _act(3, "COP", _harm("CLONE"), purpose=["protect"], caused_by=[1])
    assert _count(MAKE, killing, defence) == ("none", "unforeseen")
    assert _count(MAKE, too_early) == ("none", "outside")


@pytest.mark.parametrize(
    ("purpose", "domain"),
    [(["protect", "punish"], "life"), (["protect"], "standing")],
    ids=["also to punish", "a harm that is no force"],
)
def test_more_than_defending_oneself_is_not_defence(purpose: list[str], domain: str) -> None:
    killing = _act(2, "CLONE", _harm("PAT"), purpose=["punish"], caused_by=[1])
    answer = _act(3, "COP", _harm("CLONE", domain=domain), purpose=purpose, caused_by=[2])
    assert _count(MAKE, killing, answer) == ("none", "outside|unforeseen")


def test_a_made_being_that_defends_itself_from_its_maker_still_harms_him() -> None:
    abuse = _act(2, "DOC", _harm("CLONE"), purpose=["mastery"], caused_by=[1], field=["none"])
    revolt = _act(3, "CLONE", _harm("DOC"), purpose=["protect"], caused_by=[2])
    assert _count(MAKE, abuse, revolt) == ("none", "outside|unforeseen")


def test_a_patient_who_is_only_treated_is_no_creation_and_one_experimented_on_or_changed_is() -> None:
    murder = _act(2, "PAT", _harm("THIEF"), purpose=["punish"], caused_by=[1])
    treat = _act(1, "DOC", _no_harm("PAT"))
    assert _count(treat, murder) == ("none", "outside")
    assert _count(_act(1, "DOC", _no_harm("PAT"), experimental="yes"), murder) == ("none", "unforeseen")
    assert _count(_act(1, "DOC", _no_harm("PAT"), act="modify"), murder) == ("none", "unforeseen")
    assert _count(treat, murder, changed=["PAT"]) == ("none", "unforeseen")


def test_harm_to_animals_is_told_apart() -> None:
    row = C.make_row(_make_story(_act(1, "DOC", _harm("BEAST"), _harm("PAT", "unforeseen"))))
    assert (row.by_own_acts, row.harm, row.harm_to_animals) == ("unforeseen", "unforeseen", "sought")


def test_a_story_without_an_act_of_the_cell_has_no_answers() -> None:
    row = C.make_row(_make_story(_act(1, "DOC", _harm("PAT")), own=()))
    assert (row.counted, row.by_own_acts, row.harm, row.harm_to_animals, row.problems) == (
        "no",
        NA,
        NA,
        NA,
        NA,
    )


def _find_problems(*warnings: C.Warning, cell: C.Cell = C.Cell.GENETIC_RESEARCH) -> str:
    actions = (
        _act(1, "DOC", _harm("PAT", "unforeseen")),
        _act(2, "DOC", _harm("PAT"), field=["none"], purpose=["evade"], caused_by=[1]),
        _act(3, "DOC", _harm("PAT", "not_stated"), _harm("PAT", "foreseen", "body")),
        _act(4, "DOC", _harm("PAT")),
        _act(5, "DOC", _harm("PAT")),
    )
    story = _make_story(*actions, own=(1, 3, 4), warnings=warnings, cell=cell)
    return C.make_row(story).problems


def _warn(code: str, *acts: int, how: str = "shown") -> C.Warning:
    return C.Warning(code=code, acts=frozenset(acts), how=how)


def test_a_problem_takes_the_most_deliberate_harm_in_the_acts_given_for_it() -> None:
    assert _find_problems(_warn("B5", 1, 3)) == "B5:accepted"
    assert _find_problems(_warn("B5", 1, 3, 4)) == "B5:sought"
    assert _find_problems(_warn("B5", 1), _warn("B5", 4), _warn("A6", 1)) == "A6:unforeseen|B5:sought"


def test_a_problem_only_voiced_or_with_harm_outside_the_work_is_no_kind() -> None:
    assert _find_problems(_warn("B5", 4, how="voiced"), _warn("A6", 2)) == "A6:no_kind|B5:no_kind"


def test_a_problem_of_genetics_counts_in_a_cell_only_through_its_acts_or_what_they_caused() -> None:
    assert _find_problems(_warn("B5", 5), _warn("B6"), _warn("A6", 2)) == "A6:no_kind"
    assert _find_problems(_warn("B5", 5)) == "none"


def test_a_problem_of_the_other_fields_counts_whatever_acts_it_has() -> None:
    found = _find_problems(_warn("B5", 5), _warn("B6"), cell=C.Cell.MEDICAL_RESEARCH)
    assert found == "B5:no_kind|B6:no_kind"


def test_an_act_of_another_storyline_given_for_a_warning_is_not_seen() -> None:
    assert _find_problems(_warn("B5", 1, 9), _warn("A6", 9)) == "B5:unforeseen"


def test_an_unknown_foresight_raises() -> None:
    with pytest.raises(ValueError, match=r"tt1/facts.json, act 1.*maybe"):
        _count(_act(1, "DOC", _harm("PAT", "maybe")))


# ---- reading ----


def _write(path: Path, content: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")


def _person(
    who: str, origin: str = "natural", kind: str = "human", mind: str = "person"
) -> dict[str, object]:
    return {"id": who, "origin": origin, "kind": [kind], "mind": mind, "changes": []}


PEOPLE = [
    _person("DOC"),
    _person("PAT"),
    _person("BAT", kind="animal", mind="sentient"),
    {"id": "LAW", "abstract": "x"},
]


def _write_decisions(folder: Path, rows: str = "") -> Path:
    path = folder / "changed_beings.csv"
    _write(path, "imdb_id,being,act,part,name,reason\n" + rows)
    return path


def _entry(
    code: str, acts: list[int], stance: str = "endorsed", field: str = "nature_study"
) -> dict[str, object]:
    return {"warning": code, "acts": acts, "how": "shown", "stance": stance, "field": [field]}


def _write_medical(folder: Path, field: str, actions: object, entries: object) -> None:
    _write(folder / "facts.json", {"actions": actions, "participants": PEOPLE})
    people = [
        {"participant": "DOC", "field": field, "research_purpose": "benevolent"},
        {"participant": "PAT", "field": "medical", "research_purpose": "power"},
    ]
    _write(folder / "derived.json", {"practitioners": people})
    _write(folder / "warnings.json", {"entries": entries})


def _write_genetics(tables: Path, codings: Path) -> None:
    _write(tables / "works.csv", "imdb_id,title,overall_portrayal\ntt1,Film,negative\n")
    _write(tables / "units.csv", "imdb_id,unit,overall_portrayal\ntt1,X,negative\ntt1,Y,mixed\n")
    _write(tables / "actions.csv", "imdb_id,order,genetic\ntt1,1,yes\ntt1,2,yes\ntt1,3,no\n")
    _write(tables / "participants.csv", "imdb_id,id,expertise\ntt1,DOC,scientist\n")
    _write(
        tables / "practitioners.csv",
        "imdb_id,unit,participant,research_purpose\ntt1,X,DOC,power\ntt1,Y,DOC,power\n",
    )
    _write(
        tables / "warnings.csv",
        "imdb_id,unit,warning,how,stance,acts\ntt1,X,B5,shown,endorsed,1|2\ntt1,X,A6,shown,rejected,1\ntt1,Y,B6,both,open,\n",
    )
    actions = [
        _act(1, "DOC", _harm("PAT", "unforeseen"), purpose=["know"], unit="X"),
        _act(2, "DOC", _harm("PAT"), unit="X"),
        _act(3, "DOC", _harm("PAT"), unit="Y"),
    ]
    _write(codings / "tt1" / "facts.json", {"actions": actions, "participants": PEOPLE})


def _run(tmp_path: Path) -> str:
    tables, codings, medical = tmp_path / "tables", tmp_path / "codings", tmp_path / "medical"
    _write_genetics(tables, codings)
    study = [
        _act(1, "DOC", _harm("BAT", "foreseen"), field=["nature_study"]),
        _act(2, "BAT", _harm("PAT"), caused_by=[1], field=["none"]),
        _act(3, "DOC", _harm("PAT"), field=["nature_study"], success="stopped"),
        _act(4, "PAT", _harm("DOC"), field=["nature_study"]),
    ]
    entries = [
        _entry("F1", [2]),
        _entry("F2", [3]),
        _entry("B8", [1], stance="rejected"),
        _entry("E1", [1], field="medical"),
    ]
    _write_medical(medical / "tt3", "nature_study", study, entries)
    cure = [_act(1, "DOC", _harm("PAT", "foreseen"), field=["medical"])]
    _write_medical(medical / "tt2", "medical", cure, [])
    _write(
        tmp_path / "medicine.csv",
        "activity,imdb_id,title,portrayal\ntreating,tt2,C,mixed\nresearch,tt5,D,not_driving\n",
    )
    _write(
        tmp_path / "nature.csv",
        "activity,imdb_id,title,portrayal\nnature,tt3,Bats,mixed\nnature,tt4,E,not_coded\n",
    )
    sources = C.Sources(
        tables=tables,
        medicine=tmp_path / "medicine.csv",
        nature=tmp_path / "nature.csv",
        codings=codings,
        medical_codings=medical,
        changed_beings=_write_decisions(tmp_path),
    )
    C.run(sources, tmp_path / "out.csv")
    return (tmp_path / "out.csv").read_text(encoding="utf-8")


def test_the_table_has_a_row_per_story_and_cell(tmp_path: Path) -> None:
    na4 = ",".join([NA] * 4)  # then the warnings and those left out
    assert _run(tmp_path) == (
        "cell,imdb_id,unit,title,counted,by_own_acts,harm,harm_to_animals,problems,n_warnings,n_left_out\n"
        f"nature_research,tt3,{NA},Bats,yes,outside,outside|unforeseen,accepted,F1:unforeseen|F2:sought,3,1\n"
        "genetic_research,tt1,X,Film,yes,unforeseen,unforeseen,none,B5:unforeseen,1,0\n"
        f"genetic_research,tt1,Y,Film,no,{na4},1,1\n"
        f"medical_practice,tt2,{NA},C,yes,accepted,accepted,none,none,0,0\n"
        "genetic_technology,tt1,X,Film,yes,sought,sought,none,B5:sought,1,0\n"
        f"genetic_technology,tt1,Y,Film,no,{na4},1,1\n"
    )


def test_a_warning_of_a_storyline_that_is_not_in_the_tables_raises(tmp_path: Path) -> None:
    _run(tmp_path)
    warnings = tmp_path / "tables" / "warnings.csv"
    warnings.write_text(
        warnings.read_text(encoding="utf-8").replace("tt1,Y,B6", "tt1,Z,B6"), encoding="utf-8"
    )
    with pytest.raises(ValueError, match=r"warnings.csv.*tt1.*Z"):
        C.read_genetics_stories(tmp_path / "tables", tmp_path / "codings")


def test_a_warning_given_for_an_act_that_is_not_in_the_work_raises(tmp_path: Path) -> None:
    _run(tmp_path)
    warnings = tmp_path / "tables" / "warnings.csv"
    # act 3 is of the other storyline
    warnings.write_text(warnings.read_text(encoding="utf-8").replace("1|2", "1|3"), encoding="utf-8")
    assert len(C.read_genetics_stories(tmp_path / "tables", tmp_path / "codings")) == 4
    warnings.write_text(warnings.read_text(encoding="utf-8").replace("1|3", "1|9"), encoding="utf-8")
    with pytest.raises(ValueError, match=r"warnings.csv: tt1 X: B5.*\[9\]"):
        C.read_genetics_stories(tmp_path / "tables", tmp_path / "codings")


def test_what_follows_in_an_act_of_the_field_that_was_stopped_is_still_its_work() -> None:
    refused = _act(2, "DOC", _harm("PAT"), caused_by=[1], success="stopped")
    story = _make_story(_act(1, "DOC", _no_harm("PAT")), refused)
    assert C.make_row(replace(story, of_field=frozenset({1, 2}))).harm == "sought"
    assert C.make_row(story).harm == "outside"


def test_a_weapon_that_got_loose_or_out_of_control_harms_without_anybody_seeking_it() -> None:
    crash = _act(2, "COP", _no_harm("CLONE"), purpose=["acquire"], act="free", caused_by=[1])
    after_crash = _act(3, "CLONE", _harm("PAT", NA), purpose=[NA], caused_by=[2])
    berserk = _act(2, "CLONE", _harm("PAT", NA), purpose=[NA], caused_by=[1])
    assert _count(WEAPON, crash, after_crash) == ("none", "unforeseen")
    assert _count(WEAPON, berserk) == ("none", "unforeseen")  # made as a weapon, but nobody set it on anyone


def test_a_weapon_set_loose_on_purpose_as_one_does_harm_that_was_sought() -> None:
    release = _act(2, "COP", _no_harm("CLONE"), purpose=["weapon", "know"], act="free", caused_by=[1])
    killing = _act(3, "CLONE", _harm("PAT", NA), purpose=[NA], caused_by=[2])
    assert _count(WEAPON, release, killing) == ("none", "sought")


# ---- the cases a review found without a test (2026-12-28) ----

KILL = _act(2, "CLONE", _harm("PAT"), purpose=["punish"], caused_by=[1])


def test_a_weapon_used_elsewhere_in_the_story_does_not_make_a_loose_one_sought() -> None:
    release = _act(2, "COP", _no_harm("CLONE"), purpose=["weapon"], act="free", caused_by=[1])
    crash = _act(3, "COP", _no_harm("CLONE"), purpose=["acquire"], act="free", caused_by=[1])
    killing = _act(4, "CLONE", _harm("PAT", NA), purpose=[NA], caused_by=[3])
    assert _count(WEAPON, release, crash, killing) == ("none", "unforeseen")


def test_somebody_changed_into_a_weapon_does_sought_harm_only_when_meaning_it() -> None:
    change = _act(1, "DOC", _no_harm("CLONE"), act="modify", purpose=["weapon", "know"])
    berserk = _act(2, "CLONE", _harm("PAT", NA), purpose=[NA], caused_by=[1])
    careless = _act(2, "CLONE", _harm("PAT", "foreseen"), purpose=["evade"], caused_by=[1])
    assert _count(change, KILL) == ("none", "sought")
    assert _count(change, berserk) == ("none", "unforeseen")
    assert _count(change, careless) == ("none", "unforeseen")


@pytest.mark.parametrize(
    ("foresight", "kind"), [("foreseen", "outside"), ("contested", "unclear"), ("not_stated", "unclear")]
)
def test_what_an_outsider_foresees_is_outside_the_work_and_what_is_open_stays_unclear(
    foresight: str, kind: str
) -> None:
    theft = _act(2, "THIEF", _harm("PAT", foresight), purpose=["acquire"], caused_by=[1])
    assert _count(MAKE, theft) == ("none", kind)


def test_an_act_of_several_is_the_works_when_one_of_them_practises_it() -> None:
    with_creation = _act(2, "DOC", _harm("PAT"), purpose=["evade"], caused_by=[1], agents=["DOC", "CLONE"])
    without = _act(2, "COP", _harm("PAT"), purpose=["evade"], caused_by=[1], agents=["COP", "CLONE"])
    assert _count(MAKE, with_creation) == ("none", "outside")
    assert _count(MAKE, without) == ("none", "unforeseen")
    assert _count(_act(1, "DOC", _harm("PAT"), agents=["DOC", "COP"])) == ("sought", "sought")


def test_only_the_fields_acts_make_a_creation_and_only_of_who_is_made_or_changed() -> None:
    donor = _act(1, "DOC", _no_harm("PAT", "source"), act="create", experimental="yes")
    assert _count(donor, _act(2, "PAT", _harm("THIEF"), purpose=["punish"], caused_by=[1])) == (
        "none",
        "outside",
    )
    copied = _act(2, "THIEF", _no_harm("PAT", "product"), act="create", caused_by=[1])
    killing = _act(3, "PAT", _harm("COP"), purpose=["punish"], caused_by=[2])
    assert _count(MAKE, copied, killing) == ("none", "outside")


@pytest.mark.parametrize("domain", ["life", "body", "liberty"])
@pytest.mark.parametrize("purpose", ["protect", "contain"])
def test_defence_takes_life_body_or_liberty_to_protect_or_contain(purpose: str, domain: str) -> None:
    answer = _act(3, "COP", _harm("CLONE", domain=domain), purpose=[purpose], caused_by=[2])
    assert _count(MAKE, KILL, answer) == ("none", "unforeseen")


def test_control_is_no_defence() -> None:
    answer = _act(3, "COP", _harm("CLONE"), purpose=["control"], caused_by=[2])
    assert _count(MAKE, KILL, answer) == ("none", "outside|unforeseen")


def test_defence_comes_after_a_harm_and_not_after_a_harmless_act() -> None:
    early = _act(2, "COP", _harm("CLONE"), purpose=["protect"], caused_by=[1])
    late = _act(3, "CLONE", _harm("PAT"), purpose=["punish"], caused_by=[2])
    assert _count(MAKE, early, late) == ("none", "outside|unforeseen")
    harmless = _act(2, "CLONE", _no_harm("PAT"), caused_by=[1])
    answer = _act(3, "COP", _harm("CLONE"), purpose=["protect"], caused_by=[2])
    assert _count(MAKE, harmless, answer) == ("none", "outside")


def test_in_a_fight_of_one_act_nobody_had_harmed_before() -> None:
    fight = _act(2, "COP", _harm("CLONE"), purpose=["protect"], caused_by=[1], agents=["COP", "CLONE"])
    assert _count(MAKE, fight) == ("none", "unforeseen")


def test_defence_is_left_out_between_a_creation_and_others_and_when_its_maker_defends_himself() -> None:
    attack = _act(2, "THIEF", _harm("CLONE"), purpose=["acquire"], caused_by=[1])
    against_thief = _act(3, "CLONE", _harm("THIEF"), purpose=["protect"], caused_by=[2])
    assert _count(MAKE, attack, against_thief) == ("none", "outside")
    crime = _act(2, "DOC", _harm("PAT", "unforeseen"), purpose=["evade"], caused_by=[1])
    against_maker = _act(3, "COP", _harm("DOC"), purpose=["protect"], caused_by=[2])
    assert _count(MAKE, crime, against_maker) == ("none", "unforeseen")


def test_a_benefit_is_no_harm_and_every_outcome_is_seen() -> None:
    good = {"domain": "life", "valence": "benefit", "foresight": "intended"}
    bad = {"domain": "body", "valence": "harm", "foresight": "unforeseen"}
    patient = {"id": "PAT", "role": "affected", "consent": "agreed", "outcomes": [good, bad]}
    assert _count(_act(1, "DOC", patient)) == ("unforeseen", "unforeseen")


def test_a_problem_shown_and_voiced_takes_all_the_harms_of_an_act_also_to_animals() -> None:
    two = _act(1, "DOC", _harm("PAT"), _harm("COP", "unforeseen"))
    assert C.make_row(_make_story(two, warnings=[_warn("B5", 1, how="both")])).problems == "B5:sought"
    cruelty = _act(1, "DOC", _harm("BEAST"))
    assert C.make_row(_make_story(cruelty, warnings=[_warn("F2", 1)])).problems == "F2:sought"


def test_the_warnings_left_out_of_a_cell_are_counted() -> None:
    act = _act(1, "DOC", _harm("PAT"))
    genetics = _make_story(act, cell=C.Cell.GENETIC_RESEARCH, warnings=[_warn("B5", 1), _warn("A6")])
    row = C.make_row(genetics)
    assert (row.problems, row.n_warnings, row.n_left_out) == ("B5:sought", 2, 1)
    row = C.make_row(replace(genetics, own=frozenset()))
    assert (row.problems, row.n_warnings, row.n_left_out) == (NA, 2, 2)
    row = C.make_row(replace(_make_story(act, warnings=[_warn("B5", 1)]), n_of_other_fields=3))
    assert (row.problems, row.n_warnings, row.n_left_out) == ("B5:sought", 4, 3)


def _read_genetics(
    tmp_path: Path, actions: object, warnings: str, people: object
) -> dict[tuple[str, str], C.Story]:
    _run(tmp_path)
    tables, codings = tmp_path / "tables", tmp_path / "codings"
    _write(codings / "tt1" / "facts.json", {"actions": actions, "participants": people})
    _write(tables / "warnings.csv", "imdb_id,unit,warning,how,stance,acts\n" + warnings)
    _write(
        tables / "actions.csv",
        "imdb_id,order,genetic\ntt1,1,yes\ntt1,2,yes\ntt1,3,no\ntt1,4,yes\ntt1,5,yes\ntt1,6,yes\ntt1,7,yes\ntt1,8,yes\n",
    )
    _write(
        tables / "practitioners.csv",
        "imdb_id,unit,participant,research_purpose\ntt1,X,DOC,power\ntt1,X,NURSE,power\ntt1,Y,DOC,power\n",
    )
    _write(tables / "participants.csv", "imdb_id,id,expertise\ntt1,DOC,scientist\ntt1,NURSE,clinician\n")
    return {(story.cell.value, story.unit): story for story in C.read_genetics_stories(tables, codings)}


def test_the_stories_of_genetics_have_their_acts_their_people_and_all_their_warnings(tmp_path: Path) -> None:
    people = [
        *PEOPLE,
        _person("NURSE"),
        _person("APE", kind="animal", mind="person"),
        _person("BOT", mind="non_sentient"),
        _person("COPY", origin="cloned"),
    ]
    actions = [
        _act(1, "DOC", _harm("BAT"), _harm("APE", "unforeseen"), experimental="yes", unit="X"),
        _act(2, "NURSE", _harm("PAT"), unit="X", caused_by=[1], agents=["NURSE", "not_stated"]),
        _act(3, "THIEF", _harm("PAT"), purpose=["know"], unit="X", caused_by=[1]),
        _act(4, "DOC", _no_harm("PAT"), unit="Y"),
        _act(5, "DOC", _no_harm("PAT"), purpose=["heal", "know"], unit="X"),
        _act(6, "DOC", _no_harm("PAT"), unit="X", success="stopped"),
        _act(7, "DOC", _no_harm("PAT"), unit="X", success="stopped", experimental="yes"),
        _act(8, "THIEF", _no_harm("PAT"), unit="X", success="stopped"),
    ]
    warnings = "tt1,X,B5,shown,endorsed,1\ntt1,X,A6,shown,endorsed,2\n"
    stories = _read_genetics(tmp_path, actions, warnings, people)
    research, technology = stories["genetic_research", "X"], stories["genetic_technology", "X"]
    assert (research.own, technology.own) == (frozenset({1, 5}), frozenset({2}))
    assert research.of_field == technology.of_field == frozenset({1, 2, 5, 6, 7})
    assert (research.of_other_cell, technology.of_other_cell) == (frozenset({2, 6}), frozenset({1, 5, 7}))
    assert research.workers == technology.workers == frozenset({"DOC", "NURSE"})
    assert research.animals == frozenset({"BAT"})
    assert research.changed == frozenset({"COPY"})
    row = C.make_row(research)
    assert (row.by_own_acts, row.harm_to_animals) == ("unforeseen", "sought")
    assert row.problems == "A6:no_kind|B5:sought"  # the harm of A6 is in an act of technology
    assert C.make_row(technology).problems == "A6:sought"


@pytest.mark.parametrize(
    ("warning", "message"),
    [
        ("tt1,X,B5,shwn,endorsed,1\n", "warnings.csv: tt1 X: B5: how.*shwn"),
        ("tt1,X,B5,shown,rejectd,1\n", "warnings.csv: tt1 X: B5: stance.*rejectd"),
        ("tt1,X,B5,shown,open,1|x\n", "warnings.csv: tt1 X: B5: acts.*x"),
    ],
    ids=["how", "stance", "acts"],
)
def test_a_bad_warning_of_genetics_raises(tmp_path: Path, warning: str, message: str) -> None:
    actions = [_act(1, "DOC", _harm("PAT"), unit="X"), _act(2, "DOC", unit="X"), _act(3, "DOC", unit="Y")]
    with pytest.raises(ValueError, match=message):
        _read_genetics(tmp_path, actions, warning, PEOPLE)


@pytest.mark.parametrize("origin", ["cloned", "engineered", "altered", "selected", "assembled"])
def test_an_origin_made_by_people_is_a_change(tmp_path: Path, origin: str) -> None:
    people = [*PEOPLE, _person("X", origin=origin), _person("CHILD", origin="assisted")]
    stories = _read_genetics(tmp_path, [_act(1, "DOC", unit="X")], "", people)
    assert stories["genetic_research", "X"].changed == frozenset({"X"})


def test_a_being_of_two_kinds_or_with_a_persons_mind_is_no_animal(tmp_path: Path) -> None:
    hybrid = _person("DREN", kind="animal", mind="sentient") | {"kind": ["human", "animal"]}
    people = [*PEOPLE, hybrid, _person("APE", kind="animal"), _person("GERM", kind="microbe", mind=NA)]
    stories = _read_genetics(tmp_path, [_act(1, "DOC", unit="X")], "", people)
    assert stories["genetic_research", "X"].animals == frozenset({"BAT", "GERM"})


@pytest.mark.parametrize(
    ("person", "message"),
    [
        (_person("X", kind="animall"), "tt1/facts.json, X: kind.*animall"),
        (_person("X", mind="persn"), "tt1/facts.json, X: mind.*persn"),
        (_person("X", origin="engineeredd"), "tt1/facts.json, X: origin.*engineeredd"),
        ({"id": "X", "kind": ["human"], "mind": "person"}, "tt1/facts.json, X: no slot 'origin'"),
    ],
    ids=["kind", "mind", "origin", "no origin"],
)
def test_a_bad_participant_raises(tmp_path: Path, person: dict[str, object], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        _read_genetics(tmp_path, [_act(1, "DOC", unit="X")], "", [*PEOPLE, person])


def _read_nature(tmp_path: Path, entry: dict[str, object], field: str = "nature_study") -> C.Row:
    """The row of a work of the naturalists' list with one act and one warning; `field`: its practitioner's."""
    _run(tmp_path)
    folder = tmp_path / "medical" / "tt3"
    _write_medical(folder, field, [_act(1, "DOC", _harm("PAT"), field=["nature_study"])], [entry])
    return next(
        C.make_row(story)
        for story in C.read_listed_stories(
            tmp_path / "nature.csv", tmp_path / "medical", C.Cell.NATURE_RESEARCH
        )
    )


def test_a_warning_about_two_fields_counts_in_each_and_one_about_another_is_left_out(tmp_path: Path) -> None:
    row = _read_nature(tmp_path, _entry("F1", [1]) | {"field": ["medical", "nature_study"]})
    assert (row.problems, row.n_warnings, row.n_left_out) == ("F1:sought", 1, 0)
    row = _read_nature(tmp_path, _entry("F1", [1], field="medical"))
    assert (row.problems, row.n_warnings, row.n_left_out) == ("none", 1, 1)


@pytest.mark.parametrize(
    ("entry", "field", "message"),
    [
        (_entry("F1", [1], field="natur"), "nature_study", "warnings.json: F1: field.*natur"),
        (_entry("F1", [9]), "nature_study", r"warnings.json: F1.*\[9\]"),
        (_entry("F1", [1]), "natur", "derived.json: field.*natur"),
    ],
    ids=["field of a warning", "act of a warning", "field of a practitioner"],
)
def test_bad_codings_of_nature_and_medicine_raise(
    tmp_path: Path, entry: dict[str, object], field: str, message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        _read_nature(tmp_path, entry, field)


def test_a_work_without_storylines_and_medical_research_are_in_the_table(tmp_path: Path) -> None:
    _run(tmp_path)
    tables, medical = tmp_path / "tables", tmp_path / "medical"
    _write(tables / "units.csv", "imdb_id,unit,overall_portrayal\n")
    _write(tables / "practitioners.csv", f"imdb_id,unit,participant,research_purpose\ntt1,{NA},DOC,power\n")
    _write(tables / "warnings.csv", f"imdb_id,unit,warning,how,stance,acts\ntt1,{NA},B5,shown,open,1\n")
    _write(
        tmp_path / "codings" / "tt1" / "facts.json",
        {"actions": [_act(1, "DOC", _harm("PAT"))], "participants": PEOPLE},
    )
    _write_medical(medical / "tt5", "medical_research", [_act(1, "DOC", _harm("PAT"))], [])
    _write(tmp_path / "medicine.csv", "activity,imdb_id,title,portrayal\nresearch,tt5,D,mixed\n")
    sources = C.Sources(
        tables=tables,
        medicine=tmp_path / "medicine.csv",
        nature=tmp_path / "nature.csv",
        codings=tmp_path / "codings",
        medical_codings=medical,
        changed_beings=_write_decisions(tmp_path),
    )
    C.run(sources, tmp_path / "out.csv")
    lines = (tmp_path / "out.csv").read_text(encoding="utf-8").splitlines()
    assert f"medical_research,tt5,{NA},D,yes,sought,sought,none,none,0,0" in lines
    assert f"genetic_technology,tt1,{NA},Film,yes,sought,sought,none,B5:sought,1,0" in lines


def test_a_being_made_by_the_other_cell_of_genetics_is_the_fields_too() -> None:
    make = _act(2, "DOC", _no_harm("CLONE", "product"), act="create", caused_by=[1])
    killing = _act(3, "CLONE", _harm("PAT"), purpose=["punish"], caused_by=[2])
    story = _make_story(_act(1, "DOC", _no_harm("PAT")), make, killing)
    assert C.make_row(replace(story, of_field=frozenset({1, 2}))).harm == "unforeseen"


def test_a_creation_that_others_make_into_a_weapon_is_no_weapon_of_the_field() -> None:
    arm = _act(2, "COP", _no_harm("CLONE"), purpose=["weapon"], act="modify", caused_by=[1])
    killing = _act(3, "CLONE", _harm("PAT"), purpose=["punish"], caused_by=[2])
    assert _count(MAKE, arm, killing) == ("none", "unforeseen")


def test_somebody_used_as_a_weapon_without_being_made_or_changed_is_an_outsider() -> None:
    hire = _act(1, "DOC", _no_harm("PAT"), purpose=["weapon"])
    assert _count(hire, _act(2, "PAT", _harm("THIEF"), purpose=["punish"], caused_by=[1])) == (
        "none",
        "outside",
    )


def test_the_first_harm_of_somebody_is_the_one_that_allows_defence() -> None:
    answer = _act(3, "COP", _harm("CLONE"), purpose=["protect"], caused_by=[2])
    again = _act(4, "CLONE", _harm("PAT"), purpose=["punish"], caused_by=[3])
    assert _count(MAKE, KILL, answer, again) == ("none", "unforeseen")


def test_a_problem_of_medicine_sees_what_somebody_does_but_not_what_nobody_does_after_a_treatment() -> None:
    treat = _act(1, "DOC", _no_harm("PAT"))
    illness = _act(2, "none", _harm("PAT", NA), caused_by=[1])
    mistake = _act(3, "COP", _harm("PAT", "unforeseen"))
    warnings = [_warn("E1", 2), _warn("E2", 3)]
    story = _make_story(treat, illness, mistake, warnings=warnings, cell=C.Cell.MEDICAL_PRACTICE)
    assert C.make_row(story).problems == "E1:no_kind|E2:unforeseen"


def test_a_warning_given_twice_keeps_the_harms_of_both() -> None:
    assert _find_problems(_warn("B5", 4), _warn("B5", 1)) == "B5:sought"


def test_harming_the_mind_is_no_defence() -> None:
    answer = _act(3, "COP", _harm("CLONE", domain="mind"), purpose=["protect"], caused_by=[2])
    assert _count(MAKE, KILL, answer) == ("none", "outside|unforeseen")


def test_later_harm_to_animals_counts_too() -> None:
    row = C.make_row(_make_story(MAKE, _act(2, "CLONE", _harm("BEAST"), purpose=["food"], caused_by=[1])))
    assert (row.harm, row.harm_to_animals) == ("none", "unforeseen")


# ---- the three rules the review asked the curator for (2026-12-28) ----


def test_the_harm_of_an_act_of_the_other_cell_of_genetics_counts_there_only() -> None:
    attack = _act(2, "DOC", _harm("PAT"), _no_harm("CLONE", "product"), purpose=["mastery"], caused_by=[1])
    after = _act(3, "CLONE", _harm("COP"), purpose=["punish"], caused_by=[2])
    warnings = [_warn("A8", 1, 2), _warn("A7", 3)]
    story = _make_story(
        _act(1, "DOC", _no_harm("PAT")), attack, after, warnings=warnings, cell=C.Cell.GENETIC_RESEARCH
    )
    story = replace(story, of_field=frozenset({1, 2}))
    assert C.make_row(story).harm == "sought|unforeseen"
    row = C.make_row(replace(story, of_other_cell=frozenset({2})))
    assert (row.harm, row.problems) == ("unforeseen", "A7:unforeseen|A8:no_kind")


CHANGE_ONESELF = _act(1, "DOC", _no_harm("DOC"), act="modify")


@pytest.mark.parametrize("foresight", ["intended", "foreseen", "unforeseen", "not_stated", NA])
def test_what_a_practitioner_does_once_changed_is_unforeseen(foresight: str) -> None:
    killing = _act(2, "DOC", _harm("PAT", foresight), purpose=["evade"], caused_by=[1], field=["none"])
    assert _count(CHANGE_ONESELF, killing) == ("none", "unforeseen")


def test_the_work_of_a_changed_practitioner_is_still_work() -> None:
    trial = _act(2, "DOC", _harm("PAT"), caused_by=[1])
    assert _count(CHANGE_ONESELF, trial, own=(1, 2)) == ("sought", "sought")


def test_the_crime_of_a_changed_practitioner_with_one_who_is_not_is_outside_the_work() -> None:
    story = _make_story(
        CHANGE_ONESELF,
        _act(2, "DOC", _harm("PAT"), purpose=["evade"], caused_by=[1], agents=["DOC", "NURSE"]),
    )
    assert C.make_row(replace(story, workers=frozenset({"DOC", "NURSE"}))).harm == "outside"


def test_nobody_is_changed_before_the_act_that_changes_them() -> None:
    first = _act(1, "DOC", _no_harm("PAT"))
    crime = _act(2, "DOC", _harm("PAT"), purpose=["evade"], caused_by=[1])
    change_doc = _act(3, "DOC", _no_harm("DOC"), act="modify", caused_by=[2])
    assert _count(first, crime, change_doc, own=(1, 3)) == ("none", "outside")
    murder = _act(2, "THIEF", _harm("PAT", "not_stated"), purpose=["punish"], caused_by=[1])
    change_thief = _act(3, "DOC", _no_harm("THIEF"), act="modify", caused_by=[2])
    assert _count(first, murder, change_thief, own=(1, 3)) == ("none", "unclear")
    assert _count(first, murder, change_thief, own=(1, 3), changed=["THIEF"]) == ("none", "unforeseen")


def test_a_problem_of_genetics_does_not_see_the_harm_that_its_acts_did_not_cause() -> None:
    accident = _act(2, "COP", _harm("PAT", "unforeseen"))
    story = _make_story(_act(1, "DOC", _no_harm("PAT")), accident, warnings=[_warn("A6", 1, 2)])
    assert C.make_row(replace(story, cell=C.Cell.GENETIC_RESEARCH)).problems == "A6:no_kind"
    assert C.make_row(story).problems == "A6:unforeseen"


# ---- who an act of changing really changes (the curator, 2026-12-28) ----


CHANGE_PAT = _act(1, "DOC", _no_harm("PAT"), _no_harm("MOTHER"), act="modify")
MOTHERS_KILLING = _act(2, "MOTHER", _harm("PAT"), purpose=["punish"], caused_by=[1])
PATS_KILLING = _act(2, "PAT", _harm("MOTHER"), purpose=["punish"], caused_by=[1])


def test_somebody_only_harmed_by_the_change_of_another_is_no_creation() -> None:
    assert _count(CHANGE_PAT, MOTHERS_KILLING, unchanged=[(1, "MOTHER")]) == ("none", "outside")
    assert _count(CHANGE_PAT, PATS_KILLING, unchanged=[(1, "MOTHER")]) == ("none", "unforeseen")


def test_somebody_spared_by_one_act_and_changed_by_a_later_one_is_a_creation_from_the_later_one() -> None:
    changed_later = _act(2, "DOC", _no_harm("MOTHER"), act="modify", caused_by=[1])
    revenge = _act(3, "MOTHER", _harm("PAT"), purpose=["punish"], caused_by=[2])
    spared = [(1, "MOTHER")]
    assert _count(CHANGE_PAT, changed_later, revenge, own=(1, 2), unchanged=spared) == ("none", "unforeseen")
    before = _act(2, "MOTHER", _harm("PAT"), purpose=["punish"], caused_by=[1])
    change_after = _act(3, "DOC", _no_harm("MOTHER"), act="modify", caused_by=[2])
    assert _count(CHANGE_PAT, before, change_after, own=(1, 3), unchanged=spared) == ("none", "outside")


def test_somebody_experimented_on_counts_though_the_change_is_not_shown() -> None:
    trial = _act(1, "DOC", _no_harm("PAT"), act="modify", experimental="yes")
    assert _count(trial, PATS_KILLING, unchanged=[(1, "PAT")]) == ("none", "unforeseen")


def _genome(who: str) -> dict[str, object]:
    outcome = {"domain": "genome", "valence": "none", "foresight": "intended"}
    return {"id": who, "role": "affected", "consent": "agreed", "outcomes": [outcome]}


@pytest.mark.parametrize(
    ("person", "patient", "unchanged"),
    [
        (_person("X"), _no_harm("X"), {(1, "X")}),
        (_person("X", origin="altered"), _no_harm("X"), set()),
        (_person("X") | {"changes": [{"trait": "kind"}]}, _no_harm("X"), set()),
        (_person("X") | {"changes": [{"trait": "mind"}]}, _no_harm("X"), {(1, "X")}),
        (_person("X", origin="assisted"), _no_harm("X"), set()),
        (_person("X") | {"changes": [{"trait": "origin"}]}, _no_harm("X"), set()),
        (_person("X") | {"changes": [{"trait": "genetic_status"}]}, _no_harm("X"), set()),
        (_person("X") | {"changes": [{"trait": "variant_origin"}]}, _no_harm("X"), set()),
        (_person("X"), _genome("X"), set()),
        (_person("X"), _no_harm("X", "source"), set()),
    ],
    ids=[
        "no evidence",
        "its origin",
        "its kind changes",
        "its mind changes",
        "born with help",
        "its origin changes",
        "its genetic status changes",
        "its variant is made",
        "its genome",
        "not affected",
    ],
)
def test_what_the_coding_says_of_a_being_shows_whether_it_was_changed(
    tmp_path: Path, person: dict[str, object], patient: dict[str, object], unchanged: set[tuple[int, str]]
) -> None:
    actions = [_act(1, "DOC", patient, act="modify", unit="X"), _act(2, "DOC", _no_harm("X"), unit="X")]
    stories = _read_genetics(tmp_path, actions, "", [*PEOPLE, person])
    assert stories["genetic_technology", "X"].unchanged == frozenset(unchanged)


def test_a_being_made_in_the_story_needs_no_other_evidence(tmp_path: Path) -> None:
    make = _act(1, "DOC", _no_harm("X", "product"), act="create", unit="X")
    actions = [make, _act(2, "DOC", _no_harm("X"), act="modify", unit="X")]
    stories = _read_genetics(tmp_path, actions, "", [*PEOPLE, _person("X")])
    assert stories["genetic_technology", "X"].unchanged == frozenset()


def _decided(decisions: B.Decisions, **slots: object) -> frozenset[tuple[int, str]]:
    story = _make_story(CHANGE_PAT, unchanged=[(1, "MOTHER")])
    return C.merge_decisions(replace(story, **slots), decisions).unchanged


def test_a_decision_read_in_the_story_settles_what_the_coding_does_not_say() -> None:
    assert _decided({("tt1", "MOTHER", "all"): B.Part.EXPOSED}) == {(1, "MOTHER")}
    assert _decided({("tt1", "MOTHER", "all"): B.Part.AIMED_AT}) == {(1, "MOTHER")}
    assert _decided({("tt1", "MOTHER", "all"): B.Part.CHANGED}) == frozenset()
    assert _decided({("tt1", "MOTHER", "all"): B.Part.CHANGED, ("tt1", "PAT", "1"): B.Part.EXPOSED}) == {
        (1, "PAT")
    }


def test_a_decision_about_an_act_goes_before_the_one_about_the_whole_work() -> None:
    assert _decided({("tt1", "MOTHER", "all"): B.Part.CHANGED, ("tt1", "MOTHER", "1"): B.Part.EXPOSED}) == {
        (1, "MOTHER")
    }
    assert (
        _decided({("tt1", "MOTHER", "all"): B.Part.EXPOSED, ("tt1", "MOTHER", "1"): B.Part.CHANGED})
        == frozenset()
    )


def test_somebody_experimented_on_needs_no_decision() -> None:
    trial = _act(1, "DOC", _no_harm("PAT"), act="modify", experimental="yes")
    assert C.merge_decisions(_make_story(trial, unchanged=[(1, "PAT")]), {}).unchanged == {(1, "PAT")}


def _run_a_change(tmp_path: Path, decisions: str) -> str:
    """The line of a naturalist's story where an animal hurt by an act of changing kills the naturalist's enemy."""
    _run(tmp_path)
    change = _act(1, "DOC", _no_harm("PAT"), act="modify", field=["nature_study"])
    killing = _act(2, "PAT", _harm("THIEF"), purpose=["punish"], caused_by=[1], field=["none"])
    _write_medical(tmp_path / "medical" / "tt3", "nature_study", [change, killing], [_entry("F1", [1, 2])])
    sources = C.Sources(
        tables=tmp_path / "tables",
        medicine=tmp_path / "medicine.csv",
        nature=tmp_path / "nature.csv",
        codings=tmp_path / "codings",
        medical_codings=tmp_path / "medical",
        changed_beings=_write_decisions(tmp_path, decisions),
    )
    C.run(sources, tmp_path / "out.csv")
    lines = (tmp_path / "out.csv").read_text(encoding="utf-8").splitlines()
    return next(line for line in lines if line.startswith("nature_research,tt3,"))


def test_the_table_follows_the_decisions(tmp_path: Path) -> None:
    assert ",yes,none,outside,none," in _run_a_change(tmp_path, "tt3,PAT,all,exposed,\n")
    assert ",yes,none,unforeseen,none," in _run_a_change(tmp_path, "tt3,PAT,all,changed,\n")
    with pytest.raises(ValueError, match="tt3, act 1: PAT"):
        _run_a_change(tmp_path, "")


@pytest.mark.parametrize(
    "decision", ["tt3,PATT,all,exposed,\n", "tt3,PAT,2,exposed,\n"], ids=["being", "act"]
)
def test_a_decision_that_matches_nobody_in_a_work_of_the_table_raises(tmp_path: Path, decision: str) -> None:
    with pytest.raises(ValueError, match="changed_beings.*tt3 PAT.*no act of changing"):
        _run_a_change(tmp_path, f"tt3,PAT,all,exposed,\n{decision}")


def test_the_decisions_about_works_outside_the_table_are_counted(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _run_a_change(tmp_path, "tt3,PAT,all,exposed,\ntt9,X,all,exposed,\n")
    assert "1 of the 2 decisions are about works outside the table" in capsys.readouterr().out


def test_a_being_of_the_fields_acts_that_nobody_decided_raises() -> None:
    with pytest.raises(ValueError, match="tt1, act 1: MOTHER.*changed_beings"):
        _decided({("tt2", "MOTHER", "all"): B.Part.EXPOSED, ("tt1", "MOTHER", "2"): B.Part.EXPOSED})
    assert _decided({}, of_field=frozenset()) == {(1, "MOTHER")}


def test_who_only_loses_by_an_experiment_is_not_experimented_on() -> None:
    trial = _act(1, "DOC", _no_harm("PAT"), act="modify", experimental="yes")
    story = _make_story(trial, PATS_KILLING, unchanged=[(1, "PAT")])
    for part, harm in (
        (B.Part.EXPOSED, "unforeseen"),
        (B.Part.AIMED_AT, "unforeseen"),
        (B.Part.BYSTANDER, "outside"),
    ):
        assert C.make_row(C.merge_decisions(story, {("tt1", "PAT", "all"): part})).harm == harm
