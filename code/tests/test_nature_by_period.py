"""Tests of nature or not by period (code/analysis/nature_by_period.py)."""

from pathlib import Path

import pandas as pd
import pytest

import nature_by_period as N

WORKS_HEADER = "imdb_id,year,track,overall_portrayal,what_makes_us"
UNITS_HEADER = "imdb_id,unit,kind,overall_portrayal,what_makes_us"
YEARS_HEADER = "imdb_id,unit,year,source"
NA = "not_applicable"


def _write(folder: Path, name: str, lines: list[str]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")


def _codings(folder: Path, works: list[str], units: list[str], years: list[str] | None = None) -> Path:
    _write(folder, "works.csv", [WORKS_HEADER, *works])
    _write(folder, "units.csv", [UNITS_HEADER, *units])
    _write(folder, "storyline_years.csv", [YEARS_HEADER, *(years or [])])
    return folder


def test_storylines_take_their_answer_and_the_period_of_their_earliest_episode(tmp_path: Path) -> None:
    codings = _codings(
        tmp_path,
        [
            "tt1,1985,full,negative,nature",
            "tt2,2008,full,mixed,flagged",  # a series in units: its units' answers and years
            "tt3,1999,full,negative,none",  # does not deal with the question
            "tt4,1950,tags_only,not_rated,nature",  # nature-nurture work, not rated: counts (curator, 2026-12-22)
            "tt5,1970,tags_only,not_rated,not_coded",  # never coded: left out, counted
        ],
        ["tt2,Arc A,arc,negative,will", "tt2,Ep,episode,mixed,open"],
        ["tt2,Arc A,2011,episodes", "tt2,Ep,2008,series_start"],
    )
    storylines = N.make_storylines(codings)
    assert list(storylines.itertuples(index=False, name=None)) == [
        ("tt1", NA, "nature", "before 1990"),
        ("tt2", "Arc A", "will", "2010 on"),  # the series started in 2008; this storyline in 2011
        ("tt2", "Ep", "open", "1990-2009"),
        ("tt3", NA, "none", "1990-2009"),
        ("tt4", NA, "nature", "before 1990"),
        ("tt5", NA, "not_coded", "before 1990"),
    ]
    assert N.count_left_out(storylines) == {"none": 1, "not_coded": 1}


@pytest.mark.parametrize(
    ("year", "period"),
    [
        (1912, "before 1990"),
        (1989, "before 1990"),
        (1990, "1990-2009"),
        (2009, "1990-2009"),
        (2010, "2010 on"),
    ],
)
def test_periods(year: int, period: str) -> None:
    assert N.get_period(year) == period


def test_counts_are_of_the_storylines_that_deal_with_the_question() -> None:
    storylines = pd.DataFrame(
        [
            ("a", NA, "nature", "before 1990"),
            ("b", NA, "will", "before 1990"),
            ("c", NA, "none", "before 1990"),  # left out of the bars, counted apart
            ("e", NA, "not_coded", "before 1990"),  # left out of the bars, counted apart
            ("d", NA, "not_nature", "2010 on"),
        ],
        columns=["imdb_id", "unit", "answer", "period"],
    )
    table = N.count_answers(storylines).set_index(["period", "answer"])
    assert list(table.loc[("before 1990", "nature"), ["n_storylines", "n_staged", "share"]]) == [
        1,
        2,
        "0.500",
    ]
    assert table.loc[("before 1990", "will"), "share"] == "0.500"
    assert list(table.loc[("1990-2009", "nature"), ["n_staged", "share"]]) == [0, NA]
    assert table.loc[("2010 on", "not_nature"), "share"] == "1.000"
    assert list(table.index.get_level_values("answer")[:7]) == [answer.key for answer in N.ANSWERS]


def test_the_stack_puts_nature_at_the_bottom_and_heredity_defeated_on_top() -> None:
    assert [answer.key for answer in N.ANSWERS] == [
        "nature",
        "together",
        "open",
        "not_nature",
        "nurture",
        "luck",
        "will",
    ]
    assert {a.key for a in N.ANSWERS if a.family == N.Family.DEFEATED} == {
        "not_nature",
        "nurture",
        "luck",
        "will",
    }


@pytest.mark.parametrize(
    ("works", "units", "years", "message"),
    [
        (["tt1,1985,full,negative,destiny"], [], [], "works.csv: tt1: what_makes_us 'destiny'"),
        (["tt1,1985,full,negative,flagged"], [], [], "tt1: a storyline with what_makes_us 'flagged'"),
        (["tt1,19x5,full,negative,nature"], [], [], r"works\.csv: tt1: year '19x5'"),
        (
            ["tt1,1985,full,negative,flagged"],
            ["tt1,A,arc,negative,fate"],
            ["tt1,A,1985,episodes"],
            "units.csv: tt1, A: what_makes_us 'fate'",
        ),
        (
            ["tt1,1985,full,negative,nature"],
            ["tt1,A,arc,negative,will"],
            ["tt1,A,1985,episodes"],
            "tt1: has units but what_makes_us 'nature'",
        ),
        (["tt1,1985,full,negative,flagged"], ["tt1,A,arc,negative,will"], [], "no year for tt1, A"),
        (["tt1,1985,full,negative,nature", "tt1,1985,full,negative,nature"], [], [], "listed twice"),
    ],
    ids=[
        "unknown answer",
        "flagged without units",
        "bad year",
        "bad unit answer",
        "units but not flagged",
        "unit without a year",
        "work twice",
    ],
)
def test_bad_tables_raise(
    tmp_path: Path, works: list[str], units: list[str], years: list[str], message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        N.make_storylines(_codings(tmp_path, works, units, years))


def test_a_missing_column_raises_naming_the_file(tmp_path: Path) -> None:
    _write(
        tmp_path, "works.csv", ["imdb_id,track,overall_portrayal,what_makes_us", "tt1,full,negative,nature"]
    )
    _write(tmp_path, "units.csv", [UNITS_HEADER])
    _write(tmp_path, "storyline_years.csv", [YEARS_HEADER])
    with pytest.raises(ValueError, match=r"works\.csv: missing columns \['year'\]"):
        N.make_storylines(tmp_path)


def test_run_writes_the_bars_the_table_and_the_readme(tmp_path: Path) -> None:
    codings = _codings(
        tmp_path / "codings",
        [
            "tt1,1985,full,negative,nature",
            "tt2,1986,full,negative,will",
            "tt3,2015,full,negative,none",
            "tt4,1990,tags_only,not_rated,not_coded",
        ],
        [],
    )
    out = tmp_path / "out"
    N.run(codings=codings, out=out)
    svg = (out / "nature_by_period.svg").read_text(encoding="utf-8")
    # before 1990: nature 1 of 2 at the bottom, will 1 of 2 on top; the plot runs from y 110 to 470 (360 high)
    assert (
        "<title>before 1990: Nature, 1 of 2 storylines (50%)</title><rect x='80.0' y='291.0' width='120' height='178.0'"
        in svg
    )
    assert (
        "<title>before 1990: Heredity defeated by will, 1 of 2 storylines (50%)</title><rect x='80.0' y='111.0'"
        in svg
    )
    assert svg.index(">Heredity defeated by will<") < svg.index(">Nature<")  # the legend reads top to bottom
    assert "2 of 4 storylines" in svg
    assert (out / "answers_by_period.csv").read_text(encoding="utf-8").splitlines()[
        1
    ] == "before 1990,nature,1,2,0.500"
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "2 of 4 storylines deal with the question" in readme
    assert "1 does not, 1 was never coded" in readme
    assert "between 0 and 2 storylines per period" in readme
    assert "../README.md" in readme
    assert "re-evaluated" in readme


def test_a_segment_too_low_for_its_number_has_none() -> None:
    storylines = pd.DataFrame(
        [(f"w{k}", NA, "nature", "before 1990") for k in range(22)] + [("x", NA, "will", "before 1990")],
        columns=["imdb_id", "unit", "answer", "period"],
    )
    svg = N.format_chart_svg(N.count_answers(storylines), n_staged=23, n_storylines=23)
    assert ">22 (96%)<" in svg
    assert ">1 (4%)<" not in svg  # 1 of 23 is 15.7 pixels, under the 16 a number needs


def test_nothing_dealing_with_the_question_is_an_error(tmp_path: Path) -> None:
    codings = _codings(tmp_path, ["tt1,1985,full,negative,none"], [])
    with pytest.raises(ValueError, match="no storyline deals with the question"):
        N.run(codings=codings, out=tmp_path / "out")
