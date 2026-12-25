"""Tests of how much the stories favour one good of each tension, or stay undecided
(code/analysis/tension_sides.py)."""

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
            f"tt3,{NA},MT-E3,x,central,open",  # MT-E3: one pole_2 (tt1), one undecided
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
        ("tt3", NA, "MT-E3", "open"),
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


def test_compromise_open_tragic_and_differs_count_as_undecided_at_the_middle() -> None:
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
    table = T.count_sides(pairs, seed=T.SEED)
    assert list(table.columns) == [
        "code",
        "n_pole_1",
        "n_undecided",
        "n_pole_2",
        "n_compromise",
        "n_open",
        "n_tragic",
        "n_differs",
        "n_storylines",
        "observed_position",
        "posterior_mean",
        "low",
        "high",
    ]
    row = list(table.iloc[0])
    # observed: (50·4 + 100·3)/8 = 62.5; posterior Dirichlet(2, 5, 4): (50·5 + 100·4)/11 = 59.09
    assert row[:11] == ["MT-B1", 1, 4, 3, 1, 1, 1, 1, 8, "62.5", "59.1"]
    # interval: 400,000 draws of stdlib random.gammavariate (seed 7), independent of numpy: 38.04 to 78.64
    assert (float(row[11]), float(row[12])) == (pytest.approx(38.04, abs=0.3), pytest.approx(78.64, abs=0.3))


def test_rows_are_sorted_by_storylines_then_code() -> None:
    pairs = _pairs_table(
        [
            ("a", NA, "MT-B1", "pole_1"),
            ("b", NA, "MT-B1", "open"),
            ("c", NA, "MT-B1", "open"),  # 3 storylines: first
            ("a", NA, "MT-E3", "pole_2"),
            ("b", NA, "MT-E3", "pole_1"),  # 2: second
            ("a", NA, "MT-D1", "pole_2"),  # 1: after MT-A1 by code
            ("a", NA, "MT-A1", "pole_1"),  # 1: third
        ]
    )
    assert list(T.count_sides(pairs, seed=T.SEED)["code"]) == ["MT-B1", "MT-E3", "MT-A1", "MT-D1"]


@pytest.mark.parametrize(
    ("counts", "mean", "low", "high"),
    [
        # mean: exact, (50·α_undecided + 100·α_pole_2)/Σα with α = counts + 1; interval: 400,000 draws of stdlib
        # random.gammavariate (seed 7), independent of numpy
        ((21, 5, 3), 21.875, 11.25, 35.16),
        ((0, 0, 2), 70.0, 33.36, 95.2),
        ((1, 0, 1), 50.0, 15.42, 84.57),
    ],
    ids=["many_for_pole_1", "two_for_pole_2", "one_each"],
)
def test_position_is_the_posterior_under_a_uniform_prior(
    counts: tuple[int, int, int], mean: float, low: float, high: float
) -> None:
    assert T.calc_position(*counts, seed=T.SEED) == (
        pytest.approx(mean, abs=1e-9),
        pytest.approx(low, abs=0.3),
        pytest.approx(high, abs=0.3),
    )


def test_the_interval_comes_from_the_seed_given() -> None:
    assert T.calc_position(4, 2, 2, seed=1) == T.calc_position(4, 2, 2, seed=1)
    assert T.calc_position(4, 2, 2, seed=1) != T.calc_position(4, 2, 2, seed=2)


def test_an_answer_not_placed_on_the_scale_is_an_error() -> None:
    with pytest.raises(ValueError, match="no_ending"):
        T.make_row("MT-A1", pd.Series(["pole_1", "no_ending"]), seed=T.SEED)


@pytest.mark.parametrize(
    ("conflict", "message"),
    [
        (f"tt1,{NA},MT-A1,x,central,maybe", "answer 'maybe'"),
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
    assert "7 storyline-tension pairs" in readme
    assert "1 storyline of works whose conflicts were never coded left out" in readme
    assert "1 answers a tension in different ways" in readme
    assert (
        "Not staged by any storyline: MT-A2, MT-B1, MT-B2, MT-B3, MT-C1, MT-D1, MT-D2, MT-D3, MT-D4."
        in readme
    )
    pairs = (out / "tension_storylines.csv").read_text(encoding="utf-8").splitlines()
    assert pairs[0] == "imdb_id,unit,code,answer"
    assert len(pairs) == 8
    assert "seeded with 20261222" in readme
    assert "2 of 2 storylines for pole 2 would show 70" in readme  # exact under Dirichlet(1, 1, 1)
    assert "not weighted by the samples of works" in readme
    svg = (out / "tension_balance.svg").read_text(encoding="utf-8")
    assert "4 of 5 storylines stage a tension" in svg


def _svg(tmp_path: Path) -> str:
    return T.format_chart_svg(
        T.count_sides(_pairs(_tiny(tmp_path)), seed=T.SEED), n_staging=4, n_storylines=5
    )


def test_bars_are_centred_on_the_undecided_and_dots_sit_at_the_mean(tmp_path: Path) -> None:
    svg = _svg(tmp_path)
    # The axis: centre 520, all of a tension's storylines 190 wide; a segment starts 1 in and is 2 narrower.
    # Row 1, MT-A1 (4 storylines): 2 pole_1, 2 undecided (differs, tragic), 0 pole_2. Blue from -(0.25 + 0.5)
    # to -0.25: x 377.5; grey from -0.25 to +0.25: x 472.5.
    assert "<rect x='378.5' y='160' width='93.0' height='22' fill='#257de0'/>" in svg
    assert "<rect x='473.5' y='160' width='93.0' height='22' fill='#c9c8c4'/>" in svg
    # posterior mean (50·3 + 100·1)/7 = 35.71: x = 520 + (35.71 - 50)/50 · 190 = 465.7
    assert "<circle cx='465.7' cy='171.0'" in svg
    # Row 2, MT-E3 (2 storylines): 0 pole_1, 1 undecided, 1 pole_2. Grey from -0.25 to +0.25, orange from +0.25
    # to +0.75: x 567.5.
    assert "<rect x='473.5' y='216' width='93.0' height='22' fill='#c9c8c4'/>" in svg
    assert "<rect x='568.5' y='216' width='93.0' height='22' fill='#c8511a'/>" in svg
    # posterior mean (50·2 + 100·2)/5 = 60: x = 558.0
    assert "<circle cx='558.0' cy='227.0'" in svg


def test_the_whisker_spans_the_credible_interval(tmp_path: Path) -> None:
    svg = _svg(tmp_path)
    # MT-E3, 0 · 1 · 1: interval 28.05 to 87.74 (400,000 draws of stdlib random.gammavariate, seed 7), so the
    # whisker runs from x = 520 + (28.05 - 50)/50 · 190 = 436.6 to 520 + (87.74 - 50)/50 · 190 = 663.4
    whisker = re.search(r"mean position 60 .*?<line x1='([0-9.]+)' x2='([0-9.]+)' y1='227.0'", svg)
    assert whisker is not None
    assert (float(whisker[1]), float(whisker[2])) == (
        pytest.approx(436.6, abs=1),
        pytest.approx(663.4, abs=1),
    )


def test_the_left_hand_good_is_pole_1(tmp_path: Path) -> None:
    svg = _svg(tmp_path)
    # MT-A1: pole 1 "the order of things" left of the bar, pole 2 "what the making brings" right of it
    assert (
        "<text x='320' y='176' font-size='11.5' text-anchor='end' fill='#5c5c5c'>the order of things</text>"
        in svg
    )
    assert "<text x='720' y='176' font-size='11.5' fill='#5c5c5c'>what the making brings</text>" in svg
    assert ">2 · 2 · 0<" in svg  # pole 1 · undecided · pole 2
    legend = re.findall(
        r"fill='(#[0-9a-f]{6})'/><text x='[0-9.]+' y='[0-9]+' font-size='12' fill='#1a1a1a'>([^<]+)<", svg
    )
    assert legend == [
        ("#257de0", "sides with the left-hand good"),
        ("#c9c8c4", "undecided: compromise, open, tragic, or both ways"),
        ("#c8511a", "sides with the right-hand good"),
    ]


def test_the_bars_and_the_dot_have_axes_of_their_own(tmp_path: Path) -> None:
    """The curator, 2026-12-22: the bars' shares labelled apart from the dot's positions."""
    svg = _svg(tmp_path)
    # the dot's axis above the rows, the bars' below them (3 rows: they end at 150 + 3 · 56 = 318)
    assert (
        "<text x='520.0' y='108' font-size='11' text-anchor='middle' fill='#6b6b6b'>dot: mean position</text>"
        in svg
    )
    assert ">50: undecided</text>" in svg
    assert (
        "<text x='520.0' y='342' font-size='11' text-anchor='middle' fill='#6b6b6b'>"
        "bar: share of the tension's storylines, from the centre</text>"
    ) in svg
    bar_ticks = re.findall(
        r"<text x='([0-9.]+)' y='328' font-size='11' text-anchor='middle' fill='#6b6b6b'>([^<]+)<", svg
    )
    assert bar_ticks == [
        ("330.0", "100%"),
        ("425.0", "50%"),
        ("520.0", "0"),
        ("615.0", "50%"),
        ("710.0", "100%"),
    ]


def test_no_row_is_faded(tmp_path: Path) -> None:
    """The curator, 2026-12-22: no tension is drawn faded."""
    pairs = _pairs(_tiny(tmp_path))
    svg = T.format_chart_svg(T.count_sides(pairs, seed=T.SEED), n_staging=4, n_storylines=5)
    assert "opacity" not in svg


def test_the_chart_names_every_tension_staged(tmp_path: Path) -> None:
    pairs = _pairs(_tiny(tmp_path))
    svg = T.format_chart_svg(T.count_sides(pairs, seed=T.SEED), n_staging=4, n_storylines=5)
    for title in (
        "The natural order against the creation",
        "Punishment against mercy",
        "Two ways of knowing",
    ):
        assert title in svg


def test_a_tension_the_story_stops_before_answering_is_left_out_and_counted(tmp_path: Path) -> None:
    # The curator, 2026-12-25.
    codings = _codings(
        tmp_path / "codings",
        ["tt1,full,negative,none", "tt2,full,negative,none"],
        [],
        [
            f"tt1,{NA},MT-C1,x,secondary,no_ending",
            f"tt2,{NA},MT-C1,x,central,no_ending",  # answered in another entry: that answer stands
            f"tt2,{NA},MT-C1,y,central,pole_1",
        ],
    )
    T.run(codings=codings, out=tmp_path / "out")
    rows = (tmp_path / "out" / "tension_storylines.csv").read_text(encoding="utf-8").splitlines()
    assert rows == ["imdb_id,unit,code,answer", f"tt2,{NA},MT-C1,pole_1"]
    assert "1 pair left out: the story stops" in (tmp_path / "out" / "README.md").read_text(encoding="utf-8")
