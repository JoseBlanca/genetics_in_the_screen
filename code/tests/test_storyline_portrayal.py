"""Tests of the portrayal by storyline (code/analysis/storyline_portrayal.py)."""

from pathlib import Path

import pandas as pd
import pytest

import storyline_portrayal as S

WORKS_HEADER = "imdb_id,title,track,overall_portrayal"
UNITS_HEADER = "imdb_id,unit,kind,overall_portrayal"


def _write(tmp_path: Path, name: str, lines: list[str]) -> Path:
    path = tmp_path / name
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _read(tmp_path: Path, works: list[str], units: list[str]) -> tuple[pd.DataFrame, pd.DataFrame]:
    return (
        S.read_works(_write(tmp_path, "works.csv", [WORKS_HEADER, *works])),
        S.read_units(_write(tmp_path, "units.csv", [UNITS_HEADER, *units])),
    )


def test_a_series_in_units_gives_one_storyline_per_unit_and_a_film_one(tmp_path: Path) -> None:
    works, units = _read(
        tmp_path,
        ["tt2,Series,full,mixed", "tt1,Film,full,negative", "tt3,Tags,tags_only,not_rated"],
        ["tt2,Arc B,arc,negative", "tt2,Arc A,arc,positive", "tt2,Ep,episode,negative"],
    )
    storylines = S.make_storylines(works, units)
    assert list(storylines.itertuples(index=False, name=None)) == [
        ("tt1", "not_applicable", "negative"),
        ("tt2", "Arc A", "positive"),
        ("tt2", "Arc B", "negative"),
        ("tt2", "Ep", "negative"),
        ("tt3", "not_applicable", "not_rated"),
    ]


def test_the_series_whole_value_is_not_counted_beside_its_units(tmp_path: Path) -> None:
    # The series is mixed as a whole; its two units are negative: two negative storylines, no mixed.
    works, units = _read(tmp_path, ["tt2,Series,full,mixed"], ["tt2,A,arc,negative", "tt2,B,arc,negative"])
    counted, left_out = S.count_storylines(S.make_storylines(works, units))
    assert counted == (("positive", 0), ("neutral", 0), ("mixed", 0), ("negative", 2))
    assert left_out == ()


def test_counts_and_the_ring(tmp_path: Path) -> None:
    works, units = _read(
        tmp_path,
        [
            "tt1,A,full,positive",
            "tt2,B,full,mixed",
            "tt3,C,full,negative",
            "tt4,D,full,negative",
            "tt5,E,full,neutral",
            "tt6,F,tags_only,not_rated",
        ],
        [],
    )
    counted, left_out = S.count_storylines(S.make_storylines(works, units))
    assert counted == (("positive", 1), ("neutral", 1), ("mixed", 1), ("negative", 2))
    assert left_out == (("not_rated", 1),)
    assert S.count_ring(counted) == (("positive", 1), ("neutral", 1), ("some_negative", 3))


def test_counts_file_has_storylines_and_shares(tmp_path: Path) -> None:
    path = tmp_path / "counts.csv"
    S.write_counts(path, (("positive", 1), ("negative", 3)), (("not_rated", 2),))
    assert path.read_text(encoding="utf-8") == (
        "value,n_storylines,share,in_chart\n"
        "positive,1,0.250,yes\n"
        "negative,3,0.750,yes\n"
        "not_rated,2,not_applicable,no\n"
    )


@pytest.mark.parametrize(
    ("works", "units", "message"),
    [
        (["tt1,A,full,good"], [], "overall_portrayal 'good'"),
        (["tt1,A,full,negative", "tt1,A,full,negative"], [], "listed twice"),
        (["tt1,A,full,negative"], ["tt9,X,arc,negative"], "not in works.csv"),
        (["tt1,A,tags_only,not_rated"], ["tt1,X,arc,negative"], "not rated"),
        (["tt1,A,full,negative"], ["tt1,X,arc,negative", "tt1,X,arc,mixed"], "listed twice"),
        (["tt1,A,full,negative"], ["tt1,X,arc,not_rated"], "overall_portrayal 'not_rated'"),
        (["tt1,A,full,negative"], ["tt1,Arc X,arc,Negative"], "unit Arc X"),
        (["tt1,A,full,not_rated"], [], "track full but not rated"),
        (["tt1,A,tags_only,negative"], [], "track tags_only but rated"),
    ],
    ids=[
        "unknown value",
        "work twice",
        "unit of a work not listed",
        "unit of a work not rated",
        "unit twice",
        "unit not rated",
        "bad unit named",
        "full work not rated",
        "tags-only work rated",
    ],
)
def test_bad_tables_raise(tmp_path: Path, works: list[str], units: list[str], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        S.make_storylines(*_read(tmp_path, works, units))


def test_missing_column_raises(tmp_path: Path) -> None:
    path = _write(tmp_path, "works.csv", ["imdb_id,title,track", "tt1,A,full"])
    with pytest.raises(ValueError, match="missing columns"):
        S.read_works(path)


def test_nothing_rated_is_an_error(tmp_path: Path) -> None:
    works, units = _read(tmp_path, ["tt1,A,tags_only,not_rated"], [])
    with pytest.raises(ValueError, match="no storyline is rated"):
        S.count_storylines(S.make_storylines(works, units))


def test_run_writes_the_pie_the_counts_the_storylines_and_the_readme(tmp_path: Path) -> None:
    codings = tmp_path / "codings"
    codings.mkdir()
    _write(
        codings,
        "works.csv",
        [WORKS_HEADER, "tt1,Film,full,negative", "tt2,Series,full,mixed", "tt3,T,tags_only,not_rated"],
    )
    _write(codings, "units.csv", [UNITS_HEADER, "tt2,A,arc,positive", "tt2,B,episode,mixed"])
    out = tmp_path / "out"
    S.run(codings, out)
    assert (out / "portrayal_ring_counts.csv").read_text(encoding="utf-8") == (
        "value,n_storylines,share,in_chart\n"
        "positive,1,0.333,yes\n"
        "neutral,0,0.000,yes\n"
        "some_negative,2,0.667,yes\n"
        "not_rated,1,not_applicable,no\n"
    )
    assert (out / "portrayal_counts.csv").read_text(encoding="utf-8").splitlines()[1:5] == [
        "positive,1,0.333,yes",
        "neutral,0,0.000,yes",
        "mixed,1,0.333,yes",
        "negative,1,0.333,yes",
    ]
    assert (out / "storylines.csv").read_text(encoding="utf-8") == (
        "imdb_id,unit,portrayal\ntt1,not_applicable,negative\ntt2,A,positive\ntt2,B,mixed\ntt3,not_applicable,not_rated\n"
    )
    svg = (out / "portrayal.svg").read_text(encoding="utf-8")
    assert "3 storylines in 2 works; left out: 1 work not rated (tags only)" in svg
    assert "Some negative" in svg
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "1 series coded in units counted by their 2 units" in readme
    assert "3 storylines in 2 works" in readme
