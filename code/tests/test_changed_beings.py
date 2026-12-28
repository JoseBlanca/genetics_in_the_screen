"""Tests of whom the acts that change really change (code/changed_beings.py)."""

import json
from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest

import changed_beings as B

HEADER = "imdb_id,being,name,act,part,reason\n"


def _patient(who: str, role: str = "affected", domain: str = "body") -> dict[str, object]:
    return {"id": who, "role": role, "outcomes": [{"domain": domain, "valence": "harm"}]}


def _act(
    order: int, act: str, *patients: Mapping[str, object], success: str = "achieved"
) -> dict[str, object]:
    return {"order": order, "act": act, "success": success, "patients": list(patients)}


def _being(who: str, origin: str = "natural", *traits: str) -> dict[str, object]:
    return {"id": who, "origin": origin, "changes": [{"trait": trait} for trait in traits]}


INFECTION = _act(1, "modify", _patient("MOTHER"), _patient("CHILD"))


def _make_facts(
    *acts: Mapping[str, object], beings: Sequence[Mapping[str, object]]
) -> dict[str, Sequence[Mapping[str, object]]]:
    return {"actions": acts, "participants": [*beings, {"id": "LAW", "abstract": "practice"}]}


@pytest.mark.parametrize(
    ("being", "acts"),
    [
        (_being("CHILD", "altered"), [INFECTION]),
        (_being("CHILD", "assisted"), [INFECTION]),
        (_being("CHILD", "natural", "kind"), [INFECTION]),
        (_being("CHILD", "natural", "genetic_status"), [INFECTION]),
        (_being("CHILD"), [INFECTION, _act(2, "modify", _patient("CHILD", domain="genome"))]),
        (_being("CHILD"), [INFECTION, _act(2, "create", _patient("CHILD", "product"))]),
    ],
    ids=["origin", "born with help", "kind", "genetic status", "genome", "made"],
)
def test_the_coding_shows_who_was_changed_and_the_rest_is_read(
    being: dict[str, object], acts: list[dict[str, object]]
) -> None:
    facts = _make_facts(*acts, beings=[_being("MOTHER"), being])
    parts = B.find_parts("tt1", facts, {("tt1", "MOTHER", "all"): B.Part.EXPOSED})
    assert (parts[1, "MOTHER"], parts[1, "CHILD"]) == (B.Part.EXPOSED, B.Part.CHANGED)


@pytest.mark.parametrize(
    "facts",
    [
        _make_facts(INFECTION, beings=[_being("MOTHER", "natural", "mind"), _being("CHILD", "altered")]),
        _make_facts(
            INFECTION,
            _act(2, "care", _patient("MOTHER", domain="genome")),
            beings=[_being("MOTHER"), _being("CHILD", "altered")],
        ),
    ],
    ids=["no evidence", "a genome altered by another kind of act"],
)
def test_somebody_neither_shown_nor_read_raises(facts: dict[str, Sequence[Mapping[str, object]]]) -> None:
    of_others = {("tt2", "MOTHER", "all"): B.Part.EXPOSED, ("tt1", "MOTHER", "2"): B.Part.EXPOSED}
    with pytest.raises(ValueError, match=r"tt1, act 1: MOTHER.*changed_beings"):
        B.find_parts("tt1", facts, of_others)


def test_what_was_read_goes_before_the_coding_and_an_act_before_the_whole_work() -> None:
    beings = [_being("MOTHER", "altered"), _being("CHILD", "altered")]
    facts = _make_facts(INFECTION, _act(2, "modify", _patient("CHILD")), beings=beings)
    read = {("tt1", "CHILD", "all"): B.Part.BYSTANDER, ("tt1", "CHILD", "2"): B.Part.AIMED_AT}
    assert B.find_parts("tt1", facts, read) == {
        (1, "CHILD"): B.Part.BYSTANDER,
        (1, "MOTHER"): B.Part.CHANGED,
        (2, "CHILD"): B.Part.AIMED_AT,
    }


def test_an_act_that_was_stopped_changes_nobody() -> None:
    stopped = _act(1, "modify", _patient("CHILD"), _patient("MOTHER"), success="stopped")
    facts = _make_facts(stopped, beings=[_being("CHILD", "altered"), _being("MOTHER")])
    parts = B.find_parts("tt1", facts, {("tt1", "MOTHER", "all"): B.Part.BYSTANDER})
    assert parts == {(1, "CHILD"): B.Part.AIMED_AT, (1, "MOTHER"): B.Part.BYSTANDER}


def test_only_those_affected_by_an_act_that_modifies_are_listed() -> None:
    acts = [_act(1, "modify", _patient("CHILD", "source")), _act(2, "care", _patient("CHILD"))]
    assert B.find_parts("tt1", _make_facts(*acts, beings=[_being("CHILD")]), {}) == {}


def test_the_table_is_sorted_and_says_the_part_of_each(tmp_path: Path) -> None:
    for work in ("tt2", "tt1"):
        folder = tmp_path / "codings" / work
        folder.mkdir(parents=True)
        facts = _make_facts(INFECTION, beings=[_being("MOTHER"), _being("CHILD", "altered")])
        (folder / "facts.json").write_text(json.dumps(facts), encoding="utf-8")
    decisions = tmp_path / "read.csv"
    decisions.write_text(HEADER + "tt1,MOTHER,,all,exposed,\ntt2,MOTHER,,1,bystander,\n", encoding="utf-8")
    B.run(tmp_path / "codings", decisions, tmp_path / "out.csv")
    assert (tmp_path / "out.csv").read_text(encoding="utf-8") == (
        "imdb_id,order,being,part\ntt1,1,CHILD,changed\ntt1,1,MOTHER,exposed\ntt2,1,CHILD,changed\n"
        "tt2,1,MOTHER,bystander\n"
    )


def test_a_folder_without_codings_raises(tmp_path: Path) -> None:
    (tmp_path / "read.csv").write_text(HEADER, encoding="utf-8")
    with pytest.raises(ValueError, match=r"no work with facts\.json"):
        B.run(tmp_path, tmp_path / "read.csv", tmp_path / "out.csv")


@pytest.mark.parametrize(
    ("rows", "message"),
    [
        ("tt1,X,,all,maybe,\n", r"tt1 X: part.*maybe"),
        ("tt1,X,,first,exposed,\n", r"tt1 X: act.*first"),
        ("tt1,X,,all,exposed,\ntt1,X,,all,changed,\n", r"tt1 X.*twice"),
    ],
    ids=["value", "act", "twice"],
)
def test_a_bad_decision_raises(tmp_path: Path, rows: str, message: str) -> None:
    path = tmp_path / "read.csv"
    path.write_text(HEADER + rows, encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        B.read_decisions(path)
