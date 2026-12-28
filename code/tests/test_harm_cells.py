"""Tests of the table of the harm and the problems in seeking and in applying knowledge (code/harm_cells.py)."""

import json
from collections.abc import Collection, Mapping
from dataclasses import replace
from pathlib import Path

import pytest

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
) -> C.Story:
    """A story whose work is blamed, unless `warnings` says otherwise, for everything in it."""
    path = Path("tt1/facts.json")
    acts = tuple(R.parse_act(act, path) for act in actions)
    blamed = [C.Warning(code="A7", acts=frozenset(act.order for act in acts), told="shown")]
    return C.Story(
        cell=cell,
        imdb_id="tt1",
        unit=NA,
        title="A",
        acts=acts,
        harms=C.parse_harms(actions, path),
        animals=frozenset({"BEAST"}),
        changed=frozenset(changed),
        workers=frozenset({"DOC"}),
        own=frozenset(own),
        of_field=frozenset(own),
        warnings=tuple(blamed if warnings is None else warnings),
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
    other = C.Warning(code="A7", acts=frozenset({1}), told="shown")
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


def _warn(code: str, *acts: int, told: str = "shown") -> C.Warning:
    return C.Warning(code=code, acts=frozenset(acts), told=told)


def test_a_problem_takes_the_most_deliberate_harm_in_the_acts_given_for_it() -> None:
    assert _find_problems(_warn("B5", 1, 3)) == "B5:accepted"
    assert _find_problems(_warn("B5", 1, 3, 4)) == "B5:sought"
    assert _find_problems(_warn("B5", 1), _warn("B5", 4), _warn("A6", 1)) == "A6:unforeseen|B5:sought"


def test_a_problem_only_voiced_or_with_harm_outside_the_work_is_not_told() -> None:
    assert _find_problems(_warn("B5", 4, told="voiced"), _warn("A6", 2)) == "A6:not_told|B5:not_told"


def test_a_problem_of_genetics_counts_in_a_cell_only_through_its_acts_or_what_they_caused() -> None:
    assert _find_problems(_warn("B5", 5), _warn("B6"), _warn("A6", 2)) == "A6:not_told"
    assert _find_problems(_warn("B5", 5)) == "none"


def test_a_problem_of_the_other_fields_counts_whatever_acts_it_has() -> None:
    found = _find_problems(_warn("B5", 5), _warn("B6"), cell=C.Cell.MEDICAL_RESEARCH)
    assert found == "B5:not_told|B6:not_told"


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
    return {"id": who, "origin": origin, "kind": [kind], "mind": mind}


PEOPLE = [
    _person("DOC"),
    _person("PAT"),
    _person("BAT", kind="animal", mind="sentient"),
    {"id": "LAW", "abstract": "x"},
]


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
    )
    C.run(sources, tmp_path / "out.csv")
    return (tmp_path / "out.csv").read_text(encoding="utf-8")


def test_the_table_has_a_row_per_story_and_cell(tmp_path: Path) -> None:
    na4 = ",".join([NA] * 4)
    assert _run(tmp_path) == (
        "cell,imdb_id,unit,title,counted,by_own_acts,harm,harm_to_animals,problems\n"
        f"nature_research,tt3,{NA},Bats,yes,outside,outside|unforeseen,accepted,F1:unforeseen|F2:sought\n"
        "genetic_research,tt1,X,Film,yes,unforeseen,unforeseen,none,B5:unforeseen\n"
        f"genetic_research,tt1,Y,Film,no,{na4}\n"
        f"medical_practice,tt2,{NA},C,yes,accepted,accepted,none,none\n"
        "genetic_technology,tt1,X,Film,yes,sought,sought,none,B5:sought\n"
        f"genetic_technology,tt1,Y,Film,no,{na4}\n"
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
