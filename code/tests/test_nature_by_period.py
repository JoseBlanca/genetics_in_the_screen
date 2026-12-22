"""Tests of nature or not by period (code/analysis/nature_by_period.py)."""

from pathlib import Path

import pandas as pd
import pytest

import nature_by_period as N

WORKS_HEADER = "imdb_id,year,track,overall_portrayal,what_makes_us"
UNITS_HEADER = "imdb_id,unit,kind,overall_portrayal,what_makes_us"
NA = "not_applicable"


def _write(folder: Path, name: str, lines: list[str]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")


def _codings(folder: Path, works: list[str], units: list[str]) -> Path:
    _write(folder, "works.csv", [WORKS_HEADER, *works])
    _write(folder, "units.csv", [UNITS_HEADER, *units])
    return folder


def test_each_rated_storyline_takes_its_answer_and_its_works_period(tmp_path: Path) -> None:
    codings = _codings(
        tmp_path,
        [
            "tt1,1985,full,negative,nature",
            "tt2,2012,full,mixed,flagged",  # a series in units: its units' answers
            "tt3,1999,full,negative,none",  # does not stage the question
            "tt4,1950,tags_only,not_rated,not_applicable",  # not rated
        ],
        ["tt2,Arc A,arc,negative,will", "tt2,Ep,episode,mixed,open"],
    )
    storylines = N.read_storylines(codings)
    assert list(storylines.itertuples(index=False, name=None)) == [
        ("tt1", NA, "nature", "before 1990"),
        ("tt2", "Arc A", "will", "2010 on"),
        ("tt2", "Ep", "open", "2010 on"),
        ("tt3", NA, "none", "1990-2009"),
    ]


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


def test_counts_are_of_the_storylines_that_stage_the_question() -> None:
    storylines = pd.DataFrame(
        [
            ("a", NA, "nature", "before 1990"),
            ("b", NA, "will", "before 1990"),
            ("c", NA, "none", "before 1990"),  # left out of the bars, counted apart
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
    assert list(table.index.get_level_values("answer")[:7]) == [a.key for a in N.ANSWERS]


def test_the_stack_puts_nature_at_the_bottom_and_heredity_defeated_on_top() -> None:
    assert [a.key for a in N.ANSWERS] == [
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
    ("works", "units", "message"),
    [
        (["tt1,1985,full,negative,destiny"], [], "destiny"),
        (["tt1,1985,full,negative,flagged"], [], "flagged"),  # a whole storyline with no answer of its own
        (["tt1,19x5,full,negative,nature"], [], "19x5"),
    ],
    ids=["unknown answer", "flagged without units", "bad year"],
)
def test_bad_tables_raise(tmp_path: Path, works: list[str], units: list[str], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        N.read_storylines(_codings(tmp_path, works, units))


def test_run_writes_the_bars_the_table_and_the_readme(tmp_path: Path) -> None:
    codings = _codings(
        tmp_path / "codings",
        ["tt1,1985,full,negative,nature", "tt2,1986,full,negative,will", "tt3,2015,full,negative,none"],
        [],
    )
    out = tmp_path / "out"
    N.run(codings=codings, out=out)
    svg = (out / "nature_by_period.svg").read_text(encoding="utf-8")
    assert "<title>before 1990: Nature, 1 of 2 storylines (50%)</title>" in svg
    assert "2 of 3 rated" in svg
    assert (out / "answers_by_period.csv").read_text(encoding="utf-8").splitlines()[1] == (
        "before 1990,nature,1,2,0.500"
    )
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "2 of 3 rated storylines" in readme
    assert "re-evaluated" in readme
