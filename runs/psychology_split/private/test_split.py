"""Tests of the psychology split. Run: uv run pytest runs/psychology_split/private/test_split.py -p no:cacheprovider"""

import sys
from pathlib import Path

import pytest

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1])]
from check import find_problems
from results import calc_wilson, choose_settled, compare_pair, describe, join_care, make_field_rows, select_only_care


def make_answer(**changes):
    kinds = {k: {"value": "not_shown", "reason": "nothing near it"} for k in ("care", "imposed_care", "experiment", "other_ends")}
    acts = {"care": [1], "imposed_care": [], "experiment": [], "other_ends": [], "not_sorted": [2]}
    return {"imdb_id": "tt1", "acts": acts, **kinds, "care": {"value": "mixed", "reason": "r"}, "doubts": []} | changes


def test_wilson_interval_matches_statsmodels():
    # statsmodels proportion_confint(17, 98, method="wilson") = 0.1112, 0.2603
    assert calc_wilson(17, 98) == (11, 26)


def test_describe_counts_each_value_and_gives_percentages():
    # intervals: statsmodels proportion_confint(3, 6) = 0.188, 0.812 and (1, 6) = 0.030, 0.564, method="wilson"
    values = ["negative", "negative", "negative", "mixed", "neutral", "positive"]
    assert describe("x", values) == ("x", 6, 3, 1, 1, 1, 50, "19-81", 17, "3-56")


def make_values(care="not_shown", imposed_care="not_shown", experiment="not_shown", other_ends="not_shown"):
    return {"care": care, "imposed_care": imposed_care, "experiment": experiment, "other_ends": other_ends}


def make_coded(coder, **values):
    return {k: {"value": v} for k, v in make_values(**values).items()} | {"coder": coder}


def test_the_first_coder_is_kept_when_the_values_agree():
    first, second = make_coded("first", care="mixed"), make_coded("second", care="mixed")
    assert choose_settled(first, second, []) is first


def test_the_third_reader_decides_when_a_value_differs():
    first, second, third = make_coded("first", care="mixed"), make_coded("second", care="negative"), make_coded("third", care="positive")
    assert choose_settled(first, second, [third]) is third


@pytest.mark.parametrize(
    ("second", "third"),
    [
        (make_coded("second", care="negative"), []),
        (make_coded("second", care="mixed"), [make_coded("third", care="mixed")]),
        (make_coded("second", care="negative"), [make_coded("third", care="negative", experiment="mixed")]),
    ],
    ids=["differ without a third", "third though they agree", "third changes an agreed value"],
)
def test_a_wrong_use_of_the_third_reader_stops_the_count(second, third):
    with pytest.raises(AssertionError):
        choose_settled(make_coded("first", care="mixed"), second, third)


def test_pairs_count_only_works_with_both_kinds_and_put_mixed_level_with_neutral():
    value = {
        "a": make_values(care="positive", other_ends="negative"),
        "b": make_values(care="mixed", other_ends="negative"),
        "c": make_values(care="mixed", other_ends="neutral"),
        "d": make_values(care="negative", other_ends="positive"),
        "e": make_values(care="negative"),
        "f": make_values(care="cannot_tell", other_ends="negative"),
    }
    assert compare_pair(value, "care", "other_ends") == (4, 2, 1, 1, 1, 2)


def test_only_care_leaves_out_works_with_any_other_kind():
    value = {
        "a": make_values(care="mixed"),
        "b": make_values(care="mixed", imposed_care="negative"),
        "c": make_values(care="mixed", other_ends="cannot_tell"),
        "d": make_values(other_ends="negative"),
    }
    assert select_only_care(value) == ["a"]


def test_describe_refuses_a_value_that_is_not_a_portrayal():
    with pytest.raises(AssertionError):
        describe("x", ["negative", "cannot_tell"])


def test_a_right_answer_has_no_problems():
    assert find_problems(make_answer(), "tt1", {1, 2}, {1, 2, 3}) == []


@pytest.mark.parametrize(
    ("changes", "expected", "known", "message"),
    [
        ({}, {1, 2, 3}, {1, 2, 3}, "missing acts [3]"),
        ({"doubts": ["d"]}, {1}, {1}, "unknown acts [2]"),
        ({"care": {"value": "not_shown", "reason": "r"}}, {1, 2}, {1, 2}, "not_shown with acts"),
        ({"care": {"value": "bad", "reason": "r"}}, {1, 2}, {1, 2}, "value 'bad'"),
        ({"experiment": {"value": "negative", "reason": "r"}}, {1, 2}, {1, 2}, "judged with no act"),
        ({}, {1}, {1, 2}, "not named in doubts"),
    ],
    ids=["missing act", "unknown act", "acts but not shown", "unknown value", "judged without acts", "added act not in doubts"],
)
def test_a_wrong_answer_is_reported(changes, expected, known, message):
    assert any(message in p for p in find_problems(make_answer(**changes), "tt1", expected, known))


@pytest.mark.parametrize(
    ("care", "imposed", "worse", "better"),
    [
        ("positive", "negative", "negative", "positive"),
        ("mixed", "negative", "negative", "mixed"),
        ("mixed", "neutral", "mixed", "mixed"),
        ("not_shown", "mixed", "mixed", "mixed"),
        ("cannot_tell", "negative", "negative", "negative"),
        ("cannot_tell", "not_shown", "cannot_tell", "cannot_tell"),
        ("not_shown", "not_shown", "not_shown", "not_shown"),
    ],
)
def test_joined_care_takes_the_worse_or_the_better_of_the_kinds_shown(care, imposed, worse, better):
    row = make_values(care=care, imposed_care=imposed)
    assert (join_care(row, min), join_care(row, max)) == (worse, better)


def test_field_rows_count_each_group_and_leave_out_what_has_no_value():
    data = {
        "a": make_values(care="positive", imposed_care="negative") | {"whole": "mixed"},
        "b": make_values(imposed_care="mixed") | {"whole": "not_judged"},
        "c": make_values(other_ends="negative") | {"whole": "negative"},
    }
    rows = {r[1]: r[2:7] for r in make_field_rows("x", data)}  # works, negative, mixed, neutral, positive
    assert rows == {
        "as a whole, settled before": (2, 1, 1, 0, 0),
        "care": (1, 0, 0, 0, 1),
        "imposed_care": (2, 1, 1, 0, 0),
        "experiment": (0, 0, 0, 0, 0),
        "other_ends": (1, 1, 0, 0, 0),
        "care of either kind, the worse value": (2, 1, 1, 0, 0),
        "care of either kind, the better value": (2, 0, 1, 0, 1),
        "care of either kind, works with only one of them": (1, 0, 1, 0, 0),
    }
