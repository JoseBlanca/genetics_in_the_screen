"""Topics of genetics over time in US books, in fiction books and in our films and series: which of them
fiction anticipates, follows or ignores. One row per topic on a shared time axis, three lines each.

Books: Google Ngram, per million words, the sum of the words that stand for the topic in the corpus (US
English; English fiction), the median year of each five (a median, because single years hold glitches).
Fiction has its own words where novels use others than the debate does. Films: the share of the period's
works in scope that carry the topic's tag; population, scope and works as in `themes_over_time.py`; by five
years from 1970, and before that merged (before 1960, the 1960s), as the works are few. Each line is scaled
to its own highest period: the chart says when, not how much. Plain counts. Promoted from
`runs/explore/public_interest/` (the curator, 2026-12-23).

Reads the population snapshot (`inputs/population.csv`) and the words' yearly shares (`inputs/ngram.csv`, a
copy of `source_data/ngram/shares.csv`, collected by `code/collect_ngram.py`). Writes:
- `topics_books_films.svg`: the chart;
- `topics_by_period.csv`: per topic, line and period, the value, its share of the line's peak, the works;
- `README.md`: what it counts and the decisions it rests on.

Run: uv run code/analysis/topics_books_films.py --population FILE --shares FILE --out DIR
"""

import argparse
import csv
import math
from collections import Counter
from collections.abc import Hashable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import pandas as pd

import themes_over_time

NA = "not_applicable"
COLUMNS = ("topic", "corpus", "word", "found", "year", "per_million_words")
FIRST_YEAR, LAST_YEAR = 1900, 2022  # the years of the shares
# The periods are those of the plot the curator approved (2026-12-23).
SPAN = 5  # years in a period of the books, and of the films from 1970
MERGED_BEFORE, FIVES_FROM, LAST_FROM = 1960, 1970, 2020  # the films' periods: see get_film_period


class Line(StrEnum):
    US_BOOKS = "US books"
    FICTION = "Fiction books"
    FILMS = "Films and series"


CORPORA = {"en-US": Line.US_BOOKS, "en-fiction": Line.FICTION}


@dataclass(frozen=True, slots=True)
class Topic:
    """A topic, and the thematic tag that stands for it in the films (`not_applicable`: none does)."""

    name: str
    tag: str


# The topics, their order and their tags are those of the plot the curator approved (2026-12-23).
TOPICS: tuple[Topic, ...] = (
    Topic("Eugenics", "eugenics"),
    Topic("Radiation and mutants", "mutants"),
    Topic("Germ weapons", "bioweapon"),
    Topic("Recombinant DNA debate", NA),
    Topic("Genetic engineering", "genetic_engineering"),
    Topic("Test-tube babies", "donor_conception"),
    Topic("Cloning people", "cloning"),
    Topic("Genetic testing", "genetic_testing"),
    Topic("GM food and crops", "gmo"),
)


# ---- reading ----


def _parse_share(where: str, record: dict[str, str]) -> float:
    if not record["year"].isdigit():
        msg = f"{where}: year {record['year']!r} is not a year"
        raise ValueError(msg)
    if record["found"] not in {"yes", "no"}:
        msg = f"{where}: found {record['found']!r} is not yes or no"
        raise ValueError(msg)
    text = record["per_million_words"]
    if not text.replace(".", "", 1).isdigit():  # digits with one point at most: no sign, no NaN
        msg = f"{where}: share {text!r} is not a number of zero or more"
        raise ValueError(msg)
    return float(text)


def read_shares(path: Path) -> pd.DataFrame:
    """The words' yearly shares. Every topic must have words in both corpora, and every word every year
    once."""
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in COLUMNS if column not in (reader.fieldnames or ())]
        if missing:
            msg = f"{path}: missing columns {missing}"
            raise ValueError(msg)
        records = list(reader)
    names = {topic.name for topic in TOPICS}
    rows = []
    for record in records:
        if any(not record[column] for column in COLUMNS):  # a short row has None
            msg = f"{path}: {record}: empty cells"
            raise ValueError(msg)
        where = f"{path}: {record['topic']}, {record['corpus']}, {record['word']}, {record['year']}"
        if record["topic"] not in names or record["corpus"] not in CORPORA:
            msg = f"{where}: unknown topic or corpus"
            raise ValueError(msg)
        share = _parse_share(where, record)
        rows.append({**record, "year": int(record["year"]), "per_million_words": share})
    _check_complete(path, rows)
    return pd.DataFrame(rows, columns=list(COLUMNS))


def _check_complete(path: Path, rows: Sequence[dict[str, str | int | float]]) -> None:
    # Without capitals: the shares are of any capitals, so "GMO" and "gmo" would count the same uses twice.
    keys = Counter((row["topic"], row["corpus"], str(row["word"]).lower(), row["year"]) for row in rows)
    twice = [key for key, n in keys.items() if n > 1]
    if twice:
        msg = f"{path}: rows given twice: {twice}"
        raise ValueError(msg)
    years: dict[tuple[str, str, str], set[int]] = {}
    for topic, corpus, word, year in keys:
        years.setdefault((str(topic), str(corpus), str(word)), set()).add(int(year))
    for word, found in years.items():
        if found != set(range(FIRST_YEAR, LAST_YEAR + 1)):
            msg = f"{path}: {word} does not have every year from {FIRST_YEAR} to {LAST_YEAR}"
            raise ValueError(msg)
    given = {(topic, corpus) for topic, corpus, _ in years}
    without = [
        (topic.name, corpus) for topic in TOPICS for corpus in CORPORA if (topic.name, corpus) not in given
    ]
    if without:
        msg = f"{path}: no words for {without}"
        raise ValueError(msg)


# ---- counting ----


def make_book_lines(shares: pd.DataFrame) -> pd.DataFrame:
    """Per topic, corpus and five years: the words summed within each year, then the median year."""
    by_year = shares.groupby(["topic", "corpus", "year"], sort=False)["per_million_words"].sum().reset_index()
    by_period = by_year.assign(first=by_year["year"] // SPAN * SPAN).groupby(
        ["topic", "corpus", "first"], sort=False
    )
    medians = by_period["per_million_words"].median().reset_index()
    rows = []
    for topic, corpus, first, value in medians.itertuples(index=False, name=None):
        last = min(first + SPAN - 1, LAST_YEAR)
        rows.append(
            {
                "topic": topic,
                "line": CORPORA[corpus].value,
                "period": f"{first}-{last % 100:02d}",
                "x": (first + last + 1) / 2,
                "value": value,
                "n_works": NA,
                "n_period": NA,
            }
        )
    return pd.DataFrame(rows)


def get_film_period(year: int) -> str:
    """The films' period that contains the year: before 1960, the 1960s, then five years, 2020 on."""
    if year < MERGED_BEFORE:
        return "before 1960"
    if year < FIVES_FROM:
        return "1960s"
    if year >= LAST_FROM:
        return "2020 on"
    first = year // SPAN * SPAN
    return f"{first}-{(first + SPAN - 1) % 100:02d}"


def _calc_film_x(period: str, years: pd.Series) -> float:
    """Where the period sits on the axis: its middle; for the open first one, its works' median year."""
    if period == "before 1960":
        return float(years.median())
    if period == "1960s":
        return (MERGED_BEFORE + FIVES_FROM) / 2
    if period == "2020 on":
        return LAST_FROM + 2.0
    return int(period[:4]) + SPAN / 2


def make_film_lines(works: pd.DataFrame) -> pd.DataFrame:
    """Per topic with a tag and period with works: the works with the tag, the period's works, the share."""
    periods = works.assign(period=works["year"].map(get_film_period)).sort_values("year")
    rows = []
    for topic in TOPICS:
        if topic.tag == NA:
            continue
        for period, group in periods.groupby("period", sort=False):
            n_works = sum(topic.tag in tags for tags in group["themes"])
            rows.append(
                {
                    "topic": topic.name,
                    "line": Line.FILMS.value,
                    "period": period,
                    "x": _calc_film_x(str(period), group["year"]),
                    "value": n_works / len(group),
                    "n_works": n_works,
                    "n_period": len(group),
                }
            )
    return pd.DataFrame(rows)


def calc_share_of_peak(lines: pd.DataFrame) -> pd.DataFrame:
    """The lines with `of_peak`: the value over the highest of its topic and line (0 where all are 0)."""
    peak = lines.groupby(["topic", "line"])["value"].transform("max")
    return lines.assign(of_peak=(lines["value"] / peak.where(peak > 0, 1.0)))


# ---- drawing ----

FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
INK, MUTED = "#1a1a1a", "#5c5c5c"
# The dataviz palette's blue and orange, told apart by colour-blind readers; the films in ink, with points.
COLOURS = {Line.US_BOOKS: "#2a78d6", Line.FICTION: "#eb6834", Line.FILMS: INK}
LEFT, TOP, PLOT, ROW, GAP, RIGHT = 262, 132, 800, 84, 26, 40
AXIS_YEARS = 125  # the axis runs from 1900 to 2025
FEW_TAGGED = 40  # works; a topic whose tag has fewer has a dashed film line (guessed, not measured)


def _calc_x(year: float) -> float:
    return LEFT + (year - FIRST_YEAR) / AXIS_YEARS * PLOT


def _format_tip(topic: str, line: Line, row: Mapping[Hashable, str | int | float]) -> str:
    what = (
        f"{row['n_works']} of {row['n_period']} works ({row['value']:.0%})"
        if line is Line.FILMS
        else f"{row['value']:.3f} per million words"
    )
    return f"{topic}, {line.value}, {row['period']}: {what}, {row['of_peak']:.0%} of its peak"


def _format_line(topic: str, line: Line, rows: pd.DataFrame, base: float, dash: str) -> list[str]:
    """A line, a mark on each film point and on the peak of a book line, and a tooltip on every point."""
    colour = COLOURS[line]
    xs = [_calc_x(x) for x in rows["x"]]
    ys = [base - ROW * share for share in rows["of_peak"]]
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys, strict=True))
    parts = [
        f"<polyline points='{points}' fill='none' stroke='{colour}' stroke-width='2' stroke-linejoin='round'{dash}/>"
    ]
    for x, y, row in zip(xs, ys, rows.to_dict("records"), strict=True):
        spot = f"<circle cx='{x:.1f}' cy='{y:.1f}'"
        if line is Line.FILMS:
            fill = "#ffffff" if row["n_period"] < themes_over_time.SMALL_PERIOD else colour
            parts.append(f"{spot} r='3' fill='{fill}' stroke='{colour}' stroke-width='1.5'/>")
        elif math.isclose(row["of_peak"], 1.0):
            parts.append(f"{spot} r='4' fill='{colour}' stroke='#ffffff' stroke-width='1.5'/>")
        parts.append(
            f"{spot} r='8' fill='transparent'><title>{_format_tip(topic, line, row)}</title></circle>"
        )
    return parts


def _make_tag_notes(topic: Topic, films: pd.DataFrame, n_tagged: int) -> tuple[str, ...]:
    """Under a topic's name: its film tag and works; and the works its peak rests on, which set the scale of
    the whole line."""
    if topic.tag == NA:
        return ("no film tag",)
    tag = f"film tag “{topic.tag.replace('_', ' ')}”, {n_tagged} works"
    if not n_tagged:
        return (tag,)
    peak = films.sort_values("of_peak", ascending=False, kind="stable").iloc[0]
    return (tag, f"film peak: {peak['n_works']} of {peak['n_period']} works")


def _format_row(topic: Topic, rows: pd.DataFrame, y0: float) -> list[str]:
    """A topic's label and its lines."""
    base = y0 + ROW
    films = rows[rows["line"] == Line.FILMS.value]
    n_tagged = int(films["n_works"].sum())
    parts: list[str] = [
        f"<text x='{LEFT - 14}' y='{y0 + 40}' font-size='14' font-weight='600' text-anchor='end' fill='{INK}'>{topic.name}</text>",
        *(
            f"<text x='{LEFT - 14}' y='{y0 + 57 + 15 * i}' font-size='11' text-anchor='end' fill='{MUTED}'>{note}</text>"
            for i, note in enumerate(_make_tag_notes(topic, films, n_tagged))
        ),
        f"<line x1='{LEFT}' x2='{LEFT + PLOT}' y1='{base}' y2='{base}' stroke='#b8b8b8'/>",
    ]
    for line in Line:
        of_line = rows[rows["line"] == line.value]
        if of_line.empty:
            continue
        few = line is Line.FILMS and n_tagged < FEW_TAGGED
        parts += _format_line(topic.name, line, of_line, base, " stroke-dasharray='5 4'" if few else "")
    return parts


def _format_small_periods(table: pd.DataFrame) -> str:
    """The film periods drawn hollow, with their works."""
    films = table[table["line"] == Line.FILMS.value].drop_duplicates("period")
    small = [
        f"{period} ({n_period})"
        for period, n_period in zip(films["period"], films["n_period"], strict=True)
        if n_period < themes_over_time.SMALL_PERIOD
    ]
    return ", ".join(small) if small else "none"


def format_chart_svg(table: pd.DataFrame) -> str:
    """The chart: a row per topic, on one time axis."""
    bottom = TOP + len(TOPICS) * (ROW + GAP) - GAP
    width, height = LEFT + PLOT + RIGHT, bottom + 50
    notes = (
        (
            "Five-year periods; each line is scaled to its own highest period, so compare when, not how much. "
            "Books: Google Ngram. Films: share of our works with the tag."
        ),
        (
            f"Hollow film points: periods of fewer than {themes_over_time.SMALL_PERIOD} works: "
            f"{_format_small_periods(table)}. Dashed: fewer than {FEW_TAGGED} works with the tag in all."
        ),
    )
    parts = [
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' viewBox='0 0 {width} {height}' {FONT}>",
        f"<rect width='{width}' height='{height}' fill='#ffffff'/>",
        f"<text x='20' y='32' font-size='19' font-weight='600' fill='{INK}'>Does fiction anticipate, follow or ignore?</text>",
        *(
            f"<text x='20' y='{53 + 17 * i}' font-size='12.5' fill='{MUTED}'>{note}</text>"
            for i, note in enumerate(notes)
        ),
    ]
    for i, line in enumerate(Line):
        x = 20 + 140 * i
        parts.append(
            f"<line x1='{x}' x2='{x + 24}' y1='91' y2='91' stroke='{COLOURS[line]}' stroke-width='2.5'/>"
            f"<text x='{x + 30}' y='95' font-size='12.5' fill='{INK}'>{line.value}</text>"
        )
    for year in range(FIRST_YEAR, FIRST_YEAR + AXIS_YEARS, 10):
        x = f"{_calc_x(year):.1f}"
        parts.append(f"<line x1='{x}' x2='{x}' y1='{TOP}' y2='{bottom}' stroke='#e8e8e8'/>")
        parts += [
            f"<text x='{x}' y='{y}' font-size='11.5' text-anchor='middle' fill='#6b6b6b'>{year}</text>"
            for y in (TOP - 10, bottom + 18)
        ]
    for i, topic in enumerate(TOPICS):
        parts += _format_row(topic, table[table["topic"] == topic.name], TOP + i * (ROW + GAP))
    return "\n".join([*parts, "</svg>"]) + "\n"


# ---- writing ----


def format_readme(*, shares: pd.DataFrame, n_entries: int, left_out: dict[str, int], n_works: int) -> str:
    """The README of the analysis folder."""
    words = shares.drop_duplicates(["topic", "corpus", "word"])
    absent = [
        f"{word} ({topic}, {corpus})"
        for topic, corpus, word, found in zip(
            words["topic"], words["corpus"], words["word"], words["found"], strict=True
        )
        if found == "no"
    ]
    lines = [
        "# Topics of genetics in books and in films",
        "",
        "Written by `code/analysis/topics_books_films.py`; do not edit. Its inputs are `../inputs/ngram.csv` (Google",
        "Ngram, collected by `code/collect_ngram.py`) and `../inputs/population.csv`, a snapshot of every entry.",
        "",
        "- Promoted from the exploration `runs/explore/public_interest/` as it was: the topics, their words, their film",
        "  tags, the periods and the scaling are those of the plot approved there (the curator, 2026-12-23). The",
        "  threshold of the dashed lines is guessed, not measured.",
        "- Each line is scaled to its own highest period: the chart says when a topic was talked about, not how much.",
        "- Books: the topic's words summed within each year, then the median year of every five (of the last three,",
        "  2020-22: the corpora end in 2022), per million words; a median, because single years of Ngram hold glitches.",
        "  The US books are all books, technical ones too; the fiction corpus is all English, not only US, and has some criticism.",
        "- The words differ between the corpora, because novels do not use the debate's phrases, so part of a lead of",
        "  fiction can come from the choice of words.",
        (
            f"- Films and series: {n_works} works from {n_entries} entries in scope, the draws' scope\n  "
            f"(left out: {left_out[themes_over_time.OUT_DOCUMENTARY]} documentaries, "
            f"{left_out[themes_over_time.OUT_MENTION]} with genetics only mentioned, "
            f"{left_out[themes_over_time.OUT_NO_GROUP]} in no group of the site),"
        ),
        "  counted as in `../themes/`: a series and its episodes are one work, dated by the earliest. A share is of our",
        "  works of the period, not of all fiction. A work with several tags counts under each of its topics, so the",
        "  shares do not add up.",
        "- Film periods: before 1960 and the 1960s, merged as the works are few, then five years; 2020 on is one. A",
        "  period sits at its middle, but `before 1960` at the median year of its works, which go back to the 1910s.",
        "- Tags are AI-assigned, none reviewed by the curator, and fit some topics loosely: “donor conception” is not",
        "  IVF, “gmo” includes engineered animals, “bioweapon” any pathogen or creature used as a weapon. The",
        "  recombinant DNA debate has no tag.",
        "- Early film points rest on few works, and so do some peaks, which set the scale of their whole line: the chart",
        "  gives each peak's works beside its topic.",
        "- Words with no series in Google (counted as 0): " + ("; ".join(absent) if absent else "none") + ".",
        "- `topics_by_period.csv`: one row per topic, line and period. Plain counts.",
        "",
        "## The words",
        "",
        "| topic | US books | fiction books | film tag |",
        "|---|---|---|---|",
    ]
    for topic in TOPICS:
        cells = [
            ", ".join(words[(words["topic"] == topic.name) & (words["corpus"] == corpus)]["word"])
            for corpus in CORPORA
        ]
        lines.append(f"| {topic.name} | {cells[0]} | {cells[1]} | {topic.tag} |")
    return "\n".join(lines) + "\n"


def _sort_lines(lines: pd.DataFrame) -> pd.DataFrame:
    """By topic, line and time, in the order of the chart."""
    topics = {topic.name: i for i, topic in enumerate(TOPICS)}
    kinds = {line.value: i for i, line in enumerate(Line)}
    keyed = lines.assign(_topic=lines["topic"].map(topics), _line=lines["line"].map(kinds))
    return keyed.sort_values(["_topic", "_line", "x"], kind="stable").drop(columns=["_topic", "_line"])


def run(*, shares: Path, population: Path, out: Path) -> None:
    """Read the two inputs, make the lines, write the chart, the table and the README."""
    words = read_shares(shares)
    in_scope, left_out = themes_over_time.select_in_scope(themes_over_time.read_population(population))
    if in_scope.empty:
        msg = f"{population}: no entry in scope"
        raise ValueError(msg)
    works = themes_over_time.make_works(in_scope)
    lines = pd.concat([make_book_lines(words), make_film_lines(works)], ignore_index=True)
    table = calc_share_of_peak(_sort_lines(lines))
    out.mkdir(parents=True, exist_ok=True)
    (out / "topics_books_films.svg").write_text(format_chart_svg(table), encoding="utf-8")
    table.assign(
        x=table["x"].map("{:.1f}".format),
        value=table["value"].map("{:.5f}".format),
        of_peak=table["of_peak"].map("{:.3f}".format),
    ).to_csv(out / "topics_by_period.csv", index=False, lineterminator="\n")
    (out / "README.md").write_text(
        format_readme(shares=words, n_entries=len(in_scope), left_out=left_out, n_works=len(works)),
        encoding="utf-8",
    )
    print(f"topics in books and films: {len(TOPICS)} topics, {len(works)} works; out of scope: {left_out}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.add_argument("--population", type=Path, required=True)
    parser.add_argument("--shares", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(shares=args.shares, population=args.population, out=args.out)


if __name__ == "__main__":
    main()
