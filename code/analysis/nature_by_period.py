"""Nature or not: what the storylines bear out about what made a character who they are, by period.

A 100% stacked bar per period (the curator, 2026-12-22): nature (blue) at the bottom, heredity defeated
(orange tones: force unnamed, by nurture, by chance, by will) at the top, nature and nurture together and
left open (grey) between. Provisional: to be re-evaluated when more works are coded (the curator,
2026-12-22).

Unit: the rated storyline (`storyline_portrayal.make_storylines`), with its `what_makes_us` (works.csv
for a whole work, units.csv for a series coded in units). Only the storylines that stage the question
are in the bars (`what_makes_us` not `none`); the others are counted apart. A storyline's period is its
work's year (a series' storylines take the series' year). Periods: before 1990, 1990-2009, 2010 on
(chosen so each has some 20 storylines that stage the question). Plain counts.

Reads `works.csv` and `units.csv` of the codings tables. Writes:
- `nature_by_period.svg`: the bars;
- `answers_by_period.csv`: per period and answer, the storylines, the period's storylines that stage the
  question, and the share;
- `README.md`.

Run: uv run code/analysis/nature_by_period.py --codings DIR --out DIR
"""

import argparse
from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

import pandas as pd

import storyline_portrayal

NA = "not_applicable"
NOT_RATED = "not_rated"
NONE = "none"  # the storyline does not stage the question
FLAGGED = "flagged"  # a series coded in units: its answers are its units'
PERIODS: tuple[tuple[str, int], ...] = (("before 1990", 0), ("1990-2009", 1990), ("2010 on", 2010))


class Family(StrEnum):
    NATURE = "nature"
    NEITHER = "neither"
    DEFEATED = "defeated"


@dataclass(frozen=True, slots=True, kw_only=True)
class Answer:
    """A value of `what_makes_us` in the stack: its label, family, colour and the ink of its numbers."""

    key: str
    label: str
    family: Family
    colour: str
    ink: str


# From the bottom of the bar (the curator, 2026-12-22: nature blue, heredity defeated in orange tones).
ANSWERS: tuple[Answer, ...] = (
    Answer(key="nature", label="Nature", family=Family.NATURE, colour="#257de0", ink="#ffffff"),
    Answer(
        key="together",
        label="Nature and nurture together",
        family=Family.NEITHER,
        colour="#c9c8c4",
        ink="#1a1a1a",
    ),
    Answer(key="open", label="Left open", family=Family.NEITHER, colour="#e4e3df", ink="#1a1a1a"),
    Answer(
        key="not_nature",
        label="Heredity defeated, force unnamed",
        family=Family.DEFEATED,
        colour="#f9c5a6",
        ink="#1a1a1a",
    ),
    Answer(
        key="nurture",
        label="Heredity defeated by nurture",
        family=Family.DEFEATED,
        colour="#f4955c",
        ink="#1a1a1a",
    ),
    Answer(
        key="luck",
        label="Heredity defeated by chance",
        family=Family.DEFEATED,
        colour="#e0742f",
        ink="#1a1a1a",
    ),
    Answer(
        key="will", label="Heredity defeated by will", family=Family.DEFEATED, colour="#c8511a", ink="#ffffff"
    ),
)
VALUES = frozenset({answer.key for answer in ANSWERS} | {NONE})


# ---- reading ----


def _read_answers(path: Path, key: Sequence[str], allowed: frozenset[str]) -> dict[tuple[str, ...], str]:
    table = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in (*key, "what_makes_us") if column not in table.columns]
    if missing:
        msg = f"{path}: missing columns {missing}"
        raise ValueError(msg)
    answers: dict[tuple[str, ...], str] = {}
    for row in table[[*key, "what_makes_us"]].itertuples(index=False):
        if row.what_makes_us not in allowed:
            msg = f"{path}: {dict(zip(key, row, strict=False))}: what_makes_us {row.what_makes_us!r} not in {sorted(allowed)}"
            raise ValueError(msg)
        answers[tuple(str(value) for value in row[: len(key)])] = str(row.what_makes_us)
    return answers


def _read_years(path: Path) -> dict[str, int]:
    works = pd.read_csv(path, dtype=str, keep_default_na=False)
    years: dict[str, int] = {}
    for imdb_id, year in zip(works["imdb_id"], works["year"], strict=True):
        if not year.isdigit():
            msg = f"{path}: work {imdb_id}: year {year!r} is not a year"
            raise ValueError(msg)
        years[str(imdb_id)] = int(year)
    return years


def get_period(year: int) -> str:
    """The period that contains the year."""
    return [name for name, start in PERIODS if year >= start][-1]


def read_storylines(codings: Path) -> pd.DataFrame:
    """The rated storylines (imdb_id, unit, answer, period), in storyline order. A whole work with no
    answer of its own (`flagged`) is an error."""
    storylines = storyline_portrayal.make_storylines(
        storyline_portrayal.read_works(codings / "works.csv"),
        storyline_portrayal.read_units(codings / "units.csv"),
    )
    rated = storylines[storylines["portrayal"] != NOT_RATED]
    of_works = _read_answers(codings / "works.csv", ("imdb_id",), VALUES | {FLAGGED, NA})
    of_units = _read_answers(codings / "units.csv", ("imdb_id", "unit"), VALUES)
    years = _read_years(codings / "works.csv")
    rows = []
    for imdb_id, unit in zip(rated["imdb_id"], rated["unit"], strict=True):
        answer = of_works[(imdb_id,)] if unit == NA else of_units[(imdb_id, unit)]
        if answer not in VALUES:
            msg = f"{codings / 'works.csv'}: work {imdb_id}: a rated storyline with what_makes_us {answer!r}"
            raise ValueError(msg)
        rows.append((imdb_id, unit, answer, get_period(years[imdb_id])))
    return pd.DataFrame(rows, columns=["imdb_id", "unit", "answer", "period"])


# ---- counting ----


def count_answers(storylines: pd.DataFrame) -> pd.DataFrame:
    """One row per period and answer, in that order: the storylines with the answer, the period's
    storylines that stage the question, and the share (three decimals; not_applicable when none does)."""
    staged = storylines[storylines["answer"] != NONE]
    rows = []
    for period, _ in PERIODS:
        in_period = staged[staged["period"] == period]
        for answer in ANSWERS:
            n = int((in_period["answer"] == answer.key).sum())
            share = f"{n / len(in_period):.3f}" if len(in_period) else NA
            rows.append(
                {
                    "period": period,
                    "answer": answer.key,
                    "n_storylines": n,
                    "n_staged": len(in_period),
                    "share": share,
                }
            )
    return pd.DataFrame(rows)


# ---- drawing ----

FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
WIDTH, HEIGHT, LEFT, TOP, PLOT, BAR, PLOT_RIGHT = 940, 560, 80, 110, 360, 120, 520
LABEL_MIN = 16  # pixels: a segment lower than this has no number written in it


def _format_bars(table: pd.DataFrame) -> list[str]:
    gap = (PLOT_RIGHT - LEFT - len(PERIODS) * BAR) / (len(PERIODS) - 1)
    parts = []
    for share in (0, 0.25, 0.5, 0.75, 1):
        y = TOP + PLOT - share * PLOT
        parts.append(
            f"<line x1='{LEFT - 6}' x2='{PLOT_RIGHT + 6}' y1='{y:.1f}' y2='{y:.1f}' stroke='#ececec'/>"
            f"<text x='{LEFT - 12}' y='{y + 4:.1f}' font-size='11' text-anchor='end' fill='#6b6b6b'>{share:.0%}</text>"
        )
    for j, (period, _) in enumerate(PERIODS):
        x = LEFT + j * (BAR + gap)
        rows = table[table["period"] == period].set_index("answer")
        total = int(rows["n_staged"].iloc[0])
        y = TOP + PLOT
        for answer in ANSWERS:
            n = int(str(rows.loc[answer.key, "n_storylines"]))
            if not n:
                continue
            height = n / total * PLOT
            y -= height
            parts.append(
                f"<g><title>{period}: {answer.label}, {n} of {total} storylines ({n / total:.0%})</title>"
                f"<rect x='{x:.1f}' y='{y + 1:.1f}' width='{BAR}' height='{max(height - 2, 1):.1f}' fill='{answer.colour}'/></g>"
            )
            if height >= LABEL_MIN:
                parts.append(
                    f"<text x='{x + BAR / 2:.1f}' y='{y + height / 2 + 4:.1f}' font-size='11.5' text-anchor='middle' "
                    f"fill='{answer.ink}'>{n} ({n / total:.0%})</text>"
                )
        parts.append(
            f"<text x='{x + BAR / 2:.1f}' y='{TOP + PLOT + 20}' font-size='12.5' text-anchor='middle' fill='#1a1a1a'>{period}</text>"
            f"<text x='{x + BAR / 2:.1f}' y='{TOP + PLOT + 36}' font-size='11' text-anchor='middle' fill='#6b6b6b'>{total} storylines</text>"
        )
    return parts


def _format_legend() -> list[str]:
    parts: list[str] = []
    x, y = PLOT_RIGHT + 40, TOP + 10
    for answer in reversed(ANSWERS):  # top to bottom, as the stack reads
        parts.append(
            f"<rect x='{x}' y='{y - 11}' width='14' height='14' rx='2' fill='{answer.colour}'/>"
            f"<text x='{x + 22}' y='{y}' font-size='12.5' fill='#1a1a1a'>{answer.label}</text>"
        )
        y += 26
    parts.append(
        f"<text x='{x}' y='{y + 10}' font-size='11' fill='#5c5c5c'>Orange: heredity defeated. Blue: nature.</text>"
    )
    return parts


def format_chart_svg(table: pd.DataFrame, n_staged: int, n_rated: int) -> str:
    """The stacked bars, their legend and notes."""
    head = [
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDTH}' height='{HEIGHT}' viewBox='0 0 {WIDTH} {HEIGHT}' {FONT}>",
        f"<rect width='{WIDTH}' height='{HEIGHT}' fill='#ffffff'/>",
        "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Nature or not: what the stories bear out</text>",
        (
            f"<text x='20' y='54' font-size='12' fill='#5c5c5c'>Storylines that deal with what made a character who they are "
            f"and take a stance: {n_staged} of {n_rated} rated.</text>"
        ),
        (
            "<text x='20' y='70' font-size='12' fill='#5c5c5c'>Share of each period's storylines; the number in a segment is its "
            "storylines. Plain counts. Provisional: few storylines per period.</text>"
        ),
    ]
    foot = [
        (
            f"<text x='20' y='{HEIGHT - 14}' font-size='11' fill='#5c5c5c'>A storyline's period is its work's year "
            "(a series' storylines take the series' year).</text>"
        )
    ]
    return "\n".join([*head, *_format_bars(table), *_format_legend(), *foot, "</svg>"]) + "\n"


# ---- writing ----


def format_readme(*, n_staged: int, n_rated: int) -> str:
    """The README of the analysis folder."""
    lines = [
        "# Nature or not: what the stories bear out, by period",
        "",
        "Written by `code/analysis/nature_by_period.py`; do not edit. Inputs: `../inputs/codings/works.csv` and",
        "`units.csv`.",
        "",
        f"- {n_staged} of {n_rated} rated storylines stage the question (deal with what made a character who they",
        "  are and take a stance, AC-H1 as restated by the curator on 2026-12-22); the others are left out of the bars.",
        "- The bars: nature at the bottom, heredity defeated (force unnamed, by nurture, by chance, by will) on top,",
        "  together and left open between (the curator, 2026-12-22).",
        "- Periods: before 1990, 1990-2009, 2010 on; a storyline's period is its work's year.",
        "- Provisional, with some 20 to 35 storylines per period: to be re-evaluated when more works are coded (the",
        "  curator, 2026-12-22). Plain counts, not weighted by the draws.",
        "- `answers_by_period.csv`: one row per period and answer, in the order of the stack.",
    ]
    return "\n".join(lines) + "\n"


def run(*, codings: Path, out: Path) -> None:
    """Read the storylines, count the answers by period, write the bars, the table and the README."""
    storylines = read_storylines(codings)
    table = count_answers(storylines)
    n_staged, n_rated = int((storylines["answer"] != NONE).sum()), len(storylines)
    if not n_staged:
        msg = f"{codings}: no rated storyline stages the question"
        raise ValueError(msg)
    out.mkdir(parents=True, exist_ok=True)
    (out / "nature_by_period.svg").write_text(format_chart_svg(table, n_staged, n_rated), encoding="utf-8")
    table.to_csv(out / "answers_by_period.csv", index=False, lineterminator="\n")
    (out / "README.md").write_text(format_readme(n_staged=n_staged, n_rated=n_rated), encoding="utf-8")
    print(f"nature by period: {n_staged} of {n_rated} rated storylines stage the question")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(codings=args.codings, out=args.out)


if __name__ == "__main__":
    main()
