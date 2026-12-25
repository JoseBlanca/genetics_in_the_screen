"""Tests of the warnings adjudication: the cases put to the adjudicator, and the merge of the
decisions with what the two coders agree on (code/warning_adjudication.py)."""

from collections.abc import Mapping

import pytest

import warning_adjudication as wa


def _entry(warning: str, unit: str = "not_applicable", **fields: object) -> dict[str, object]:
    base: dict[str, object] = {
        "warning": warning,
        "other_warning": "not_applicable",
        "field": ["genetic"],
        "unit": unit,
        "sentence": f"{warning} sentence",
        "sufferers": "humanity",
        "weight": "central",
        "how": "shown",
        "stance": "endorsed",
        "framing": "genetic",
        "acts": [1],
        "agents": ["MI"],
        "evidence": ["line [wikipedia_en]"],
    }
    return base | fields


def _coding(
    *entries: dict[str, object], none_reason: str = "not_applicable", doubts: tuple[str, ...] = ()
) -> dict[str, object]:
    return {
        "imdb_id": "tt1",
        "coder": "c",
        "entries": list(entries),
        "none_reason": none_reason,
        "doubts": list(doubts),
    }


FIRST = _coding(_entry("A1"), _entry("B3", weight="passing"), _entry("C4"))
SECOND = _coding(_entry("A1", acts=[2], agents=["NE"]), _entry("B3"), _entry("D1"))


def test_the_cases_are_the_entries_one_coder_made_and_the_fields_that_differ() -> None:
    cases = wa.find_cases("tt1", FIRST, SECOND)
    assert [(case.case_id, case.differs) for case in cases] == [
        ("tt1-2", ("weight",)),
        ("tt1-3", ()),
        ("tt1-4", ()),
    ]
    assert cases[1].first is not None  # C4: coder 1 only
    assert cases[1].second is None
    assert cases[2].first is None  # D1: coder 2 only
    assert cases[2].second is not None


def test_other_entries_are_never_matched() -> None:
    other = _entry("other", other_warning="genes will be sold")
    cases = wa.find_cases("tt1", _coding(other), _coding(dict(other)))
    assert [(case.first is None, case.second is None) for case in cases] == [(False, True), (True, False)]


def test_works_whose_coders_agree_have_no_case() -> None:
    assert wa.find_cases("tt1", FIRST, FIRST) == ()


def test_the_cases_file_shows_both_entries_and_the_differing_fields() -> None:
    text = wa.format_cases([("tt1", "Film", FIRST, SECOND)])
    assert "# tt1 Film" in text
    assert "## tt1-2: unit not_applicable, B3" in text
    assert "Differ in: **weight**: passing | central" in text
    assert "Entered by coder 1 only." in text
    assert "- not_applicable: A1 (A1 sentence)" in text  # what both coders entered


DECISIONS: Mapping[str, wa.Decision] = {
    "tt1-2": wa.Decision(keep=True, values={"weight": "central"}, why="drives the plot"),
    "tt1-3": wa.Decision(keep=False, values={}, why="stretches the story"),
    "tt1-4": wa.Decision(keep=True, values={}, why="neighbours shun the child"),
}


def test_the_merge_keeps_agreed_entries_and_applies_the_decisions() -> None:
    settled = wa.merge_work("tt1", FIRST, SECOND, DECISIONS, "adj-b01")
    entries = settled.entries
    assert [(e["warning"], e["weight"]) for e in entries] == [
        ("A1", "central"),
        ("B3", "central"),
        ("D1", "central"),
    ]
    assert entries[0]["acts"] == [1, 2]
    assert entries[0]["agents"] == ["MI", "NE"]
    assert settled.coder == "adj-b01"
    assert settled.none_reason == "not_applicable"


def test_a_decision_may_take_the_second_coders_text() -> None:
    first = _coding(_entry("A1", sentence="one", weight="passing"))
    second = _coding(_entry("A1", sentence="two"))
    decision = wa.Decision(keep=True, values={"weight": "central"}, why="x", text_from=wa.Coder.SECOND)
    settled = wa.merge_work("tt1", first, second, {"tt1-1": decision}, "adj")
    assert settled.entries[0]["sentence"] == "two"


def test_an_other_entry_can_be_moved_under_a_code() -> None:
    other = _entry("other", other_warning="genes will be sold")
    decision = wa.Decision(keep=True, values={"warning": "B4", "other_warning": "not_applicable"}, why="x")
    settled = wa.merge_work("tt1", _coding(other), _coding(), {"tt1-1": decision}, "adj")
    assert (settled.entries[0]["warning"], settled.entries[0]["other_warning"]) == (
        "B4",
        "not_applicable",
    )


@pytest.mark.parametrize(
    ("decisions", "message"),
    [
        ({k: v for k, v in DECISIONS.items() if k != "tt1-3"}, "no decision"),
        ({**DECISIONS, "tt1-9": DECISIONS["tt1-3"]}, "no such case"),
        ({**DECISIONS, "tt1-2": wa.Decision(keep=True, values={}, why="x")}, "weight"),
        ({**DECISIONS, "tt1-2": wa.Decision(keep=True, values={"weight": "huge"}, why="x")}, "huge"),
    ],
    ids=["missing_decision", "unknown_case", "differing_field_not_set", "unknown_value"],
)
def test_bad_decisions_are_errors(decisions: Mapping[str, wa.Decision], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        wa.merge_work("tt1", FIRST, SECOND, decisions, "adj")


def test_a_second_entry_of_the_same_code_and_unit_is_an_error() -> None:
    first = _coding(_entry("A1"), _entry("other", other_warning="x"))
    decision = wa.Decision(keep=True, values={"warning": "A1", "other_warning": "not_applicable"}, why="x")
    with pytest.raises(ValueError, match="A1"):
        wa.merge_work("tt1", first, _coding(_entry("A1")), {"tt1-2": decision}, "adj")


def test_a_work_left_with_no_entry_takes_the_reason_given() -> None:
    first = _coding(_entry("C4"))
    second = _coding(none_reason="No danger is attached to genetics.")
    decision = wa.Decision(keep=False, values={}, why="x")
    settled = wa.merge_work("tt1", first, second, {"tt1-1": decision}, "adj")
    assert (settled.entries, settled.none_reason) == ((), "No danger is attached to genetics.")


def test_a_work_left_with_no_entry_and_no_reason_is_an_error() -> None:
    decision = wa.Decision(keep=False, values={}, why="x")
    with pytest.raises(ValueError, match="none_reason"):
        wa.merge_work(
            "tt1", _coding(_entry("C4")), _coding(_entry("D1")), {"tt1-1": decision, "tt1-2": decision}, "adj"
        )


def test_the_doubts_of_both_coders_are_kept_when_the_work_had_cases() -> None:
    first = _coding(_entry("A1"), doubts=("d1",))
    second = _coding(doubts=("d2",))
    decision = wa.Decision(keep=True, values={}, why="x")
    assert wa.merge_work("tt1", first, second, {"tt1-1": decision}, "adj").doubts == ("d1", "d2")
    assert wa.merge_work("tt1", first, first, {}, "adj").doubts == ("d1",)


def test_decisions_are_parsed_from_the_adjudicators_json() -> None:
    parsed = wa.parse_decisions(
        {
            "tt1-2": {"keep": "yes", "set": {"weight": "central"}, "why": "w"},
            "tt1-3": {"keep": "no", "set": {}, "why": "w", "none_reason": "None.", "text_from": "coder_2"},
        },
        "decisions.json",
    )
    assert parsed["tt1-2"] == wa.Decision(keep=True, values={"weight": "central"}, why="w")
    assert parsed["tt1-3"].none_reason == "None."
    assert parsed["tt1-3"].text_from == wa.Coder.SECOND


def test_a_decision_without_keep_is_an_error() -> None:
    with pytest.raises(ValueError, match="keep"):
        wa.parse_decisions({"tt1-2": {"set": {}, "why": "w"}}, "decisions.json")


# ------------------------------------------------------------------ from the review (2026-12-21)


def test_a_coder_entering_a_code_twice_in_a_unit_is_an_error() -> None:
    with pytest.raises(ValueError, match="A1 twice"):
        wa.pair_entries(_coding(_entry("A1"), _entry("A1", sentence="again")), _coding())


def test_acts_that_are_not_a_list_are_an_error() -> None:
    first = _coding(_entry("A1", acts=1))
    with pytest.raises(TypeError, match="acts"):
        wa.merge_work("tt1", first, _coding(_entry("A1")), {}, "adj")


def test_one_decisions_file_settles_several_works() -> None:
    other = {**SECOND, "imdb_id": "tt10"}
    decisions = {
        **DECISIONS,
        "tt10-2": wa.Decision(keep=True, values={"weight": "central"}, why="x"),
        "tt10-3": wa.Decision(keep=True, values={}, why="x"),
        "tt10-4": wa.Decision(keep=True, values={}, why="x"),
    }
    assert len(wa.merge_work("tt1", FIRST, SECOND, decisions, "adj").entries) == 3
    assert len(wa.merge_work("tt10", {**FIRST, "imdb_id": "tt10"}, other, decisions, "adj").entries) == 4


def test_decisions_for_cases_outside_the_batch_are_an_error() -> None:
    with pytest.raises(ValueError, match="tt7-1"):
        wa.check_decision_ids({"tt1-2": DECISIONS["tt1-2"], "tt7-1": DECISIONS["tt1-3"]}, {"tt1-2"})


@pytest.mark.parametrize(
    ("raw", "message"),
    [
        ({"keep": "yes", "why": "w"}, "tt1-1: missing set"),
        ({"keep": "yes", "set": {}}, "tt1-1: missing why"),
        ({"keep": "yes", "set": "weight", "why": "w"}, "tt1-1: set must map"),
        ({"keep": "yes", "set": {}, "why": "w", "text_from": "coder_3"}, "tt1-1: text_from"),
        ({"keep": "maybe", "set": {}, "why": "w"}, "tt1-1: keep"),
    ],
    ids=["no_set", "no_why", "set_not_object", "bad_text_from", "bad_keep"],
)
def test_a_malformed_decision_is_an_error_naming_the_case(raw: dict[str, object], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        wa.parse_decisions({"tt1-1": raw}, "decisions.json")


@pytest.mark.parametrize(
    ("values", "message"),
    [({"warning": "Z9"}, "Z9"), ({"sentence": "new"}, "sentence")],
    ids=["unknown_code", "unsettable_field"],
)
def test_a_decision_may_set_only_listed_fields_and_values(values: dict[str, str], message: str) -> None:
    decisions = {**DECISIONS, "tt1-4": wa.Decision(keep=True, values=values, why="x")}
    with pytest.raises(ValueError, match=message):
        wa.merge_work("tt1", FIRST, SECOND, decisions, "adj")


def test_a_dropped_case_needs_no_values_and_a_decision_can_give_the_none_reason() -> None:
    decision = wa.Decision(keep=False, values={}, why="x", none_reason="Only a mention.")
    settled = wa.merge_work(
        "tt1", _coding(_entry("C4", weight="passing")), _coding(_entry("C4")), {"tt1-1": decision}, "adj"
    )
    assert (settled.entries, settled.none_reason) == ((), "Only a mention.")


def test_the_cases_file_shows_one_sided_other_entries_and_doubts() -> None:
    first = _coding(_entry("A1"), doubts=("is A1 central?",))
    second = _coding(_entry("A1"), _entry("other", other_warning="genes will be sold"))
    text = wa.format_cases([("tt1", "Film", first, second), ("tt2", "Agreed", FIRST, FIRST)])
    assert "Entered by coder 2 only." in text
    assert "  - general warning: genes will be sold" in text
    assert "Doubts of coder 1: ['is A1 central?']" in text
    assert "tt2" not in text


def test_the_case_keys_say_which_entry_each_case_is() -> None:
    keys = wa.make_case_keys(wa.find_cases("tt1", FIRST, SECOND))
    assert keys == {
        "tt1-2": "not_applicable|B3|both",
        "tt1-3": "not_applicable|C4|coder_1",
        "tt1-4": "not_applicable|D1|coder_2",
    }


def test_a_differing_field_is_a_case_the_decision_settles_with_a_list() -> None:
    first = _coding(_entry("A1", field=["genetic", "medical"]))
    second = _coding(_entry("A1"))
    (case,) = wa.find_cases("tt1", first, second)
    assert case.differs == ("field",)
    assert wa.find_cases("tt1", first, _coding(_entry("A1", field=["medical", "genetic"]))) == ()
    raw = {"tt1-1": {"keep": "yes", "set": {"field": ["medical", "genetic"]}, "why": "both"}}
    settled = wa.merge_work("tt1", first, second, wa.parse_decisions(raw, "decisions.json"), "adj")
    assert settled.entries[0]["field"] == ["medical", "genetic"]


@pytest.mark.parametrize(
    "value",
    ["genetic", ["surgery"], [], ["genetic", "genetic"]],
    ids=["a text", "no field", "empty", "twice"],
)
def test_a_decision_cannot_set_a_broken_field(value: object) -> None:
    first, second = _coding(_entry("A1", field=["genetic", "medical"])), _coding(_entry("A1"))
    raw = {"tt1-1": {"keep": "yes", "set": {"field": value}, "why": "w"}}
    with pytest.raises(ValueError, match="cannot set field"):
        wa.merge_work("tt1", first, second, wa.parse_decisions(raw, "decisions.json"), "adj")
