"""Tests of the pilot's descriptive pies (code/analysis/pilot_pies.py)."""

from pathlib import Path

import pandas as pd
import pytest

import pilot_pies as P

WORKS_HEADER = "imdb_id,title,track,overall_portrayal,intervention_outcome,what_makes_us"
UNITS_HEADER = "imdb_id,unit,kind,what_makes_us"


def _write(tmp_path: Path, name: str, lines: list[str]) -> Path:
    path = tmp_path / name
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


W = P.WhatMakesUs
A, E = P.UnitKind.ARC, P.UnitKind.EPISODE


@pytest.mark.parametrize(
    ("votes", "expected"),
    [
        ((W.NATURE, W.NATURE), W.NATURE),
        ((W.NATURE, W.NATURE, W.NATURE, W.TOGETHER), W.NATURE),
        ((W.NATURE, W.NATURE, W.TOGETHER), W.OPEN),
        ((W.NATURE, W.NURTURE), W.OPEN),
        ((W.NATURE, W.NATURE, W.NOT_NATURE, W.NURTURE), W.OPEN),
        ((W.NONE, W.NURTURE, W.NONE), W.NURTURE),
        ((W.OPEN, W.NATURE, W.NATURE), W.NATURE),
        ((W.OPEN, W.NONE), W.OPEN),
        ((W.NONE, W.NONE), W.NONE),
    ],
    ids=[
        "agree",
        "other below a third",
        "other at a third",
        "tie",
        "two others",
        "none set aside",
        "open set aside",
        "only open",
        "only none",
    ],
)
def test_votes_pool_like_the_portrayal(votes: tuple[P.WhatMakesUs, ...], expected: P.WhatMakesUs) -> None:
    assert P.pool_votes(votes) is expected


def test_stand_alone_episodes_together_are_one_vote() -> None:
    # Two arcs of nature against three episodes of nurture: the episodes are one vote, and one
    # vote in three is a third, so open; counted as five votes, nature would lose.
    units = ((A, W.NATURE), (A, W.NATURE), (E, W.NURTURE), (E, W.NURTURE), (E, W.NURTURE))
    assert P.pool_series(units) is W.OPEN
    units = ((A, W.NATURE), (A, W.NATURE), (A, W.NATURE), (E, W.NURTURE), (E, W.NURTURE))
    assert P.pool_series(units) is W.NATURE


def test_flagged_series_are_pooled_and_others_keep_their_value(tmp_path: Path) -> None:
    works = P.read_works(
        _write(
            tmp_path,
            "works.csv",
            [
                WORKS_HEADER,
                "tt1,Film,full,negative,negative,nature",
                "tt2,Series,full,mixed,mixed,flagged",
                "tt3,Tags,tags_only,not_rated,not_rated,not_applicable",
            ],
        )
    )
    units = P.read_units(
        _write(
            tmp_path,
            "units.csv",
            [UNITS_HEADER, "tt2,Arc one,arc,together", "tt2,Arc two,arc,none", "tt2,Ep,episode,none"],
        )
    )
    tension = P.make_tension_table(works, units)
    assert tension["what_makes_us"].tolist() == ["nature", "together", "not_applicable"]
    assert tension["source"].tolist() == [P.SOURCE_TABLE, P.SOURCE_POOLED, P.SOURCE_TABLE]


def test_flagged_work_without_units_is_an_error(tmp_path: Path) -> None:
    works = P.read_works(_write(tmp_path, "works.csv", [WORKS_HEADER, "tt2,Series,full,mixed,mixed,flagged"]))
    units = P.read_units(_write(tmp_path, "units.csv", [UNITS_HEADER]))
    with pytest.raises(ValueError, match="tt2"):
        P.make_tension_table(works, units)


def test_unknown_unit_kind_is_an_error(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="'season'"):
        P.read_units(_write(tmp_path, "units.csv", [UNITS_HEADER, "tt2,S1,season,nature"]))


def test_counts_keep_order_and_report_what_is_left_out() -> None:
    values = pd.Series(["negative", "mixed", "negative", "not_rated", "positive"])
    counted, left_out = P.count_values(values, P.PORTRAYAL_SLICES, P.PORTRAYAL_LEFT_OUT)
    assert counted == (("positive", 1), ("neutral", 0), ("mixed", 1), ("negative", 2))
    assert left_out == (("not_rated", 1),)


def test_a_value_with_no_place_in_the_chart_is_an_error() -> None:
    with pytest.raises(ValueError, match="'bad'"):
        P.count_values(pd.Series(["negative", "bad"]), P.PORTRAYAL_SLICES, P.PORTRAYAL_LEFT_OUT)


def test_unknown_portrayal_in_the_table_is_an_error(tmp_path: Path) -> None:
    path = _write(tmp_path, "works.csv", [WORKS_HEADER, "tt1,Film,full,awful,negative,nature"])
    with pytest.raises(ValueError, match=r"works\.csv.*tt1.*'awful'"):
        P.read_works(path)


def test_duplicate_work_is_an_error(tmp_path: Path) -> None:
    path = _write(
        tmp_path,
        "works.csv",
        [WORKS_HEADER, "tt1,Film,full,negative,negative,nature", "tt1,Film,full,mixed,negative,nature"],
    )
    with pytest.raises(ValueError, match="tt1"):
        P.read_works(path)


def test_missing_column_is_an_error(tmp_path: Path) -> None:
    path = _write(tmp_path, "works.csv", ["imdb_id,title", "tt1,Film"])
    with pytest.raises(ValueError, match="overall_portrayal"):
        P.read_works(path)


def test_na_in_the_table_stays_a_string(tmp_path: Path) -> None:
    path = _write(tmp_path, "units.csv", [UNITS_HEADER, "tt1,NA,arc,nature"])
    assert P.read_units(path)["unit"].tolist() == ["NA"]


def test_groups_add_their_slices_in_order() -> None:
    counted = (("nature", 13), ("together", 6), ("nurture", 3), ("not_nature", 5), ("will", 5), ("luck", 0))
    groups = (("n", ("nature",)), ("t", ("together",)), ("x", ("nurture", "not_nature", "will", "luck")))
    assert P.count_groups(counted, groups) == (("n", 13), ("t", 6), ("x", 13))


def test_a_slice_in_no_group_is_an_error() -> None:
    with pytest.raises(ValueError, match="'open'"):
        P.count_groups((("nature", 1), ("open", 2)), (("n", ("nature",)),))


def test_groups_out_of_slice_order_are_an_error() -> None:
    with pytest.raises(ValueError, match="order"):
        P.count_groups((("nature", 1), ("open", 2)), (("o", ("open",)), ("n", ("nature",))))


def test_two_ring_chart_draws_slices_and_rings_and_lists_both() -> None:
    svg = P.format_two_ring_svg(
        title="T",
        subtitle="S",
        counted=(("nature", 1), ("together", 0), ("nurture", 1), ("will", 2)),
        groups=(("nature", ("nature",)), ("together", ("together",)), ("rest", ("nurture", "will"))),
        labels={"nature": "Nature", "together": "Together", "nurture": "Nurture", "will": "Will"},
        colours={"nature": "#000001", "together": "#000002", "nurture": "#000003", "will": "#000004"},
        group_labels={"nature": "Nature", "together": "Together", "rest": "Not nature"},
        group_colours={"nature": "#000001", "together": "#000002", "rest": "#000005"},
    )
    assert svg.count("<path") == 3 + 2
    assert "Not nature" in svg
    assert "3 (75%)" in svg
    assert "2 (50%)" in svg
    assert "Together" not in svg


def test_pie_has_one_slice_per_counted_value_and_shows_the_counts() -> None:
    svg = P.format_pie_svg(
        title="T",
        subtitle="S",
        counted=(("positive", 1), ("neutral", 0), ("negative", 3)),
        labels=P.PORTRAYAL_LABELS,
        colours=P.PORTRAYAL_COLOURS,
    )
    assert svg.count("<path") == 2
    assert "Negative" in svg
    assert "3 (75%)" in svg
    assert "Neutral" not in svg


def test_unknown_intervention_outcome_in_the_table_is_an_error(tmp_path: Path) -> None:
    path = _write(tmp_path, "works.csv", [WORKS_HEADER, "tt1,Film,full,negative,awful,nature"])
    with pytest.raises(ValueError, match=r"works\.csv.*tt1.*'awful'"):
        P.read_works(path)


def test_outcome_counts_leave_out_works_without_intervention_and_not_rated() -> None:
    values = pd.Series(
        ["negative", "not_applicable", "mixed", "negative", "not_rated", "positive", "not_rated"]
    )
    counted, left_out = P.count_values(values, P.OUTCOME_SLICES, P.OUTCOME_LEFT_OUT)
    assert counted == (("positive", 1), ("neutral", 0), ("mixed", 1), ("negative", 2))
    assert left_out == (("not_applicable", 1), ("not_rated", 2))


def test_outcome_groups_put_mixed_and_negative_together() -> None:
    counted = (("positive", 1), ("neutral", 5), ("mixed", 12), ("negative", 72))
    assert P.count_groups(counted, P.OUTCOME_GROUPS) == (
        ("positive", 1),
        ("neutral", 5),
        ("some_negative", 84),
    )
