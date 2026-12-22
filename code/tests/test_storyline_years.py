"""Tests of the storylines' years (code/storyline_years.py)."""

import pytest

import storyline_years as Y

TABLE = """## The genetic stories

| Story | Kind | Episodes | Episode dossiers |
|---|---|---|---|
| The hybrid child | arc "Hybrid" | S1E5-S1E9 | tt11, tt12 |
| The breeding programme | arc "Breeding programme" | S2E1-S2E5 | tt21, tt22 |
| "Pilot" (S1E1) | none: a one-line mention | S1E1 | none |

## Questions
"""


@pytest.mark.parametrize(
    ("line", "year"),
    [
        ('# V "Red Rain" (S2E1, 2011)', 2011),
        ("# Heroes (2006)", 2006),
        ('# Dark Angel "Gill Girl" (S2E3)', None),
        ("", None),
    ],
    ids=["season and year", "year only", "no year", "empty"],
)
def test_an_episode_dossier_gives_its_year_in_its_title(line: str, year: int | None) -> None:
    assert Y.parse_dossier_year(line) == year


def test_a_unit_finds_its_episodes_in_the_enrichment_table_by_its_label() -> None:
    assert Y.find_episodes(TABLE, "Breeding programme") == ("tt21", "tt22")
    assert Y.find_episodes(TABLE, "Hybrid") == ("tt11", "tt12")
    assert Y.find_episodes(TABLE, "Gill Girl") == ()


def test_a_unit_is_dated_by_its_earliest_episode_or_else_by_its_series() -> None:
    years = {"tt11": 2010, "tt12": 2009, "tt21": 2011}
    assert Y.date_unit(("tt11", "tt12", "tt99"), years, 2009) == (2009, Y.Source.EPISODES)
    assert Y.date_unit(("tt21",), years, 2009) == (2011, Y.Source.EPISODES)
    assert Y.date_unit((), years, 2000) == (2000, Y.Source.SERIES_START)
    assert Y.date_unit(("tt99",), years, 2000) == (2000, Y.Source.SERIES_START)  # no dossier year found


def test_the_table_has_one_row_per_unit_sorted() -> None:
    rows = [
        Y.YearRow(imdb_id="tt9", unit="B", year=2011, source=Y.Source.EPISODES),
        Y.YearRow(imdb_id="tt9", unit="A", year=2000, source=Y.Source.SERIES_START),
    ]
    assert Y.format_years(rows) == "imdb_id,unit,year,source\ntt9,A,2000,series_start\ntt9,B,2011,episodes\n"


def test_a_series_without_its_table_of_stories_is_an_error() -> None:
    with pytest.raises(ValueError, match="genetic stories"):
        Y.find_episodes("# A dossier with no table\n", "Hybrid")


def test_a_label_with_a_comma_is_quoted() -> None:
    rows = [Y.YearRow(imdb_id="tt9", unit='S1E1 "Hello, world"', year=2001, source=Y.Source.EPISODES)]
    assert Y.format_years(rows) == 'imdb_id,unit,year,source\ntt9,"S1E1 ""Hello, world""",2001,episodes\n'
