"""Tests of the goods the stories show violated (code/analysis/violation_pie.py)."""

from pathlib import Path

import pandas as pd
import pytest

import tension_sides
import violation_pie as V

WORKS_HEADER = "imdb_id,track,overall_portrayal,what_makes_us"
UNITS_HEADER = "imdb_id,unit,overall_portrayal"
CONFLICTS_HEADER = "imdb_id,unit,code,conflict,centrality,violator"
NA = "not_applicable"


def _write(folder: Path, name: str, lines: list[str]) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")


def _codings(folder: Path, works: list[str], units: list[str], conflicts: list[str]) -> Path:
    _write(folder, "works.csv", [WORKS_HEADER, *works])
    _write(folder, "units.csv", [UNITS_HEADER, *units])
    _write(folder, "conflicts.csv", [CONFLICTS_HEADER, *conflicts])
    return folder


def _tiny(folder: Path) -> Path:
    return _codings(
        folder,
        [
            "tt1,full,negative,nature",
            "tt2,full,mixed,flagged",  # a series in units: its violations are its units'
            "tt3,tags_only,not_rated,nurture",  # not rated, conflicts coded: counts (the curator, 2026-12-22)
            "tt4,full,positive,none",  # no violation
            "tt5,tags_only,not_rated,not_coded",  # conflicts never coded: left out, counted
            "tt6,full,negative,nature",  # its only harm is by no one: out of the pie, counted
            "tt7,full,mixed,nature",  # likewise
        ],
        ["tt2,Arc A,negative", "tt2,Arc B,mixed"],
        [
            f"tt1,{NA},MV-welfare,x,central,A",
            f"tt1,{NA},MV-welfare,y,secondary,B",  # same storyline, same good: once
            f"tt1,{NA},MV-dignity,x,central,A",
            f"tt1,{NA},MV-esteem,x,secondary,A",
            f"tt1,{NA},MV-security,x,secondary,A",  # esteem and security: one slice, the storyline once
            f"tt1,{NA},NV,x,central,",  # harm by no one: left out (the curator, 2026-12-22)
            f"tt1,{NA},MT-A1,x,central,",  # a tension, not a violation
            "tt2,Arc A,MV-welfare,x,central,A",
            "tt2,Arc B,MV-freedom,x,central,A",
            f"tt3,{NA},MV-welfare,x,central,A",
            f"tt6,{NA},NV,x,central,",
            f"tt7,{NA},NV,x,central,",
        ],
    )


def _goods(codings: Path) -> pd.DataFrame:
    storylines, _ = tension_sides.make_storylines(codings)
    return V.make_pairs(V.read_violations(codings / "conflicts.csv"), storylines)


def test_each_storyline_counts_once_per_good_harmed(tmp_path: Path) -> None:
    assert list(_goods(_tiny(tmp_path)).itertuples(index=False, name=None)) == [
        ("tt1", NA, "dignity"),
        ("tt1", NA, "esteem"),
        ("tt1", NA, "security"),
        ("tt1", NA, "welfare"),
        ("tt2", "Arc A", "welfare"),
        ("tt2", "Arc B", "freedom"),
        ("tt3", NA, "welfare"),  # not rated, counted
    ]


def test_slices_count_each_storyline_once_and_every_slice_is_listed(tmp_path: Path) -> None:
    table = V.count_slices(_goods(_tiny(tmp_path)))
    assert list(table.columns) == ["slice", "n_storylines", "share"]
    # 4 storylines with a violation: tt1, Arc A, Arc B, tt3
    assert list(table.itertuples(index=False, name=None)) == [
        ("welfare", 3, "0.750"),
        ("dignity", 1, "0.250"),
        ("freedom", 1, "0.250"),
        ("knowledge", 0, "0.000"),
        ("belonging", 0, "0.000"),
        ("received_order", 0, "0.000"),
        ("other_goods", 1, "0.250"),  # tt1 harms esteem and security: once
    ]


def test_goods_are_counted_each_with_its_slice(tmp_path: Path) -> None:
    table = V.count_goods(_goods(_tiny(tmp_path)))
    assert list(table.itertuples(index=False, name=None))[:4] == [
        ("welfare", "welfare", 3),
        ("dignity", "dignity", 1),
        ("freedom", "freedom", 1),
        ("knowledge", "knowledge", 0),
    ]
    other = table[table["slice"] == "other_goods"]
    assert dict(zip(other["good"], other["n_storylines"], strict=True)) == {
        "cleanliness": 0,
        "esteem": 1,
        "integrity": 0,
        "possession": 0,
        "security": 1,
    }


@pytest.mark.parametrize(
    ("conflict", "message"),
    [
        (f"tt1,{NA},MV-honesty,x,central,A", "code 'MV-honesty'"),
        ("tt1,Arc Z,MV-welfare,x,central,A", "not a storyline"),
        ("tt1,Arc Z,NV,x,central,", "not a storyline"),
    ],
    ids=["unknown_good", "unknown_storyline", "harm_by_no_one_of_unknown_storyline"],
)
def test_bad_entries_are_errors(tmp_path: Path, conflict: str, message: str) -> None:
    codings = _codings(tmp_path, ["tt1,full,negative,nature"], [], [conflict])
    with pytest.raises(ValueError, match=message):
        _goods(codings)


def test_a_violation_of_a_work_never_coded_is_an_error(tmp_path: Path) -> None:
    codings = _codings(
        tmp_path, ["tt5,tags_only,not_rated,not_coded"], [], [f"tt5,{NA},MV-welfare,x,central,A"]
    )
    with pytest.raises(ValueError, match="not a storyline"):
        _goods(codings)


def test_missing_column_is_an_error(tmp_path: Path) -> None:
    codings = _codings(tmp_path, ["tt1,full,negative,nature"], [], [])
    (codings / "conflicts.csv").write_text("imdb_id,code\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing columns"):
        V.read_violations(codings / "conflicts.csv")


def test_no_violation_is_an_error(tmp_path: Path) -> None:
    codings = _codings(tmp_path, ["tt1,full,negative,nature"], [], [f"tt1,{NA},NV,x,central,"])
    with pytest.raises(ValueError, match="no storyline shows a violation"):
        V.run(codings=codings, out=tmp_path / "out")


def test_run_writes_the_counts_of_the_readme_and_the_tables(tmp_path: Path) -> None:
    out = tmp_path / "out"
    V.run(codings=_tiny(tmp_path / "codings"), out=out)
    readme = (out / "README.md").read_text(encoding="utf-8")
    # storylines coded: tt1, Arc A, Arc B, tt3, tt4, tt6, tt7 (tt5 never); with a violation by someone: tt1, Arc A,
    # Arc B, tt3; out of the pie: tt6, tt7 (only NV), tt4 (no violation); NV in tt1, tt6, tt7
    assert "- 4 of 7 storylines show a good harmed by someone" in readme
    assert "1 of them not rated for portrayal" in readme
    assert "The other 3: 2 whose only harm is by no one (NV, left out" in readme
    assert "1 with no violation" in readme
    assert "3 storylines show a harm by no one (NV)" in readme
    assert "1 storyline of works whose conflicts were never coded left out" in readme
    assert "6 storyline-slice pairs" in readme
    assert "7 storyline-good pairs" in readme
    assert "esteem, possession, security, integrity, cleanliness" in readme
    lines = (out / "violation_storylines.csv").read_text(encoding="utf-8").splitlines()
    assert lines[0] == "imdb_id,unit,good"
    assert len(lines) == 8
    assert (out / "slice_counts.csv").read_text(encoding="utf-8").splitlines()[1] == "welfare,3,0.750"
    svg = (out / "violation_pie.svg").read_text(encoding="utf-8")
    assert "4 of 7 storylines show a good harmed by someone" in svg
    # the legend's shares are over the 4 storylines with a violation, not the 6 storyline-slice pairs
    assert ">% of 4</text>" in svg
    assert "text-anchor='end' fill='#5c5c5c'>75%</text>" in svg  # welfare: 3 of 4 (3 of 6 would be 50%)
    assert "welfare" not in svg  # keys never reach the reader
    assert "fill='#ffffff'>3</text>" in svg  # the number inside the welfare slice
    assert "esteem, possession, security, integrity, cleanliness" in svg


def test_slices_take_their_angle_from_the_pairs(tmp_path: Path) -> None:
    table = V.count_slices(_goods(_tiny(tmp_path)))
    # 6 pairs: welfare 3 (half the circle), dignity, freedom, other goods 1 each; empty slices drawn not at all
    assert V.calc_angles(table) == (
        ("welfare", 0.0, 180.0),
        ("dignity", 180.0, 240.0),
        ("freedom", 240.0, 300.0),
        ("other_goods", 300.0, 360.0),
    )


def test_a_slice_wider_than_half_the_pie_takes_the_large_arc() -> None:
    table = pd.DataFrame(
        [("welfare", 3, "0.750"), ("dignity", 1, "0.250")], columns=["slice", "n_storylines", "share"]
    )
    svg = V.format_chart_svg(table, n_with_violation=4, n_storylines=4)
    paths = [line for line in svg.splitlines() if "<path" in line]
    assert " 0 1 1 " in paths[0]  # welfare: 270 degrees
    assert " 0 0 1 " in paths[1]  # dignity: 90 degrees


def test_a_slice_that_is_the_whole_pie_is_a_circle() -> None:
    table = pd.DataFrame([("welfare", 2, "1.000")], columns=["slice", "n_storylines", "share"])
    svg = V.format_chart_svg(table, n_with_violation=2, n_storylines=2)
    assert "<circle" in svg
    assert "<path" not in svg
