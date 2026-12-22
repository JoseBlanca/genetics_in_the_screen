"""Which good the stories side with: one line per moral tension, its two goods at the ends, a dot at the
share of the storylines that take a side which take the right-hand good.

The tensions are the conflicts entries MT-* and WK (conflicts sheet, §5). Pole 1, at the left, is always
the good that limits or is owed; pole 2 at the right. `answer` is the side the work endorses, not who wins
(sheet C7). Unit: the storyline-tension pair (the curator, 2026-12-22), over the storylines of
`storyline_portrayal.make_storylines`, rated for portrayal or not (the curator, 2026-12-22: whether a story
takes a side does not hang on its rating); the storylines of works whose conflicts were never coded
(`what_makes_us` `not_coded` in works.csv, as in `nature_by_period`) are left out and counted. A
storyline that stages a tension in several entries (several conflicts, sheet P9) counts once: with their
answer when all agree, as `differs` when they do not. Central and secondary entries alike. Not ranked:
compromise, open, tragic and differs; they do not move the dot and are counted beside it. Whisker: the 95%
Wilson interval of the share (statsmodels), kept by the curator on seeing it (2026-12-22). No row is drawn
faded (the curator, 2026-12-22). Plain counts, not weighted by the draws.

Reads `works.csv`, `units.csv` and `conflicts.csv` of the codings tables. Writes:
- `tension_sides.svg`: the lines and dots;
- `tension_counts.csv`: per tension, the storylines by answer, the share of pole 2 and its interval;
- `tension_storylines.csv`: each storyline-tension pair and its answer, sorted by work, unit and code;
- `README.md`.

Run: uv run code/analysis/tension_sides.py --codings DIR --out DIR
"""

import argparse
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import pandas as pd
from statsmodels.stats.proportion import proportion_confint

import storyline_portrayal

NA = "not_applicable"
NOT_RATED = "not_rated"
NOT_CODED = "not_coded"  # works.csv what_makes_us: a work not rated whose conflicts were never coded
POLE_1, POLE_2 = "pole_1", "pole_2"
DIFFERS = "differs"  # a storyline whose entries of one tension answer it in different ways
UNRANKED = ("compromise", "open", "tragic", DIFFERS)  # in the order of the table's columns
# `no_ending` is a value of the sheet that no tension has yet; where it goes is the curator's to decide.
ANSWERS = frozenset({POLE_1, POLE_2, "compromise", "open", "tragic"})
CONFIDENCE = 0.95  # the interval the curator saw and kept (2026-12-22)
KEY = ("imdb_id", "unit")
PAIR_COLUMNS = ("imdb_id", "unit", "code", "answer")


@dataclass(frozen=True, slots=True, kw_only=True)
class Tension:
    """A tension of the conflicts sheet (§5), in plain words: its name, its pole 1 and its pole 2."""

    code: str
    title: str
    pole_1: str
    pole_2: str


# Names in plain words, by the session from the sheet's table; seen by the curator (2026-12-22).
TENSIONS: frozendict[str, Tension] = frozendict(
    (tension.code, tension)
    for tension in (
        Tension(
            code="MT-A1",
            title="The natural order against the creation",
            pole_1="the order of things",
            pole_2="what the making brings",
        ),
        Tension(
            code="MT-A2", title="The veiled against the known", pole_1="leaving it unknown", pole_2="knowing"
        ),
        Tension(
            code="MT-B1", title="My own against others", pole_1="outsiders", pole_2="my family or people"
        ),
        Tension(code="MT-B2", title="One against another", pole_1="one person", pole_2="another"),
        Tension(code="MT-B3", title="The one against the many", pole_1="the one", pole_2="the many"),
        Tension(code="MT-C1", title="Dignity against use", pole_1="the being's dignity", pole_2="its use"),
        Tension(code="MT-D1", title="Others against me", pole_1="others", pole_2="me"),
        Tension(
            code="MT-D2", title="Protection against freedom", pole_1="being kept safe", pole_2="being free"
        ),
        Tension(code="MT-D3", title="My family against me", pole_1="my family", pole_2="me"),
        Tension(
            code="MT-D4", title="Tradition against freedom", pole_1="tradition", pole_2="living otherwise"
        ),
        Tension(code="MT-E3", title="Punishment against mercy", pole_1="punishment", pole_2="mercy"),
        Tension(
            code="WK", title="Two ways of knowing", pole_1="the established way", pole_2="the challenger's"
        ),
    )
)


# ---- reading ----


def read_tensions(path: Path) -> pd.DataFrame:
    """The tension entries of conflicts.csv (MT-* and WK), each code and answer checked."""
    conflicts = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in PAIR_COLUMNS if column not in conflicts.columns]
    if missing:
        msg = f"{path}: missing columns {missing}"
        raise ValueError(msg)
    conflicts = conflicts[list(PAIR_COLUMNS)]
    tensions = conflicts[conflicts["code"].str.startswith("MT-") | (conflicts["code"] == "WK")]
    for row in tensions.itertuples(index=False):
        if row.code not in TENSIONS:
            msg = f"{path}: {row.imdb_id}, {row.unit}: code {row.code!r} is not a tension of the sheet"
            raise ValueError(msg)
        if row.answer not in ANSWERS:
            msg = f"{path}: {row.imdb_id}, {row.unit}, {row.code}: answer {row.answer!r} not in {sorted(ANSWERS)}"
            raise ValueError(msg)
    return tensions


def _read_not_coded(path: Path) -> frozenset[str]:
    """The works of works.csv whose conflicts were never coded."""
    works = pd.read_csv(path, dtype=str, keep_default_na=False)
    if "what_makes_us" not in works.columns:
        msg = f"{path}: missing columns ['what_makes_us']"
        raise ValueError(msg)
    return frozenset(works.loc[works["what_makes_us"] == NOT_CODED, "imdb_id"])


def make_storylines(codings: Path) -> tuple[pd.DataFrame, int]:
    """The storylines (imdb_id, unit, portrayal), rated or not, whose conflicts were coded, from the checked
    works and units tables; and the number of storylines left out because their conflicts never were."""
    storylines = storyline_portrayal.make_storylines(
        storyline_portrayal.read_works(codings / "works.csv"),
        storyline_portrayal.read_units(codings / "units.csv"),
    )
    not_coded = storylines["imdb_id"].isin(_read_not_coded(codings / "works.csv"))
    return storylines[~not_coded].reset_index(drop=True), int(not_coded.sum())


# ---- counting ----


def make_pairs(tensions: pd.DataFrame, storylines: pd.DataFrame) -> pd.DataFrame:
    """One row per storyline and tension it stages, with its answer (`differs` when its entries disagree),
    sorted by work, unit and code. An entry of what is not one of the storylines is an error."""
    joined = tensions.merge(storylines, on=list(KEY), how="left", validate="many_to_one", indicator=True)
    unmatched = joined[joined["_merge"] != "both"]
    if not unmatched.empty:
        where = sorted(set(zip(unmatched["imdb_id"], unmatched["unit"], strict=True)))
        msg = f"tension entries of what is not a storyline with coded conflicts: {where}"
        raise ValueError(msg)
    pairs = (
        joined.groupby([*KEY, "code"], sort=True)["answer"]
        .agg(lambda answers: answers.iloc[0] if answers.nunique() == 1 else DIFFERS)
        .reset_index()
    )
    return pairs[list(PAIR_COLUMNS)]


def count_not_rated(pairs: pd.DataFrame, storylines: pd.DataFrame) -> int:
    """The storylines that stage a tension and are not rated for portrayal."""
    staging = pairs[list(KEY)].drop_duplicates().merge(storylines, on=list(KEY), validate="one_to_one")
    return int((staging["portrayal"] == NOT_RATED).sum())


def calc_interval(n_pole_2: int, n_sided: int) -> tuple[float, float]:
    """The Wilson interval of the share of pole 2."""
    low, high = proportion_confint(n_pole_2, n_sided, alpha=1 - CONFIDENCE, method="wilson")
    return float(low), float(high)


def _count_tension(code: str, answers: pd.Series) -> dict[str, str | int]:
    n_by_answer = {answer: int((answers == answer).sum()) for answer in (POLE_1, POLE_2, *UNRANKED)}
    n_sided = n_by_answer[POLE_1] + n_by_answer[POLE_2]
    if n_sided:
        low, high = calc_interval(n_by_answer[POLE_2], n_sided)
        share, low_text, high_text = f"{n_by_answer[POLE_2] / n_sided:.3f}", f"{low:.3f}", f"{high:.3f}"
    else:
        share, low_text, high_text = NA, NA, NA
    return {
        "code": code,
        "n_pole_1": n_by_answer[POLE_1],
        "n_pole_2": n_by_answer[POLE_2],
        "n_sided": n_sided,
        **{f"n_{answer}": n_by_answer[answer] for answer in UNRANKED},
        "n_unranked": sum(n_by_answer[answer] for answer in UNRANKED),
        "n_storylines": len(answers),
        "share_pole_2": share,
        "low": low_text,
        "high": high_text,
    }


def count_sides(pairs: pd.DataFrame) -> pd.DataFrame:
    """One row per tension staged: the storylines by answer, the share of pole 2 among those that take a
    side and its interval, three decimals (`not_applicable` when none does). Sorted by storylines that take
    a side, then by all storylines, then by code."""
    table = pd.DataFrame(
        [_count_tension(str(code), of_code["answer"]) for code, of_code in pairs.groupby("code", sort=True)]
    )
    return table.sort_values(
        ["n_sided", "n_storylines", "code"], ascending=[False, False, True], ignore_index=True
    )


# ---- drawing ----

FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
WIDTH, TOP, ROW = 980, 130, 52
LINE_LEFT, LINE_RIGHT = 330, 700  # the line from pole 1 (0%) to pole 2 (100%)
COUNTS_X = LINE_RIGHT + 140
MIDPOINT = 0.5  # a tie between the two goods
BLUE, ORANGE, GREY = "#257de0", "#c8511a", "#8a8985"  # pole 1, pole 2, a tie (the nature figure's)
INK, MUTED, FAINT = "#1a1a1a", "#5c5c5c", "#6b6b6b"
INTERVAL = f"{CONFIDENCE:.0%} interval"


def _x(share: float) -> float:
    return LINE_LEFT + share * (LINE_RIGHT - LINE_LEFT)


def _format_grid(height: int) -> list[str]:
    parts = []
    for share in (0, MIDPOINT, 1):
        style = "stroke='#c9c8c4' stroke-dasharray='3 3'" if share == MIDPOINT else "stroke='#ececec'"
        parts.append(
            f"<line x1='{_x(share)}' x2='{_x(share)}' y1='{TOP - 22}' y2='{height - 50}' {style}/>"
            f"<text x='{_x(share)}' y='{TOP - 28}' font-size='11' text-anchor='middle' fill='{FAINT}'>{share:.0%}</text>"
        )
    parts.append(
        f"<text x='{COUNTS_X}' y='{TOP - 42}' font-size='11' fill='{FAINT}'>storylines</text>"
        f"<text x='{COUNTS_X}' y='{TOP - 28}' font-size='11' fill='{FAINT}'>sided · not ranked</text>"
    )
    return parts


def _format_dot(row: pd.Series, tension: Tension, y: int) -> list[str]:
    if row["share_pole_2"] == NA:
        return []
    share, low, high = (float(row[column]) for column in ("share_pole_2", "low", "high"))
    colour = BLUE if share < MIDPOINT else ORANGE if share > MIDPOINT else GREY
    tip = (
        f"{tension.title}: {row['n_pole_1']} side with {tension.pole_1}, {row['n_pole_2']} with {tension.pole_2}, "
        f"{row['n_unranked']} rank neither ({share:.0%} with {tension.pole_2}; {INTERVAL} {low:.0%}-{high:.0%})"
    )
    return [
        (
            f"<g><title>{tip}</title>"
            f"<line x1='{_x(low):.1f}' x2='{_x(high):.1f}' y1='{y + 18}' y2='{y + 18}' stroke='{colour}' "
            "stroke-width='4' stroke-linecap='round' opacity='0.35'/>"
            f"<circle cx='{_x(share):.1f}' cy='{y + 18}' r='7' fill='{colour}' stroke='#ffffff' stroke-width='2'/></g>"
        )
    ]


def _format_row(row: pd.Series, y: int) -> list[str]:
    tension = TENSIONS[row["code"]]
    return [
        (
            f"<text x='20' y='{y + 4}' font-size='13' font-weight='600' fill='{INK}'>{tension.title}</text>"
            f"<text x='{LINE_LEFT - 10}' y='{y + 22}' font-size='11.5' text-anchor='end' fill='{MUTED}'>{tension.pole_1}</text>"
            f"<text x='{LINE_RIGHT + 10}' y='{y + 22}' font-size='11.5' fill='{MUTED}'>{tension.pole_2}</text>"
            f"<line x1='{LINE_LEFT}' x2='{LINE_RIGHT}' y1='{y + 18}' y2='{y + 18}' stroke='#d6d5d1' stroke-width='2'/>"
        ),
        *_format_dot(row, tension, y),
        (
            f"<text x='{COUNTS_X}' y='{y + 22}' font-size='12' fill='{INK}'><tspan font-weight='600'>{row['n_sided']}</tspan>"
            f"<tspan fill='{MUTED}'> · {row['n_unranked']}</tspan></text>"
        ),
    ]


def format_chart_svg(table: pd.DataFrame, *, n_staging: int, n_storylines: int) -> str:
    """The lines, dots, counts and notes."""
    height = TOP + ROW * len(table) + 60
    head = [
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDTH}' height='{height}' viewBox='0 0 {WIDTH} {height}' {FONT}>",
        f"<rect width='{WIDTH}' height='{height}' fill='#ffffff'/>",
        f"<text x='20' y='32' font-size='19' font-weight='600' fill='{INK}'>Which good the stories side with</text>",
        (
            f"<text x='20' y='54' font-size='12' fill='{MUTED}'>Each line runs between a tension's two goods; the dot is the "
            "share of the storylines that take a side which take the right-hand good.</text>"
        ),
        (
            f"<text x='20' y='70' font-size='12' fill='{MUTED}'>Whisker: {INTERVAL} (wide when few storylines take a side). "
            "Left: the good that limits or is owed.</text>"
        ),
    ]
    records = table.to_dict("records")
    rows = [part for i, row in enumerate(records) for part in _format_row(pd.Series(row), TOP + i * ROW)]
    foot = [
        (
            f"<text x='20' y='{height - 26}' font-size='11' fill='{MUTED}'>Not ranked: compromise, left open, tragic, or "
            "answered differently in two conflicts of the same storyline. A storyline counts once under each tension.</text>"
        ),
        (
            f"<text x='20' y='{height - 10}' font-size='11' fill='{MUTED}'>{n_staging} of {n_storylines} storylines stage a "
            "tension, rated for portrayal or not. Central and secondary tensions. Plain counts.</text>"
        ),
    ]
    return "\n".join([*head, *_format_grid(height), *rows, *foot, "</svg>"]) + "\n"


# ---- writing ----


def _plural(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


def format_readme(
    *,
    n_staging: int,
    n_storylines: int,
    n_not_rated: int,
    n_pairs: int,
    n_not_coded: int,
    n_differs: int,
    not_staged: Sequence[str],
) -> str:
    """The README of the analysis folder."""
    not_staged_line = (
        f"Not staged by any storyline: {', '.join(not_staged)}."
        if not_staged
        else ("Every tension of the sheet is staged by some storyline.")
    )
    lines = [
        "# Which good the stories side with",
        "",
        "Written by `code/analysis/tension_sides.py`; do not edit. Inputs: `../inputs/codings/works.csv`, `units.csv`",
        "and `conflicts.csv`; their runs and rules versions are in `../README.md`.",
        "",
        (
            f"- {n_staging} of {n_storylines} storylines stage a moral tension (conflicts MT-* and WK), {n_not_rated} of "
            "them not rated for portrayal (they count: the curator, 2026-12-22), in "
            f"{_plural(n_pairs, 'storyline-tension pair', 'storyline-tension pairs')}: a storyline counts once under each "
            "tension it stages, so the rows add up to more than the storylines. "
            f"{_plural(n_not_coded, 'storyline', 'storylines')} of works whose conflicts were never coded left out."
        ),
        f"- {not_staged_line}",
        "- One line per tension: pole 1, the good that limits or is owed, at the left; pole 2 at the right. The dot is",
        "  the share of the storylines that take a side (the work endorses pole 1 or pole 2, not who wins) which take",
        f"  pole 2; the whisker its {INTERVAL} (Wilson). Compromise, open, tragic and differs are not ranked:",
        "  counted beside the line, they do not move the dot.",
        (
            f"- Of the pairs, {n_differs} {'answers' if n_differs == 1 else 'answer'} a tension in different ways in "
            "different entries (two conflicts of the same storyline) and count as not ranked (`differs`). Central and"
        ),
        "  secondary entries alike.",
        "- The names of the tensions and goods are plain words for the sheet's table (conflicts sheet, §5).",
        "- Plain counts, not weighted by the draws (the curator, 2026-12-22).",
        "- `tension_counts.csv`: one row per tension staged, in the order of the figure (storylines that take a side,",
        "  then all, then code). `tension_storylines.csv`: the pairs behind it, sorted by work, unit and code.",
    ]
    return "\n".join(lines) + "\n"


def run(*, codings: Path, out: Path) -> None:
    """Make the pairs, count the sides, write the figure, the tables and the README."""
    storylines, n_not_coded = make_storylines(codings)
    pairs = make_pairs(read_tensions(codings / "conflicts.csv"), storylines)
    if pairs.empty:
        msg = f"{codings}: no storyline stages a tension"
        raise ValueError(msg)
    table = count_sides(pairs)
    n_staging = len(pairs[list(KEY)].drop_duplicates())
    readme = format_readme(
        n_staging=n_staging,
        n_storylines=len(storylines),
        n_not_rated=count_not_rated(pairs, storylines),
        n_pairs=len(pairs),
        n_not_coded=n_not_coded,
        n_differs=int((pairs["answer"] == DIFFERS).sum()),
        not_staged=sorted(set(TENSIONS) - set(table["code"])),
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "tension_sides.svg").write_text(
        format_chart_svg(table, n_staging=n_staging, n_storylines=len(storylines)), encoding="utf-8"
    )
    table.to_csv(out / "tension_counts.csv", index=False, lineterminator="\n")
    pairs.to_csv(out / "tension_storylines.csv", index=False, lineterminator="\n")
    (out / "README.md").write_text(readme, encoding="utf-8")
    print(
        f"tensions: {n_staging} of {len(storylines)} storylines; {n_not_coded} storylines never coded left out"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(codings=args.codings, out=args.out)


if __name__ == "__main__":
    main()
