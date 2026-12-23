"""Tests of the topics in books and in films (code/analysis/topics_books_films.py)."""

from pathlib import Path

import pandas as pd
import pytest

import themes_over_time
import topics_books_films as B

HEADER = "topic,corpus,word,found,year,per_million_words"
NA = "not_applicable"
FIRST, LAST = 1900, 2022


def _write(path: Path, lines: list[str]) -> Path:
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _shares(rows: list[tuple[str, str, str, int, float]]) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=["topic", "corpus", "word", "year", "per_million_words"])


def _full_table(path: Path) -> Path:
    """Every topic in both corpora, one word each: 1 per million every year, 4 from 2000 to 2004."""
    lines = [HEADER]
    for topic in B.TOPICS:
        for corpus in ("en-US", "en-fiction"):
            lines += [
                f"{topic.name},{corpus},word,yes,{year},{4 if 2000 <= year <= 2004 else 1}"
                for year in range(FIRST, LAST + 1)
            ]
    return _write(path, lines)


def test_a_book_line_is_the_median_year_of_the_summed_words() -> None:
    # 1900-04, two words: sums 1, 2, 3, 100 (a glitch), 5 -> median 3; 1905-06: 7, 9 -> 8.
    sums = {1900: (1, 0), 1901: (1, 1), 1902: (2, 1), 1903: (99, 1), 1904: (5, 0), 1905: (7, 0), 1906: (4, 5)}
    rows = [
        ("Eugenics", "en-US", word, year, float(pair[i]))
        for year, pair in sums.items()
        for i, word in enumerate(("eugenics", "eugenic"))
    ]
    lines = B.make_book_lines(_shares(rows))
    assert list(lines[["topic", "line", "period", "value"]].itertuples(index=False, name=None)) == [
        ("Eugenics", "US books", "1900-04", 3.0),
        ("Eugenics", "US books", "1905-09", 8.0),
    ]


def test_the_two_corpora_are_two_lines() -> None:
    rows = [("Eugenics", "en-US", "eugenics", 1900, 1.0), ("Eugenics", "en-fiction", "eugenics", 1900, 5.0)]
    lines = B.make_book_lines(_shares(rows))
    assert dict(zip(lines["line"], lines["value"], strict=True)) == {"US books": 1.0, "Fiction books": 5.0}


@pytest.mark.parametrize(
    ("year", "period"),
    [
        (1914, "before 1960"),
        (1959, "before 1960"),
        (1960, "1960s"),
        (1969, "1960s"),
        (1970, "1970-74"),
        (1999, "1995-99"),
        (2019, "2015-19"),
        (2020, "2020 on"),
        (2026, "2020 on"),
    ],
)
def test_the_periods_of_the_films(year: int, period: str) -> None:
    assert B.get_film_period(year) == period


def test_a_film_line_is_the_share_of_the_periods_works_with_the_tag() -> None:
    works = pd.DataFrame(
        [
            ("a", 1914, ("eugenics",)),
            ("b", 1934, ("eugenics", "heredity")),
            ("c", 1959, ()),
            ("d", 1971, ("cloning",)),
            ("e", 1974, ("eugenics", "cloning")),
            ("f", 1974, ("mutants",)),
            ("g", 1975, ("cloning",)),
        ],
        columns=["work", "year", "themes"],
    )
    lines = B.make_film_lines(works).set_index(["topic", "period"])
    counts = dict(zip(lines.index, zip(lines["n_works"], lines["n_period"], strict=True), strict=True))
    assert counts["Eugenics", "before 1960"] == (2, 3)
    assert counts["Cloning people", "1970-74"] == (2, 3)
    assert counts["Cloning people", "1975-79"] == (1, 1)
    assert lines.loc[("Cloning people", "1970-74"), "value"] == pytest.approx(2 / 3)
    assert lines.loc[("Eugenics", "before 1960"), "x"] == 1934  # the median year of its three works
    assert "Recombinant DNA debate" not in lines.index.get_level_values("topic")  # it has no film tag
    assert "1960s" not in lines.index.get_level_values("period")  # no works: no share, no point


def test_each_line_is_scaled_to_its_own_highest_period() -> None:
    lines = pd.DataFrame(
        [("T", "US books", 2.0), ("T", "US books", 8.0), ("T", "Fiction books", 0.5), ("U", "US books", 0.0)],
        columns=["topic", "line", "value"],
    )
    assert B.calc_share_of_peak(lines)["of_peak"].to_list() == [0.25, 1.0, 1.0, 0.0]
    assert "of_peak" not in lines.columns


@pytest.mark.parametrize(
    ("line", "message"),
    [
        ("Eugenics,en-GB,eugenics,yes,1900,1", "unknown topic or corpus"),
        ("Dragons,en-US,dragon,yes,1900,1", "unknown topic or corpus"),
        ("Eugenics,en-US,eugenics,maybe,1900,1", "maybe"),
        ("Eugenics,en-US,eugenics,yes,190x,1", "190x"),
        ("Eugenics,en-US,eugenics,yes,1900,", "eugenics"),
        ("Eugenics,en-US,eugenics,yes,1900,-1", "-1"),
        ("Eugenics,en-US,eugenics,yes,1900", "Eugenics.*cells"),
    ],
    ids=["corpus", "topic", "found", "year", "empty share", "negative share", "short row"],
)
def test_bad_share_rows_raise(tmp_path: Path, line: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        B.read_shares(_write(tmp_path / "s.csv", [HEADER, line]))


def test_a_table_with_a_hole_a_repeat_or_a_column_missing_raises(tmp_path: Path) -> None:
    full = _full_table(tmp_path / "full.csv").read_text(encoding="utf-8").splitlines()
    assert len(B.read_shares(tmp_path / "full.csv")) == 9 * 2 * 123
    with pytest.raises(ValueError, match=r"Eugenics.*en-US.*word"):
        B.read_shares(_write(tmp_path / "hole.csv", [full[0], *full[2:]]))
    with pytest.raises(ValueError, match="twice"):
        B.read_shares(_write(tmp_path / "twice.csv", [*full, full[1]]))
    capitals = [row.replace(",word,", ",Word,") for row in full if row.startswith("Eugenics,en-US")]
    with pytest.raises(ValueError, match="twice"):  # the shares are of any capitals: it would count double
        B.read_shares(_write(tmp_path / "capitals.csv", [*full, *capitals]))
    no_fiction = [row for row in full if not row.startswith("Eugenics,en-fiction")]
    with pytest.raises(ValueError, match=r"no words.*Eugenics.*en-fiction"):
        B.read_shares(_write(tmp_path / "corpus.csv", no_fiction))
    with pytest.raises(ValueError, match="missing columns"):
        B.read_shares(_write(tmp_path / "column.csv", ["topic,corpus", "Eugenics,en-US"]))


def test_the_topics_and_the_tags_that_stand_for_them() -> None:
    assert [(topic.name, topic.tag) for topic in B.TOPICS] == [
        ("Eugenics", "eugenics"),
        ("Radiation and mutants", "mutants"),
        ("Germ weapons", "bioweapon"),
        ("Recombinant DNA debate", NA),
        ("Genetic engineering", "genetic_engineering"),
        ("Test-tube babies", "donor_conception"),
        ("Cloning people", "cloning"),
        ("Genetic testing", "genetic_testing"),
        ("GM food and crops", "gmo"),
    ]
    # a tag the schema does not have would draw a line of zeros
    assert {topic.tag for topic in B.TOPICS} - {NA} <= themes_over_time.TAGS


def test_the_points_sit_at_the_middle_of_their_periods() -> None:
    shares = _shares([("Eugenics", "en-US", "eugenics", year, 1.0) for year in range(FIRST, LAST + 1)])
    books = B.make_book_lines(shares).set_index("period")["x"].to_dict()
    assert (books["1900-04"], books["2000-04"], books["2020-22"]) == (1902.5, 2002.5, 2021.5)
    works = pd.DataFrame(
        [("a", 1961, ()), ("b", 1972, ()), ("c", 2025, ())], columns=["work", "year", "themes"]
    )
    films = B.make_film_lines(works).drop_duplicates("period").set_index("period")["x"].to_dict()
    assert films == {"1960s": 1965.0, "1970-74": 1972.5, "2020 on": 2022.0}


def _write_population(path: Path, rows: list[str]) -> Path:
    header = "imdb_id,type,year,documentary,groups,prominence,series_imdb_id,themes"
    return _write(path, [header, *rows])


def test_marks_dashes_and_peaks_of_the_film_lines(tmp_path: Path) -> None:
    # 1960s: 19 works, all mutants, 1 also cloning; 1970-74: 20, all both; 1975-79: 20, all cloning.
    rows = [f"tt{i},film,1965,no,genetics,plot_theme,{NA},mutants" for i in range(18)]
    rows += [f"tt18,film,1965,no,genetics,plot_theme,{NA},mutants|cloning"]
    rows += [f"tt{i},film,1970,no,genetics,plot_theme,{NA},mutants|cloning" for i in range(19, 39)]
    rows += [f"tt{i},film,1975,no,genetics,plot_theme,{NA},cloning" for i in range(39, 59)]
    population = _write_population(tmp_path / "population.csv", rows)
    out = tmp_path / "out"
    B.run(shares=_full_table(tmp_path / "shares.csv"), population=population, out=out)
    svg = (out / "topics_books_films.svg").read_text(encoding="utf-8")
    # x: 1965 at 262 + 65 / 125 * 800 = 678; 1972.5 at 726; 1977.5 at 758. Mutants, the second row, has
    # its base at 132 + 110 + 84 = 326 and its peak at 242; cloning's base is at 876, 1 of 19 at 871.6.
    assert "points='678.0,242.0 726.0,242.0 758.0,326.0' fill='none' stroke='#1a1a1a'" in svg
    assert "points='678.0,871.6 726.0,792.0 758.0,792.0' fill='none' stroke='#1a1a1a'" in svg
    assert "<circle cx='678.0' cy='242.0' r='3' fill='#ffffff'" in svg  # 19 works: hollow
    assert "<circle cx='726.0' cy='242.0' r='3' fill='#1a1a1a'" in svg  # 20 works: filled
    mutants = svg[svg.index("points='678.0,242.0") :]
    cloning = svg[svg.index("points='678.0,871.6") :]
    assert "stroke-dasharray" in mutants[: mutants.index("/>")]  # 39 works with the tag
    assert "stroke-dasharray" not in cloning[: cloning.index("/>")]  # 41 works
    assert "film tag “mutants”, 39 works<" in svg
    assert "film peak: 19 of 19 works<" in svg
    assert "film tag “gmo”, 0 works<" in svg
    assert "fewer than 20 works: 1960s (19)." in svg


def test_a_book_line_has_its_colour_and_a_dot_on_its_peak(tmp_path: Path) -> None:
    # eugenics in fiction peaks in 1910-14 instead of 2000-04
    lines = []
    for line in _full_table(tmp_path / "shares.csv").read_text(encoding="utf-8").splitlines():
        rest, year, _ = line.rsplit(",", 2)
        early = "8" if year.startswith("191") and year < "1915" else "1"
        lines.append(f"{rest},{year},{early}" if line.startswith("Eugenics,en-fiction") else line)
    population = _write_population(
        tmp_path / "population.csv", [f"tt1,film,1972,no,genetics,plot_theme,{NA},cloning"]
    )
    out = tmp_path / "out"
    B.run(shares=_write(tmp_path / "peaks.csv", lines), population=population, out=out)
    svg = (out / "topics_books_films.svg").read_text(encoding="utf-8")
    # the first row's peak is at y 132; 2002.5 at x 918, 1912.5 at x 342
    assert "<circle cx='918.0' cy='132.0' r='4' fill='#2a78d6'" in svg
    assert "<circle cx='342.0' cy='132.0' r='4' fill='#eb6834'" in svg
    assert "<circle cx='342.0' cy='132.0' r='4' fill='#2a78d6'" not in svg
    table = pd.read_csv(out / "topics_by_period.csv", dtype=str)
    order = list(dict.fromkeys(zip(table["topic"], table["line"], strict=True)))
    assert order[:4] == [
        ("Eugenics", "US books"),
        ("Eugenics", "Fiction books"),
        ("Eugenics", "Films and series"),
        ("Radiation and mutants", "US books"),
    ]
    assert list(table["period"][:3]) == ["1900-04", "1905-09", "1910-14"]


def test_a_population_with_nothing_in_scope_is_an_error(tmp_path: Path) -> None:
    population = _write_population(
        tmp_path / "population.csv", [f"tt1,film,1972,yes,genetics,plot_theme,{NA},cloning"]
    )
    with pytest.raises(ValueError, match="no entry in scope"):
        B.run(shares=_full_table(tmp_path / "s.csv"), population=population, out=tmp_path / "out")


def test_run_writes_the_chart_the_table_and_the_readme(tmp_path: Path) -> None:
    shares = _full_table(tmp_path / "shares.csv")
    text = shares.read_text(encoding="utf-8").replace("weapons,en-US,word,yes", "weapons,en-US,word,no")
    shares.write_text(text.replace("Eugenics,en-fiction,word", "Eugenics,en-fiction,novel"), encoding="utf-8")
    population = _write(
        tmp_path / "population.csv",
        [
            "imdb_id,type,year,documentary,groups,prominence,series_imdb_id,themes",
            f"tt1,film,1950,no,eugenics,not_applicable,{NA},eugenics",
            f"tt2,film,1972,no,genetics,plot_theme,{NA},cloning",
            f"tt3,film,1973,no,genetics,plot_theme,{NA},mutants",
            f"tt4,film,1977,no,genetics,plot_theme,{NA},cloning",
            f"tt5,film,1977,no,genetics,mention,{NA},cloning",  # out of scope: only mentioned
            f"tt6,film,1977,yes,genetics,plot_theme,{NA},cloning",  # out of scope: documentaries
            f"tt7,film,1977,yes,genetics,plot_theme,{NA},cloning",
        ],
    )
    out = tmp_path / "out"
    B.run(shares=shares, population=population, out=out)
    table = pd.read_csv(out / "topics_by_period.csv", dtype=str, keep_default_na=False)
    films = table[(table.topic == "Cloning people") & (table.line == "Films and series")]
    assert list(
        films[["period", "n_works", "n_period", "value", "of_peak"]].itertuples(index=False, name=None)
    ) == [
        ("before 1960", "0", "1", "0.00000", "0.000"),
        ("1970-74", "1", "2", "0.50000", "0.500"),
        ("1975-79", "1", "1", "1.00000", "1.000"),
    ]
    books = table[(table.topic == "Eugenics") & (table.line == "US books")].set_index("period")
    assert (books.loc["2000-04", "value"], books.loc["2000-04", "of_peak"]) == ("4.00000", "1.000")
    assert (books.loc["2020-22", "of_peak"], books.loc["2020-22", "n_works"]) == ("0.250", NA)
    svg = (out / "topics_books_films.svg").read_text(encoding="utf-8")
    assert "Cloning people, Films and series, 1970-74: 1 of 2 works (50%), 50% of its peak" in svg
    assert "Eugenics, US books, 2000-04: 4.000 per million words, 100% of its peak" in svg
    # Cloning, the seventh row (TOP 132, 84 + 26 a row): base at 132 + 6 * 110 + 84 = 876, its half at 834;
    # 1970-74 at x 262 + 72.5 / 125 * 800 = 726.
    assert "<circle cx='726.0' cy='834.0' r='3'" in svg
    readme = (out / "README.md").read_text(encoding="utf-8")
    assert "4 works from 4 entries in scope" in readme
    assert "2 documentaries, 1 with genetics only mentioned, 0 in no group of the site" in readme
    assert "| Eugenics | word | novel | eugenics |" in readme
    assert "the curator, 2026-12-23" in readme
    assert "word (Germ weapons, en-US)" in readme  # a word with no series is named
