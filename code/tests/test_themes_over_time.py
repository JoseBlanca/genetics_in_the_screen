"""Tests of the themes over time (code/analysis/themes_over_time.py)."""

import json
from pathlib import Path

import pandas as pd
import pytest

import themes_over_time as T

HEADER = "imdb_id,type,year,documentary,groups,prominence,series_imdb_id,themes"
NA = "not_applicable"


def _write(folder: Path, lines: list[str]) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "population.csv"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _population(tmp_path: Path, rows: list[str]) -> pd.DataFrame:
    return T.read_population(_write(tmp_path, [HEADER, *rows]))


@pytest.mark.parametrize(
    ("row", "in_scope"),
    [
        (f"tt1,film,1990,no,genetics,plot_theme,{NA},cloning", True),
        (f"tt1,film,1990,no,genetics,mention,{NA},cloning", False),  # genetics only mentioned
        (
            f"tt1,film,1990,no,eugenics,mention,{NA},eugenics",
            True,
        ),  # eugenics group: in, whatever the prominence
        (f"tt1,film,1990,no,nature_nurture,not_applicable,{NA},heredity", True),
        (f"tt1,film,1990,yes,genetics,plot_theme,{NA},cloning", False),  # a documentary
        (f"tt1,film,1990,no,genetics|eugenics,mention,{NA},eugenics", True),
    ],
    ids=["plot theme", "mention only", "eugenics", "nature nurture", "documentary", "two groups"],
)
def test_the_scope_is_the_draws(tmp_path: Path, row: str, in_scope: bool) -> None:
    kept, left_out = T.select_in_scope(_population(tmp_path, [row]))
    assert (len(kept), sum(left_out.values())) == ((1, 0) if in_scope else (0, 1))


def test_a_series_and_its_episodes_are_one_work_dated_by_the_earliest(tmp_path: Path) -> None:
    population = _population(
        tmp_path,
        [
            f"tt9,series,1994,no,genetics,plot_theme,{NA},mutants",
            "tt10,episode,1996,no,genetics,plot_theme,tt9,cloning|mutants",
            "tt11,episode,1993,no,genetics,plot_theme,tt9,cloning",
            "tt20,episode,2001,no,genetics,plot_theme,tt21,dna_identification",  # its series is not an entry
            f"tt30,film,1958,no,genetics,plot_theme,{NA},",
        ],
    )
    works = T.make_works(population)
    assert list(works.itertuples(index=False, name=None)) == [
        ("tt21", 2001, ("dna_identification",)),
        ("tt30", 1958, ()),
        ("tt9", 1993, ("cloning", "mutants")),
    ]


def test_an_episode_out_of_scope_neither_dates_its_series_nor_adds_its_tags(tmp_path: Path) -> None:
    # As in the draws: the scope is applied per entry, then a series' entries in scope make one work.
    population = _population(
        tmp_path,
        [
            f"tt9,series,1994,no,genetics,plot_theme,{NA},mutants",
            "tt10,episode,1990,no,genetics,mention,tt9,zombies",
            f"tt30,film,1995,no,,not_applicable,{NA},",
        ],
    )
    kept, left_out = T.select_in_scope(population)
    assert list(T.make_works(kept).itertuples(index=False, name=None)) == [("tt9", 1994, ("mutants",))]
    assert left_out == {"documentary": 0, "genetics only mentioned": 1, "in no group of the site": 1}


def test_an_entry_in_scope_with_no_tags_is_kept(tmp_path: Path) -> None:
    kept, _ = T.select_in_scope(_population(tmp_path, [f"tt1,film,1990,no,genetics,plot_theme,{NA},"]))
    assert list(kept["imdb_id"]) == ["tt1"]


@pytest.mark.parametrize(
    ("year", "period"),
    [(1914, "before 1960"), (1959, "before 1960"), (1960, "1960s"), (1979, "1970s"), (2026, "2020s")],
)
def test_periods(year: int, period: str) -> None:
    assert T.get_period(year) == period


def test_shares_per_period_with_the_combined_theme() -> None:
    works = pd.DataFrame(
        [
            ("a", 1950, "film", ("eugenics",), 1),
            (
                "b",
                1955,
                "film",
                ("nature_nurture", "eugenics"),
                1,
            ),  # both tags: counted once in the combined theme
            ("c", 1958, "film", ("cloning",), 1),
            ("d", 1975, "film", ("cloning", "mutants"), 1),
        ],
        columns=["work", "year", "kind", "themes", "n_entries"],
    )
    table = T.count_by_period(works).set_index(["period", "theme"])
    assert table.loc[("before 1960", "eugenics_or_nature_nurture"), "n_works"] == 2
    assert table.loc[("before 1960", "eugenics_or_nature_nurture"), "n_period"] == 3
    assert table.loc[("before 1960", "eugenics_or_nature_nurture"), "share"] == "0.667"
    assert table.loc[("1970s", "mutants"), "share"] == "1.000"
    assert table.loc[("1960s", "cloning"), "n_period"] == 0
    assert table.loc[("1960s", "cloning"), "share"] == NA  # no works in the period: no share
    assert sorted(set(table.index.get_level_values("theme"))) == sorted(theme.key for theme in T.THEMES)


def test_the_themes_are_in_the_order_of_their_peaks_with_their_events() -> None:
    assert [theme.key for theme in T.THEMES] == [
        "eugenics_or_nature_nurture",
        "mutants",
        "cloning",
        "genetic_engineering",
    ]
    assert [[(event.year, T.get_period(event.year)) for event in theme.events] for theme in T.THEMES] == [
        [(1946, "before 1960")],
        [(1952, "before 1960")],
        [(1971, "1970s"), (1997, "1990s")],
        [(1975, "1970s")],
    ]


def test_an_entry_in_scope_without_its_tags_is_an_error(tmp_path: Path) -> None:
    population = _population(tmp_path, [f"tt1,film,1990,no,genetics,plot_theme,{NA},pending"])
    with pytest.raises(ValueError, match="tt1"):
        T.select_in_scope(population)


@pytest.mark.parametrize(
    ("row", "message"),
    [
        (f"tt1,film,ninety,no,genetics,plot_theme,{NA},cloning", "entry tt1: year 'ninety'"),
        (f"tt1,film,1990,maybe,genetics,plot_theme,{NA},cloning", "maybe"),
        (f"tt1,film,1990,no,genetic,plot_theme,{NA},cloning", "genetic"),
        (f"tt1,film,1990,no,genetics,central,{NA},cloning", "central"),
        (f"tt1,book,1990,no,genetics,plot_theme,{NA},cloning", "book"),
        (f"tt1,film,1990,no,genetics,plot_theme,{NA},kittens", "kittens"),
        (f"tt1,episode,1990,no,genetics,plot_theme,{NA},cloning", "series"),
    ],
    ids=["year", "documentary", "group", "prominence", "type", "theme", "episode without series"],
)
def test_bad_population_rows_raise(tmp_path: Path, row: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        T.read_population(_write(tmp_path, [HEADER, row]))


def test_run_writes_the_chart_the_table_and_the_readme(tmp_path: Path) -> None:
    path = _write(
        tmp_path / "inputs",
        [
            HEADER,
            f"tt1,film,1950,no,eugenics,not_applicable,{NA},eugenics",
            f"tt8,film,1955,no,genetics,plot_theme,{NA},cloning",
            f"tt2,film,1975,no,genetics,plot_theme,{NA},cloning|genetic_engineering",
            f"tt3,film,1977,no,genetics,plot_theme,{NA},mutants",
            f"tt6,series,1979,no,genetics,plot_theme,{NA},mutants",
            "tt7,episode,1981,no,genetics,plot_theme,tt6,cloning",  # with its series: a 1970s work
            f"tt4,film,1977,no,genetics,mention,{NA},mutants",  # out of scope: mentioned only
            f"tt5,film,1977,yes,genetics,plot_theme,{NA},mutants",  # out of scope: a documentary
        ],
    )
    out = tmp_path / "out"
    T.run(population=path, out=out)
    table = pd.read_csv(out / "themes_by_period.csv", dtype=str, keep_default_na=False)
    row = table[(table.period == "1970s") & (table.theme == "cloning")].iloc[0]
    assert (row.n_works, row.n_period, row.share) == ("2", "3", "0.667")
    svg = (out / "themes_over_time.svg").read_text(encoding="utf-8")
    # The layout (TOP 116, PANEL 96, GAP 40; x from 278 by 62 per period), worked by hand:
    assert "<title>1970s: 3 works</title><circle cx='402.0' cy='211.3'" in svg  # works panel, scale 0-400
    assert "<title>Cloning, 1970s: 2 of 3 works</title><circle cx='402.0' cy='540.0'" in svg
    # eugenics before 1960: 1 of 2 works, 50%, at y 288, hollow (fewer than 20 works)
    assert "cx='278.0' cy='288.0' r='4' fill='#ffffff'" in svg
    # events on the point of their period: from below when the point is near the top, else from above
    assert "M 278.0 348.0 L 278.0 306.0" in svg  # Nuremberg, eugenics panel, from below
    assert "M 278.0 388.0 L 278.0 464.0" in svg  # H-bomb, mutants panel at 0%, from above
    assert "M 402.0 620.0 L 402.0 558.0" in svg  # Watson, cloning at 67%, from below
    # the label of the first of two events sits a line (13) higher, clear of the second's
    assert "<text x='408.0' y='601.0' font-size='11' font-style='italic' fill='#3d3d3d'>1971 Watson" in svg
    assert "M 526.0 524.0 L 526.0 600.0" in svg  # Dolly, cloning at 0% in the 1990s, from above
    assert "<text x='532.0' y='522.0' font-size='11' font-style='italic' fill='#3d3d3d'>1997 Dolly" in svg
    assert "M 402.0 660.0 L 402.0 696.0" in svg  # Asilomar, genetic engineering at 33%, from above
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "5 works from 6 entries in scope" in readme
    assert (
        "2 entries out of scope: 1 documentary, 1 with genetics only mentioned, 0 in no group of the site"
        in readme
    )
    assert "several themes" in readme
    assert "before 1960 (2)" in readme


def test_two_events_from_above_have_their_labels_a_line_apart(tmp_path: Path) -> None:
    # As on the real data: cloning low in both periods (1 work of 4), both arrows from above.
    years = [1975, 1995] * 3
    rows = [f"tt{i},film,{year},no,genetics,plot_theme,{NA},heredity" for i, year in enumerate(years)]
    rows += [f"tt{year},film,{year},no,genetics,plot_theme,{NA},cloning" for year in (1975, 1995)]
    T.run(population=_write(tmp_path / "in", [HEADER, *rows]), out=tmp_path / "out")
    svg = (tmp_path / "out" / "themes_over_time.svg").read_text(encoding="utf-8")
    # the panel's top is at y 524, 25% at 590: the arrows end 20 above it
    assert "M 402.0 511.0 L 402.0 570.0" in svg
    assert "<text x='408.0' y='509.0' font-size='11' font-style='italic' fill='#3d3d3d'>1971 Watson" in svg
    assert "M 526.0 524.0 L 526.0 570.0" in svg
    assert "<text x='532.0' y='522.0' font-size='11' font-style='italic' fill='#3d3d3d'>1997 Dolly" in svg
    readme = (tmp_path / "out" / "README.md").read_text(encoding="utf-8")
    assert "Cloning: 1971 Watson: “Moving Toward the Clonal Man”, 1997 Dolly the sheep announced" in readme


def test_a_share_above_the_scale_is_an_error() -> None:
    works = pd.DataFrame([("a", 1950, ("eugenics",))], columns=["work", "year", "themes"])
    with pytest.raises(ValueError, match="above the scale"):
        T.format_chart_svg(T.count_by_period(works), 1)


def test_the_tags_are_the_schemas() -> None:
    schema = json.loads(
        Path(__file__).resolve().parents[2].joinpath("works/schema/title.schema.json").read_text()
    )
    values = schema["properties"]["themes"]["oneOf"][1]["properties"]["values"]["items"]["enum"]
    assert set(values) == T.TAGS


def test_a_missing_column_and_a_repeated_entry_raise(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="missing columns"):
        T.read_population(_write(tmp_path / "a", ["imdb_id,type,year", "tt1,film,1990"]))
    row = f"tt1,film,1990,no,genetics,plot_theme,{NA},cloning"
    with pytest.raises(ValueError, match="listed twice"):
        T.read_population(_write(tmp_path / "b", [HEADER, row, row]))


def test_nothing_in_scope_is_an_error(tmp_path: Path) -> None:
    path = _write(tmp_path, [HEADER, f"tt1,film,1990,yes,genetics,plot_theme,{NA},cloning"])
    with pytest.raises(ValueError, match="no entry in scope"):
        T.run(population=path, out=tmp_path / "out")
