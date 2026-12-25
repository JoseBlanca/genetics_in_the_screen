"""How much the stories favour one good of each moral tension, or stay undecided: a bar centred on the
undecided middle, and a dot at the mean position with its credible interval (the curator, 2026-12-22).

The tensions are the conflicts entries MT-* and WK (conflicts sheet, §5). Pole 1, at the left, is always
the good that limits or is owed; pole 2 at the right. `answer` is the side the work endorses, not who wins
(sheet C7). Unit: the storyline-tension pair (the curator, 2026-12-22), over the storylines of
`storyline_portrayal.make_storylines`, rated for portrayal or not (the curator, 2026-12-22: whether a story
takes a side does not hang on its rating); the storylines of works whose conflicts were never coded
(`what_makes_us` `not_coded` in works.csv, as in `nature_by_period`) are left out and counted. A
storyline that stages a tension in several entries (several conflicts, sheet P9) counts once: with their
answer when all agree, as `differs` when they do not. An entry the story stops before answering
(`no_ending`) is left out, and the pairs with no other entry are counted (the curator, 2026-12-25). Central and secondary entries alike.

The bar: the storylines siding with pole 1 to the left of the centre, the undecided (compromise, open,
tragic and differs, all at the middle: the curator, 2026-12-22) across it, those siding with pole 2 to the
right; every bar is all the storylines of its tension. The dot: the mean position on a scale pole 1 = 0,
undecided = 50, pole 2 = 100, drawn on the bars' axis (where the share for pole 2 minus the share for pole
1 falls). It is the posterior mean under a uniform Dirichlet(1, 1, 1) prior on the three shares (chosen by
the session, 2026-12-22: every split equally likely before the data), so a thin tension is pulled toward
the middle; the whisker is the 95% credible interval, from simulated draws with a fixed seed. The curator chose
this over a distribution of latent positions per storyline, which one answer per storyline cannot measure
(2026-12-22). Rows sorted by storylines. Plain counts, not weighted by the samples of works.

Reads `works.csv`, `units.csv` and `conflicts.csv` of the codings tables. Writes:
- `tension_balance.svg`: the bars and dots;
- `tension_counts.csv`: per tension, the storylines by answer, the observed mean position, the posterior
  mean and its credible interval;
- `tension_storylines.csv`: each storyline-tension pair and its answer, sorted by work, unit and code;
- `README.md`.

Run: uv run code/analysis/tension_sides.py --codings DIR --out DIR
"""

import argparse
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import pandas as pd
from scipy.stats import dirichlet, scoreatpercentile

import storyline_portrayal

NOT_RATED = "not_rated"
NOT_CODED = "not_coded"  # works.csv what_makes_us: a work not rated whose conflicts were never coded
POLE_1, POLE_2 = "pole_1", "pole_2"
DIFFERS = "differs"  # a storyline whose entries of one tension answer it in different ways
UNDECIDED = (
    "compromise",
    "open",
    "tragic",
    DIFFERS,
)  # all at the middle; in the order of the table's columns
# The story stops before answering: not placed on the scale, left out and counted (the curator, 2026-12-25).
NO_ENDING = "no_ending"
ANSWERS = frozenset({POLE_1, POLE_2, "compromise", "open", "tragic", NO_ENDING})
KEY = ("imdb_id", "unit")
PAIR_COLUMNS = ("imdb_id", "unit", "code", "answer")
# The position scale (the curator, 2026-12-22): pole 1 = 0, undecided = 50, pole 2 = 100.
POSITION_UNDECIDED, POSITION_POLE_2 = 50, 100
PRIOR = 1.0  # Dirichlet(1, 1, 1): every split of the three shares equally likely (the session, 2026-12-22)
CREDIBLE = 0.95  # the level of the old figure's interval, kept (the session, 2026-12-22)
SEED = 20261222  # of the simulated posterior draws
DRAWS = 1_000_000  # the interval's ends vary by about 0.03 points (one SD) from one seed to another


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


def select_answered(tensions: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """The entries the story answers, and the number of storyline-tension pairs left out because every entry
    of theirs is `no_ending`."""
    answered = tensions[tensions["answer"] != NO_ENDING]
    pair = [*KEY, "code"]
    n_pairs, n_answered = (len(entries[pair].drop_duplicates()) for entries in (tensions, answered))
    return answered.reset_index(drop=True), n_pairs - n_answered


def count_not_rated(pairs: pd.DataFrame, storylines: pd.DataFrame) -> int:
    """The storylines that stage a tension and are not rated for portrayal."""
    staging = pairs[list(KEY)].drop_duplicates().merge(storylines, on=list(KEY), validate="one_to_one")
    return int((staging["portrayal"] == NOT_RATED).sum())


def calc_position(n_pole_1: int, n_undecided: int, n_pole_2: int, *, seed: int) -> tuple[float, float, float]:
    """The posterior mean of the mean position and its credible interval, under the Dirichlet prior on the
    three shares (pole 1, undecided, pole 2). The mean is exact; the interval's ends are quantiles of draws
    seeded with `seed`, so the same counts and seed always give the same interval."""
    alpha = [n_pole_1 + PRIOR, n_undecided + PRIOR, n_pole_2 + PRIOR]
    mean = (POSITION_UNDECIDED * alpha[1] + POSITION_POLE_2 * alpha[2]) / sum(alpha)
    shares = dirichlet.rvs(alpha, size=DRAWS, random_state=seed)
    positions = POSITION_UNDECIDED * shares[:, 1] + POSITION_POLE_2 * shares[:, 2]
    low = scoreatpercentile(positions, 100 * (1 - CREDIBLE) / 2)
    high = scoreatpercentile(positions, 100 * (1 + CREDIBLE) / 2)
    return float(mean), float(low), float(high)


def make_row(code: str, answers: pd.Series, *, seed: int) -> dict[str, str | int]:
    """The row of a tension: its storylines by answer, the observed mean position, the posterior mean and its
    credible interval. An answer that is neither a pole nor undecided is an error."""
    n_by_answer = {answer: int((answers == answer).sum()) for answer in (POLE_1, POLE_2, *UNDECIDED)}
    n_undecided = sum(n_by_answer[answer] for answer in UNDECIDED)
    if sum(n_by_answer.values()) != len(answers):
        unplaced = sorted(set(answers) - set(n_by_answer))
        msg = f"{code}: answers not placed on the scale: {unplaced}"
        raise ValueError(msg)
    observed = (POSITION_UNDECIDED * n_undecided + POSITION_POLE_2 * n_by_answer[POLE_2]) / len(answers)
    mean, low, high = calc_position(n_by_answer[POLE_1], n_undecided, n_by_answer[POLE_2], seed=seed)
    return {
        "code": code,
        "n_pole_1": n_by_answer[POLE_1],
        "n_undecided": n_undecided,
        "n_pole_2": n_by_answer[POLE_2],
        **{f"n_{answer}": n_by_answer[answer] for answer in UNDECIDED},
        "n_storylines": len(answers),
        "observed_position": f"{observed:.1f}",
        "posterior_mean": f"{mean:.1f}",
        "low": f"{low:.1f}",
        "high": f"{high:.1f}",
    }


def count_sides(pairs: pd.DataFrame, *, seed: int) -> pd.DataFrame:
    """One row per tension staged: the storylines by answer, the observed mean position, its posterior mean
    and credible interval, one decimal. Sorted by storylines, then by code."""
    table = pd.DataFrame(
        [
            make_row(str(code), of_code["answer"], seed=seed)
            for code, of_code in pairs.groupby("code", sort=True)
        ]
    )
    return table.sort_values(["n_storylines", "code"], ascending=[False, True], ignore_index=True)


# ---- drawing ----

FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
WIDTH, TOP, ROW = 1000, 150, 56
CENTRE, HALF = 520, 190  # the centre of the axis, and the length of all of a tension's storylines
COUNTS_X = WIDTH - 30
BAR = 22
BLUE, GREY, ORANGE = "#257de0", "#c9c8c4", "#c8511a"  # pole 1, undecided, pole 2 (the nature figure's)
INK, MUTED, FAINT = "#1a1a1a", "#5c5c5c", "#6b6b6b"
LEGEND = (
    (BLUE, "sides with the left-hand good"),
    (GREY, "undecided: compromise, open, tragic, or both ways"),
    (ORANGE, "sides with the right-hand good"),
)
BAR_TICKS = ((-1, "100%"), (-0.5, "50%"), (0, "0"), (0.5, "50%"), (1, "100%"))  # shares to each side
LEGEND_CHAR = 6.6  # pixels per character of a legend label, guessed for the font at 12px


def _calc_x_of_share(share: float) -> float:
    """A share of a tension's storylines, from -1 (all of them, to the left) to 1 (to the right)."""
    return CENTRE + share * HALF


def _calc_x_of_position(position: float) -> float:
    """A position on the scale, 0 at the left end, 50 at the centre, 100 at the right end."""
    return _calc_x_of_share((position - POSITION_UNDECIDED) / POSITION_UNDECIDED)


def _format_axes(n_rows: int) -> list[str]:
    """The legend; the dot's axis above the rows (positions 0, 50, 100) and the bars' below them (shares of a
    tension's storylines to each side of the centre), labelled apart (the curator, 2026-12-22)."""
    rows_end = TOP + ROW * n_rows
    parts = []
    x = 20.0
    for colour, label in LEGEND:
        parts.append(
            f"<rect x='{x:.1f}' y='{TOP - 72}' width='14' height='14' rx='2' fill='{colour}'/>"
            f"<text x='{x + 20:.1f}' y='{TOP - 61}' font-size='12' fill='{INK}'>{label}</text>"
        )
        x += 20 + LEGEND_CHAR * len(label) + 26
    parts.append(
        f"<text x='{_calc_x_of_share(0):.1f}' y='{TOP - 42}' font-size='11' text-anchor='middle' fill='{FAINT}'>"
        "dot: mean position</text>"
    )
    for position, label in (
        (0, "0: all for the left good"),
        (POSITION_UNDECIDED, "50: undecided"),
        (POSITION_POLE_2, "100: all for the right good"),
    ):
        x = _calc_x_of_position(position)
        style = (
            "stroke='#c9c8c4' stroke-dasharray='3 3'"
            if position == POSITION_UNDECIDED
            else "stroke='#ececec'"
        )
        parts.append(
            f"<line x1='{x}' x2='{x}' y1='{TOP - 22}' y2='{rows_end - 10}' {style}/>"
            f"<text x='{x}' y='{TOP - 28}' font-size='11' text-anchor='middle' fill='{FAINT}'>{label}</text>"
        )
    for share, label in BAR_TICKS:
        parts.append(
            f"<text x='{_calc_x_of_share(share):.1f}' y='{rows_end + 10}' font-size='11' text-anchor='middle' "
            f"fill='{FAINT}'>{label}</text>"
        )
    parts.append(
        f"<text x='{_calc_x_of_share(0):.1f}' y='{rows_end + 24}' font-size='11' text-anchor='middle' fill='{FAINT}'>"
        "bar: share of the tension's storylines, from the centre</text>"
    )
    parts.append(
        f"<text x='{COUNTS_X}' y='{TOP - 42}' font-size='11' text-anchor='end' fill='{FAINT}'>storylines</text>"
        f"<text x='{COUNTS_X}' y='{TOP - 28}' font-size='11' text-anchor='end' fill='{FAINT}'>left · undecided · right</text>"
    )
    return parts


def _format_bar(row: pd.Series, tension: Tension, y: int) -> list[str]:
    n_storylines = int(row["n_storylines"])
    left, middle, right = (
        int(row[column]) / n_storylines for column in ("n_pole_1", "n_undecided", "n_pole_2")
    )
    segments = (
        (-middle / 2 - left, left, BLUE, f"side with {tension.pole_1}", int(row["n_pole_1"])),
        (-middle / 2, middle, GREY, "are undecided", int(row["n_undecided"])),
        (middle / 2, right, ORANGE, f"side with {tension.pole_2}", int(row["n_pole_2"])),
    )
    return [
        f"<g><title>{tension.title}: {n} of {n_storylines} storylines {what} ({width:.0%})</title>"
        f"<rect x='{_calc_x_of_share(start) + 1:.1f}' y='{y}' width='{max(width * HALF - 2, 1):.1f}' height='{BAR}' "
        f"fill='{colour}'/></g>"
        for start, width, colour, what, n in segments
        if n
    ]


def _format_dot(row: pd.Series, tension: Tension, y: int) -> str:
    mean, low, high = (float(row[column]) for column in ("posterior_mean", "low", "high"))
    centre_y = y + BAR / 2
    x_low, x_high = _calc_x_of_position(low), _calc_x_of_position(high)
    return (
        f"<g><title>{tension.title}: mean position {mean:.0f} ({CREDIBLE:.0%} credible interval {low:.0f}-{high:.0f}; "
        f"observed {float(row['observed_position']):.0f})</title>"
        f"<line x1='{x_low:.1f}' x2='{x_high:.1f}' y1='{centre_y}' y2='{centre_y}' stroke='{INK}' stroke-width='2'/>"
        f"<line x1='{x_low:.1f}' x2='{x_low:.1f}' y1='{centre_y - 5}' y2='{centre_y + 5}' stroke='{INK}' stroke-width='2'/>"
        f"<line x1='{x_high:.1f}' x2='{x_high:.1f}' y1='{centre_y - 5}' y2='{centre_y + 5}' stroke='{INK}' stroke-width='2'/>"
        f"<circle cx='{_calc_x_of_position(mean):.1f}' cy='{centre_y}' r='6.5' fill='{INK}' stroke='#ffffff' stroke-width='2'/></g>"
    )


def _format_row(row: pd.Series, y: int) -> list[str]:
    tension = TENSIONS[row["code"]]
    bar_y = y + 10
    return [
        (
            f"<text x='20' y='{y + 4}' font-size='13' font-weight='600' fill='{INK}'>{tension.title}</text>"
            f"<text x='{_calc_x_of_share(-1) - 10}' y='{y + 26}' font-size='11.5' text-anchor='end' fill='{MUTED}'>{tension.pole_1}</text>"
            f"<text x='{_calc_x_of_share(1) + 10}' y='{y + 26}' font-size='11.5' fill='{MUTED}'>{tension.pole_2}</text>"
            f"<line x1='{_calc_x_of_share(-1)}' x2='{_calc_x_of_share(1)}' y1='{bar_y + BAR / 2}' y2='{bar_y + BAR / 2}' "
            "stroke='#ececec' stroke-width='2'/>"
        ),
        *_format_bar(row, tension, bar_y),
        _format_dot(row, tension, bar_y),
        (
            f"<text x='{COUNTS_X}' y='{y + 26}' font-size='12' text-anchor='end' fill='{INK}'>"
            f"{row['n_pole_1']} · {row['n_undecided']} · {row['n_pole_2']}"
            f"<tspan fill='{MUTED}'>  ({row['n_storylines']})</tspan></text>"
        ),
    ]


def format_chart_svg(table: pd.DataFrame, *, n_staging: int, n_storylines: int) -> str:
    """The bars, dots, counts and notes."""
    height = TOP + ROW * len(table) + 80
    head = [
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDTH}' height='{height}' viewBox='0 0 {WIDTH} {height}' {FONT}>",
        f"<rect width='{WIDTH}' height='{height}' fill='#ffffff'/>",
        (
            f"<text x='20' y='32' font-size='19' font-weight='600' fill='{INK}'>How much the stories favour one good, or stay "
            "undecided</text>"
        ),
        (
            f"<text x='20' y='54' font-size='12' fill='{MUTED}'>Bar: the storylines of each tension, those siding with the "
            "left-hand good to the left, the undecided across the centre, those siding with the right-hand good to the "
            "right.</text>"
        ),
        (
            f"<text x='20' y='70' font-size='12' fill='{MUTED}'>Dot: the mean position, from 0 (all for the left good) through "
            f"50 (undecided) to 100 (all for the right good); whisker: its {CREDIBLE:.0%} credible interval.</text>"
        ),
    ]
    records = table.to_dict("records")
    rows = [part for i, row in enumerate(records) for part in _format_row(pd.Series(row), TOP + i * ROW)]
    foot = [
        (
            f"<text x='20' y='{height - 30}' font-size='11' fill='{MUTED}'>The dot is the posterior mean under a uniform prior "
            "on the three shares, so a tension with few storylines is pulled toward the middle and its interval is wide.</text>"
        ),
        (
            f"<text x='20' y='{height - 14}' font-size='11' fill='{MUTED}'>{n_staging} of {n_storylines} storylines stage a "
            "tension, rated for portrayal or not; central and secondary tensions. Plain counts.</text>"
        ),
    ]
    return "\n".join([*head, *_format_axes(len(table)), *rows, *foot, "</svg>"]) + "\n"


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
    n_no_ending: int,
    not_staged: Sequence[str],
) -> str:
    """The README of the analysis folder."""
    not_staged_line = (
        f"Not staged by any storyline: {', '.join(not_staged)}."
        if not_staged
        else "Every tension of the sheet is staged by some storyline."
    )
    lines = [
        "# How much the stories favour one good, or stay undecided",
        "",
        "Written by `code/analysis/tension_sides.py`; do not edit. Inputs: `../inputs/codings/works.csv`, `units.csv`",
        "and `conflicts.csv`; their runs and rules versions are in `../README.md`.",
        "",
        (
            f"- {n_staging} of {n_storylines} storylines stage a moral tension (conflicts MT-* and WK), {n_not_rated} of them "
            "not rated for portrayal (they count: the curator, 2026-12-22), in "
            f"{_plural(n_pairs, 'storyline-tension pair', 'storyline-tension pairs')}: a storyline counts once under each "
            "tension it stages, so the rows add up to more than the storylines. "
            f"{_plural(n_not_coded, 'storyline', 'storylines')} of works whose conflicts were never coded left out."
        ),
        (
            f"- {_plural(n_no_ending, 'pair', 'pairs')} left out: the story stops before answering the tension "
            "(`no_ending`; the curator, 2026-12-25)."
        ),
        f"- {not_staged_line}",
        "- One row per tension: pole 1, the good that limits or is owed, at the left; pole 2 at the right. The bar is",
        "  all the tension's storylines: siding with pole 1 (the work endorses it, not who wins) to the left, undecided",
        "  across the centre, siding with pole 2 to the right (the curator, 2026-12-22).",
        "- Undecided: compromise, open, tragic and differs, all at the middle of the scale (the curator, 2026-12-22).",
        (
            f"  Of the pairs, {n_differs} {'answers' if n_differs == 1 else 'answer'} a tension in different ways in "
            "different entries (two conflicts of the same storyline): `differs`."
        ),
        "- The dot is the mean position, pole 1 = 0, undecided = 50, pole 2 = 100 (the curator, 2026-12-22), as the",
        f"  posterior mean under a uniform Dirichlet({PRIOR:g}, {PRIOR:g}, {PRIOR:g}) prior on the three shares; the",
        f"  whisker its {CREDIBLE:.0%} credible interval, from {DRAWS:,} simulated draws seeded with {SEED}. A",
        "  tension with few storylines is pulled toward the middle: 2 of 2 storylines for pole 2 would show 70, not",
        "  100. `observed_position` in the table is the plain mean.",
        "- The names of the tensions and goods are plain words for the sheet's table (conflicts sheet, §5).",
        "- Plain counts, not weighted by the samples of works (the curator, 2026-12-22).",
        "- `tension_counts.csv`: one row per tension staged, in the order of the figure (storylines, then code).",
        "  `tension_storylines.csv`: the pairs behind it, sorted by work, unit and code.",
    ]
    return "\n".join(lines) + "\n"


def run(*, codings: Path, out: Path) -> None:
    """Make the pairs, count the answers, write the figure, the tables and the README."""
    storylines, n_not_coded = make_storylines(codings)
    tensions, n_no_ending = select_answered(read_tensions(codings / "conflicts.csv"))
    pairs = make_pairs(tensions, storylines)
    if pairs.empty:
        msg = f"{codings}: no storyline stages a tension"
        raise ValueError(msg)
    table = count_sides(pairs, seed=SEED)
    n_staging = len(pairs[list(KEY)].drop_duplicates())
    readme = format_readme(
        n_staging=n_staging,
        n_storylines=len(storylines),
        n_not_rated=count_not_rated(pairs, storylines),
        n_pairs=len(pairs),
        n_not_coded=n_not_coded,
        n_differs=int((pairs["answer"] == DIFFERS).sum()),
        n_no_ending=n_no_ending,
        not_staged=sorted(set(TENSIONS) - set(table["code"])),
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "tension_balance.svg").write_text(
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
