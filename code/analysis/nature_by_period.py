"""Nature or not: what the storylines bear out about what made a character who they are, by period.

A 100% stacked bar per period (the curator, 2026-12-22): nature (blue) at the bottom, heredity defeated
(orange tones: force unnamed, by nurture, by chance, by will) at the top, nature and nurture together and
left open (grey) between. "Heredity defeated" assumes heredity is one of the forces in contest, true of
every entry so far (a story of chance against will would break it). Provisional: to be re-evaluated when
more works are coded (the curator, 2026-12-22).

Unit: the storyline (`storyline_portrayal.make_storylines`), with its `what_makes_us` (works.csv for a
whole work, units.csv for a series coded in units). The nature-nurture works not rated for portrayal
count too (the curator, 2026-12-22); those never coded (`not_coded`) are left out and counted, and so
are the storylines that do not deal with the question (`none`). A storyline's period: its work's year, or
for a unit of a series its earliest episode's year (`storyline_years.csv`; the curator, 2026-12-22).
Periods: before 1990, 1990-2009, 2010 on (chosen by the session so each has some 20 storylines that deal
with the question). Plain counts.

Reads `works.csv`, `units.csv` and `storyline_years.csv` of the codings tables. Writes:
- `nature_by_period.svg`: the bars;
- `answers_by_period.csv`: per period and answer, the storylines, the period's storylines that deal with
  the question, and the share;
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
NONE = "none"  # the storyline does not deal with the question
NOT_CODED = "not_coded"  # a work not rated whose conflicts were never coded
FLAGGED = "flagged"  # a series coded in units: its answers are its units'
LEFT_OUT = (NONE, NOT_CODED)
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
ANSWER_KEYS = frozenset(answer.key for answer in ANSWERS)


# ---- reading ----


def _read_table(path: Path, columns: Sequence[str], key: Sequence[str]) -> pd.DataFrame:
    """A codings table with its columns, every cell a string; one row per key."""
    table = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in columns if column not in table.columns]
    if missing:
        msg = f"{path}: missing columns {missing}"
        raise ValueError(msg)
    table = table[list(columns)]
    twice = table[table.duplicated(list(key))]
    if not twice.empty:
        msg = f"{path}: listed twice: {twice[list(key)].to_numpy().tolist()}"
        raise ValueError(msg)
    return table


def _check_answers(table: pd.DataFrame, key: Sequence[str], allowed: frozenset[str], path: Path) -> None:
    for row in table.itertuples(index=False):
        if row.what_makes_us not in allowed:
            where = ", ".join(str(getattr(row, column)) for column in key)
            msg = f"{path}: {where}: what_makes_us {row.what_makes_us!r} not in {sorted(allowed)}"
            raise ValueError(msg)


def _check_years(table: pd.DataFrame, key: Sequence[str], path: Path) -> None:
    for row in table.itertuples(index=False):
        if not str(row.year).isdigit():
            where = ", ".join(str(getattr(row, column)) for column in key)
            msg = f"{path}: {where}: year {row.year!r} is not a year"
            raise ValueError(msg)


def get_period(year: int) -> str:
    """The period that contains the year."""
    return [name for name, start in PERIODS if year >= start][-1]


def make_storylines(codings: Path) -> pd.DataFrame:
    """Every storyline (imdb_id, unit, answer, period), in storyline order: rated or not, with its answer
    (`none` and `not_coded` included, to be counted apart) and its period."""
    works_path, units_path, years_path = (
        codings / "works.csv",
        codings / "units.csv",
        codings / "storyline_years.csv",
    )
    works = _read_table(
        works_path, ("imdb_id", "year", "track", "overall_portrayal", "what_makes_us"), ("imdb_id",)
    )
    units = _read_table(
        units_path, ("imdb_id", "unit", "kind", "overall_portrayal", "what_makes_us"), ("imdb_id", "unit")
    )
    unit_years = _read_table(years_path, ("imdb_id", "unit", "year"), ("imdb_id", "unit"))
    _check_answers(works, ("imdb_id",), ANSWER_KEYS | {NONE, NOT_CODED, FLAGGED}, works_path)
    _check_answers(units, ("imdb_id", "unit"), ANSWER_KEYS | {NONE}, units_path)
    _check_years(works, ("imdb_id",), works_path)
    _check_years(unit_years, ("imdb_id", "unit"), years_path)
    storylines = storyline_portrayal.make_storylines(
        works[["imdb_id", "overall_portrayal"]], units[["imdb_id", "unit", "overall_portrayal"]]
    )
    of_work = dict(zip(works["imdb_id"], works["what_makes_us"], strict=True))
    year_of_work = {i: int(y) for i, y in zip(works["imdb_id"], works["year"], strict=True)}
    of_unit = {
        (i, u): a for i, u, a in zip(units["imdb_id"], units["unit"], units["what_makes_us"], strict=True)
    }
    year_of_unit = {
        (i, u): int(y)
        for i, u, y in zip(unit_years["imdb_id"], unit_years["unit"], unit_years["year"], strict=True)
    }
    in_units = set(units["imdb_id"])
    rows = []
    for imdb_id, unit in zip(storylines["imdb_id"], storylines["unit"], strict=True):
        if unit == NA:
            answer, year = of_work[imdb_id], year_of_work[imdb_id]
            if answer == FLAGGED:
                msg = f"{works_path}: {imdb_id}: a storyline with what_makes_us {FLAGGED!r} and no units"
                raise ValueError(msg)
        else:
            if of_work[imdb_id] != FLAGGED:
                msg = f"{works_path}: {imdb_id}: has units but what_makes_us {of_work[imdb_id]!r}, not {FLAGGED!r}"
                raise ValueError(msg)
            if (imdb_id, unit) not in year_of_unit:
                msg = f"{years_path}: no year for {imdb_id}, {unit}"
                raise ValueError(msg)
            answer, year = of_unit[(imdb_id, unit)], year_of_unit[(imdb_id, unit)]
        rows.append((imdb_id, unit, answer, get_period(year)))
    assert in_units <= set(storylines["imdb_id"])  # make_storylines keeps every unit's work
    return pd.DataFrame(rows, columns=["imdb_id", "unit", "answer", "period"])


def count_left_out(storylines: pd.DataFrame) -> dict[str, int]:
    """The storylines left out of the bars, by reason."""
    return {reason: int((storylines["answer"] == reason).sum()) for reason in LEFT_OUT}


# ---- counting ----


def count_answers(storylines: pd.DataFrame) -> pd.DataFrame:
    """One row per period and answer, in that order: the storylines with the answer, the period's
    storylines that deal with the question, and the share (three decimals; not_applicable when none does)."""
    staged = storylines[~storylines["answer"].isin(LEFT_OUT)]
    rows = []
    for period, _ in PERIODS:
        in_period = staged[staged["period"] == period]
        for answer in ANSWERS:
            n_answer = int((in_period["answer"] == answer.key).sum())
            share = f"{n_answer / len(in_period):.3f}" if len(in_period) else NA
            rows.append(
                {
                    "period": period,
                    "answer": answer.key,
                    "n_storylines": n_answer,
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
            n_answer = int(str(rows.loc[answer.key, "n_storylines"]))
            if not n_answer:
                continue
            height = n_answer / total * PLOT
            y -= height
            parts.append(
                f"<g><title>{period}: {answer.label}, {n_answer} of {total} storylines ({n_answer / total:.0%})</title>"
                f"<rect x='{x:.1f}' y='{y + 1:.1f}' width='{BAR}' height='{max(height - 2, 1):.1f}' fill='{answer.colour}'/></g>"
            )
            if height >= LABEL_MIN:
                parts.append(
                    f"<text x='{x + BAR / 2:.1f}' y='{y + height / 2 + 4:.1f}' font-size='11.5' text-anchor='middle' "
                    f"fill='{answer.ink}'>{n_answer} ({n_answer / total:.0%})</text>"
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


def format_chart_svg(table: pd.DataFrame, *, n_staged: int, n_storylines: int) -> str:
    """The stacked bars, their legend and notes."""
    head = [
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDTH}' height='{HEIGHT}' viewBox='0 0 {WIDTH} {HEIGHT}' {FONT}>",
        f"<rect width='{WIDTH}' height='{HEIGHT}' fill='#ffffff'/>",
        "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Nature or not: what the stories bear out</text>",
        (
            f"<text x='20' y='54' font-size='12' fill='#5c5c5c'>Storylines that deal with what made a character who they are: "
            f"{n_staged} of {n_storylines} storylines.</text>"
        ),
        (
            "<text x='20' y='70' font-size='12' fill='#5c5c5c'>Share of each period's storylines; the number in a segment is its "
            "storylines. Plain counts. Provisional: few storylines per period.</text>"
        ),
    ]
    foot = [
        (
            f"<text x='20' y='{HEIGHT - 14}' font-size='11' fill='#5c5c5c'>A storyline's period: its work's year, or for a "
            "series' storyline its earliest episode's.</text>"
        )
    ]
    return "\n".join([*head, *_format_bars(table), *_format_legend(), *foot, "</svg>"]) + "\n"


# ---- writing ----


def format_readme(
    *, n_staged: int, n_storylines: int, left_out: dict[str, int], per_period: Sequence[int]
) -> str:
    """The README of the analysis folder."""
    lines = [
        "# Nature or not: what the stories bear out, by period",
        "",
        "Written by `code/analysis/nature_by_period.py`; do not edit. Inputs: `../inputs/codings/works.csv`,",
        "`units.csv` and `storyline_years.csv`; their runs and rules versions are in `../README.md`.",
        "",
        f"- {n_staged} of {n_storylines} storylines deal with the question (what made a character who they are, with a",
        "  stance or left open; AC-H1 as restated by the curator on 2026-12-22).",
        (
            f"- Of the others, {left_out[NONE]} {'does' if left_out[NONE] == 1 else 'do'} not, {left_out[NOT_CODED]} "
            f"{'was' if left_out[NOT_CODED] == 1 else 'were'} never coded (nature-nurture works with tags only)."
        ),
        "- The nature-nurture works not rated for portrayal count, from their AC-H1 entries (the curator, 2026-12-22).",
        "- The bars: nature at the bottom, heredity defeated (force unnamed, by nurture, by chance, by will) on top,",
        '  together and left open between (the curator, 2026-12-22). "Heredity defeated" assumes heredity is one',
        "  of the forces in contest, as in every entry so far.",
        "- Periods: before 1990, 1990-2009, 2010 on, chosen by the session; a storyline's period is its work's year,",
        "  or for a unit of a series its earliest episode's (the curator, 2026-12-22).",
        f"- Provisional, with between {min(per_period)} and {max(per_period)} storylines per period: to be re-evaluated",
        "  when more works are coded (the curator, 2026-12-22). Plain counts, not weighted by the draws.",
        "- `answers_by_period.csv`: one row per period and answer, in the order of the stack.",
    ]
    return "\n".join(lines) + "\n"


def run(*, codings: Path, out: Path) -> None:
    """Make the storylines, count the answers by period, write the bars, the table and the README."""
    storylines = make_storylines(codings)
    table = count_answers(storylines)
    left_out = count_left_out(storylines)
    n_storylines = len(storylines)
    n_staged = n_storylines - sum(left_out.values())
    if not n_staged:
        msg = f"{codings}: no storyline deals with the question"
        raise ValueError(msg)
    per_period = table.drop_duplicates("period")["n_staged"].astype(int).to_list()
    out.mkdir(parents=True, exist_ok=True)
    (out / "nature_by_period.svg").write_text(
        format_chart_svg(table, n_staged=n_staged, n_storylines=n_storylines), encoding="utf-8"
    )
    table.to_csv(out / "answers_by_period.csv", index=False, lineterminator="\n")
    readme = format_readme(
        n_staged=n_staged, n_storylines=n_storylines, left_out=left_out, per_period=per_period
    )
    (out / "README.md").write_text(readme, encoding="utf-8")
    print(
        f"nature by period: {n_staged} of {n_storylines} storylines deal with the question; left out {left_out}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(codings=args.codings, out=args.out)


if __name__ == "__main__":
    main()
