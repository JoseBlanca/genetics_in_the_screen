"""Tests of which good the stories side with in each tension (code/analysis/tension_sides.py)."""

import re
from pathlib import Path

import pandas as pd
import pytest

import tension_sides as T

WORKS_HEADER = "imdb_id,track,overall_portrayal,what_makes_us"
UNITS_HEADER = "imdb_id,unit,overall_portrayal"
CONFLICTS_HEADER = "imdb_id,unit,code,conflict,centrality,answer"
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
            "tt2,full,mixed,flagged",  # a series in units: its tensions are its units'
            "tt3,tags_only,not_rated,nurture",  # not rated, conflicts coded: counts (the curator, 2026-12-22)
            "tt4,full,positive,none",  # stages no tension
            "tt5,tags_only,not_rated,not_coded",  # conflicts never coded: left out, counted
        ],
        ["tt2,Arc A,negative", "tt2,Arc B,mixed"],
        [
            f"tt1,{NA},MT-A1,x,central,pole_1",
            f"tt1,{NA},MT-A1,y,secondary,pole_1",  # same storyline, same answer: once, pole_1
            f"tt1,{NA},MT-E3,x,central,pole_2",
            f"tt1,{NA},WK,x,central,pole_2",
            f"tt1,{NA},MV-welfare,x,central,{NA}",  # a violation, not a tension
            "tt2,Arc A,MT-A1,x,central,pole_2",
            "tt2,Arc A,MT-A1,y,central,open",  # answered two ways: once, differs
            "tt2,Arc B,MT-A1,x,secondary,tragic",
            f"tt3,{NA},MT-A1,x,central,pole_1",
        ],
    )


def _pairs(codings: Path) -> pd.DataFrame:
    storylines, _ = T.make_storylines(codings)
    return T.make_pairs(T.read_tensions(codings / "conflicts.csv"), storylines)


def _pairs_table(rows: list[tuple[str, str, str, str]]) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=["imdb_id", "unit", "code", "answer"])


def test_each_storyline_counts_once_per_tension_with_its_answer(tmp_path: Path) -> None:
    pairs = _pairs(_tiny(tmp_path))
    assert list(pairs.itertuples(index=False, name=None)) == [
        ("tt1", NA, "MT-A1", "pole_1"),
        ("tt1", NA, "MT-E3", "pole_2"),
        ("tt1", NA, "WK", "pole_2"),
        ("tt2", "Arc A", "MT-A1", "differs"),
        ("tt2", "Arc B", "MT-A1", "tragic"),
        ("tt3", NA, "MT-A1", "pole_1"),  # not rated, counted
    ]


def test_storylines_of_works_whose_conflicts_were_never_coded_are_left_out_and_counted(
    tmp_path: Path,
) -> None:
    storylines, n_not_coded = T.make_storylines(_tiny(tmp_path))
    assert list(zip(storylines["imdb_id"], storylines["unit"], strict=True)) == [
        ("tt1", NA),
        ("tt2", "Arc A"),
        ("tt2", "Arc B"),
        ("tt3", NA),
        ("tt4", NA),
    ]
    assert n_not_coded == 1


def test_a_tension_of_a_work_never_coded_is_an_error(tmp_path: Path) -> None:
    codings = _codings(
        tmp_path, ["tt5,tags_only,not_rated,not_coded"], [], [f"tt5,{NA},MT-A1,x,central,pole_1"]
    )
    with pytest.raises(ValueError, match="not a storyline"):
        _pairs(codings)


def test_counts_put_the_unranked_answers_outside_the_share() -> None:
    pairs = _pairs_table(
        [
            ("a", NA, "MT-B1", "pole_1"),
            ("b", NA, "MT-B1", "pole_2"),
            ("c", NA, "MT-B1", "pole_2"),
            ("d", NA, "MT-B1", "pole_2"),
            ("e", NA, "MT-B1", "compromise"),
            ("f", NA, "MT-B1", "open"),
            ("g", NA, "MT-B1", "tragic"),
            ("h", NA, "MT-B1", "differs"),
        ]
    )
    table = T.count_sides(pairs)
    assert list(table.columns) == [
        "code",
        "n_pole_1",
        "n_pole_2",
        "n_sided",
        "n_compromise",
        "n_open",
        "n_tragic",
        "n_differs",
        "n_unranked",
        "n_storylines",
        "share_pole_2",
        "low",
        "high",
    ]
    # Wilson 95% of 3 in 4, by hand: centre (3 + 1.9208)/7.8416 = 0.6275, half 1.96·sqrt(0.75 + 0.9604)/7.8416
    # = 0.3269
    assert list(table.iloc[0]) == ["MT-B1", 1, 3, 4, 1, 1, 1, 1, 4, 8, "0.750", "0.301", "0.954"]


def test_rows_are_sorted_by_storylines_that_take_a_side_then_all_then_code() -> None:
    pairs = _pairs_table(
        [
            ("a", NA, "MT-E3", "pole_2"),
            ("b", NA, "MT-E3", "pole_1"),  # 2 sided, 2 in all: first
            ("a", NA, "MT-B1", "pole_1"),
            ("b", NA, "MT-B1", "open"),
            ("c", NA, "MT-B1", "open"),  # 1 sided, 3 in all: second
            ("a", NA, "MT-A1", "pole_1"),  # 1 sided, 1 in all: third
            ("a", NA, "MT-D1", "pole_2"),  # 1 sided, 1 in all: after MT-A1 by code
        ]
    )
    assert list(T.count_sides(pairs)["code"]) == ["MT-E3", "MT-B1", "MT-A1", "MT-D1"]


def test_a_tension_no_storyline_sides_in_has_no_share() -> None:
    pairs = _pairs_table([("a", NA, "MT-B2", "open"), ("b", NA, "MT-B2", "compromise")])
    row = T.count_sides(pairs).iloc[0]
    assert (row["n_sided"], row["n_unranked"], row["share_pole_2"], row["low"], row["high"]) == (
        0,
        2,
        NA,
        NA,
        NA,
    )


@pytest.mark.parametrize(
    ("n_pole_2", "n_sided", "low", "high"),
    [
        # Wilson 95%, by hand: centre (k + z²/2)/(n + z²), half z·sqrt(k(n-k)/n + z²/4)/(n + z²), z 1.96
        (3, 24, 0.0434, 0.3100),
        (0, 8, 0.0, 0.3244),
        (1, 1, 0.2065, 1.0),
    ],
    ids=["three_of_24", "none_of_8", "one_of_1"],
)
def test_interval_is_wilson(n_pole_2: int, n_sided: int, low: float, high: float) -> None:
    assert T.calc_interval(n_pole_2, n_sided) == (pytest.approx(low, abs=5e-5), pytest.approx(high, abs=5e-5))


@pytest.mark.parametrize(
    ("conflict", "message"),
    [
        (f"tt1,{NA},MT-A1,x,central,no_ending", "answer 'no_ending'"),
        (f"tt1,{NA},MT-Z9,x,central,pole_1", "code 'MT-Z9'"),
        ("tt1,Arc Z,MT-A1,x,central,pole_1", "not a storyline"),
    ],
    ids=["answer_not_placed", "unknown_tension", "unknown_storyline"],
)
def test_bad_entries_are_errors(tmp_path: Path, conflict: str, message: str) -> None:
    codings = _codings(tmp_path, ["tt1,full,negative,nature"], [], [conflict])
    with pytest.raises(ValueError, match=message):
        _pairs(codings)


def test_missing_column_is_an_error(tmp_path: Path) -> None:
    codings = _codings(tmp_path, ["tt1,full,negative,nature"], [], [])
    (codings / "conflicts.csv").write_text("imdb_id,unit,code\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing columns"):
        T.read_tensions(codings / "conflicts.csv")


def test_a_portrayal_outside_its_set_is_an_error(tmp_path: Path) -> None:
    codings = _codings(tmp_path, ["tt1,full,Negativ,nature"], [], [])
    with pytest.raises(ValueError, match="'Negativ'"):
        T.make_storylines(codings)


def test_no_tension_staged_is_an_error(tmp_path: Path) -> None:
    codings = _codings(tmp_path, ["tt1,full,negative,nature"], [], [f"tt1,{NA},MV-welfare,x,central,{NA}"])
    with pytest.raises(ValueError, match="no storyline stages a tension"):
        T.run(codings=codings, out=tmp_path / "out")


def test_run_writes_the_counts_of_the_readme_and_the_pairs(tmp_path: Path) -> None:
    out = tmp_path / "out"
    T.run(codings=_tiny(tmp_path / "codings"), out=out)
    readme = (out / "README.md").read_text(encoding="utf-8")
    # coded: tt1, Arc A, Arc B, tt3, tt4 (tt5 never coded); staging: tt1, Arc A, Arc B, tt3 (not rated); pairs: 6
    assert "- 4 of 5 storylines stage a moral tension" in readme
    assert "1 of them not rated for portrayal" in readme
    assert "6 storyline-tension pairs" in readme
    assert "1 storyline of works whose conflicts were never coded left out" in readme
    assert "1 answers a tension in different ways" in readme
    assert (
        "Not staged by any storyline: MT-A2, MT-B1, MT-B2, MT-B3, MT-C1, MT-D1, MT-D2, MT-D3, MT-D4."
        in readme
    )
    pairs = (out / "tension_storylines.csv").read_text(encoding="utf-8").splitlines()
    assert pairs[0] == "imdb_id,unit,code,answer"
    assert len(pairs) == 7
    svg = (out / "tension_sides.svg").read_text(encoding="utf-8")
    assert "4 of 5 storylines stage a tension" in svg


def test_dots_sit_at_the_share_in_the_colour_of_their_side(tmp_path: Path) -> None:
    pairs = _pairs(_tiny(tmp_path))
    svg = T.format_chart_svg(T.count_sides(pairs), n_staging=4, n_storylines=5)
    # MT-A1: 2 pole_1, 0 pole_2: at the left end, blue; MT-E3: all pole_2: at the right end, orange
    assert "<circle cx='330.0' cy='148' r='7' fill='#257de0'" in svg  # first row: 2 sided, 4 in all
    assert "<circle cx='700.0' cy='200' r='7' fill='#c8511a'" in svg


def test_no_row_is_faded(tmp_path: Path) -> None:
    """The curator, 2026-12-22: no tension is drawn faded; the only opacity is the whiskers'."""
    pairs = _pairs(_tiny(tmp_path))
    svg = T.format_chart_svg(T.count_sides(pairs), n_staging=4, n_storylines=5)
    assert set(re.findall(r"opacity='([0-9.]+)'", svg)) == {"0.35"}
    assert svg.count("stroke-width='4' stroke-linecap='round' opacity='0.35'") == len(
        re.findall(r"opacity=", svg)
    )


def test_the_chart_names_every_tension_staged(tmp_path: Path) -> None:
    pairs = _pairs(_tiny(tmp_path))
    svg = T.format_chart_svg(T.count_sides(pairs), n_staging=4, n_storylines=5)
    for title in (
        "The natural order against the creation",
        "Punishment against mercy",
        "Two ways of knowing",
    ):
        assert title in svg
