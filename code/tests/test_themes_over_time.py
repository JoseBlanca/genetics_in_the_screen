"""Tests of the themes over time (code/analysis/themes_over_time.py)."""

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
    kept, n_left_out = T.select_in_scope(_population(tmp_path, [row]))
    assert (len(kept), n_left_out) == ((1, 0) if in_scope else (0, 1))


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
        ("tt21", 2001, "tv", ("dna_identification",), 1),
        ("tt30", 1958, "film", (), 1),
        ("tt9", 1993, "tv", ("cloning", "mutants"), 3),
    ]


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
    assert [(theme.event_year, T.get_period(theme.event_year)) for theme in T.THEMES] == [
        (1946, "before 1960"),
        (1952, "before 1960"),
        (1978, "1970s"),
        (1975, "1970s"),
    ]


def test_an_entry_in_scope_without_its_tags_is_an_error(tmp_path: Path) -> None:
    population = _population(tmp_path, [f"tt1,film,1990,no,genetics,plot_theme,{NA},pending"])
    with pytest.raises(ValueError, match="tt1"):
        T.select_in_scope(population)


@pytest.mark.parametrize(
    ("row", "message"),
    [
        (f"tt1,film,ninety,no,genetics,plot_theme,{NA},cloning", "ninety"),
        (f"tt1,book,1990,no,genetics,plot_theme,{NA},cloning", "book"),
        (f"tt1,film,1990,no,genetics,plot_theme,{NA},kittens", "kittens"),
        (f"tt1,episode,1990,no,genetics,plot_theme,{NA},cloning", "series"),
    ],
    ids=["year", "type", "theme", "episode without series"],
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
            f"tt2,film,1975,no,genetics,plot_theme,{NA},cloning|genetic_engineering",
            f"tt3,film,1977,no,genetics,plot_theme,{NA},mutants",
            f"tt4,film,1977,no,genetics,mention,{NA},mutants",  # out of scope
        ],
    )
    out = tmp_path / "out"
    T.run(population=path, out=out)
    table = pd.read_csv(out / "themes_by_period.csv", dtype=str, keep_default_na=False)
    row = table[(table.period == "1970s") & (table.theme == "cloning")].iloc[0]
    assert (row.n_works, row.n_period, row.share) == ("1", "2", "0.500")
    svg = (out / "themes_over_time.svg").read_text(encoding="utf-8")
    assert "3 works" in svg
    assert "1975 Asilomar: recombinant DNA reaches the news" in svg
    assert "50%" in svg
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "3 works" in readme
    assert "1 entry out of scope" in readme
