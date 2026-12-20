"""Pies of the pilot coding: the portrayal of genetics, how the genetic intervention turns out,
and what makes us who we are.

Reads `results/codings/works.csv` and `results/codings/units.csv`, and writes to
`results/pilot_descriptive/`:

- `portrayal.svg`, `portrayal_counts.csv`: works by `overall_portrayal` (positive, neutral,
  mixed, negative); works not rated are counted apart.
- `outcome.svg`, `outcome_counts.csv`, `outcome_group_counts.csv`: works by
  `intervention_outcome` (positive, neutral, mixed, negative), inside a ring of positive, neutral
  and some negative (mixed and negative); works with no genetic intervention and works not rated
  are counted apart.
- `tension.svg`, `tension_counts.csv`: works whose story stages the nature-nurture-will tension
  (an AC-H1 conflict), by `what_makes_us`; works without one are counted apart.
- `tension_works.csv`: each work's `what_makes_us` and where it came from.

Series coded in arcs have `what_makes_us` = `flagged` in works.csv. For them the value is pooled
here from their units' values (units.csv) as the portrayal is (the curator, 2026-12-20; rule in
`pool_votes`): each arc one vote, the stand-alone episodes together one vote.

Run: uv run code/analysis/pilot_pies.py [--codings DIR] [--out DIR]
"""

import argparse
import math
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from enum import StrEnum
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]


class Portrayal(StrEnum):
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    MIXED = "mixed"
    NEGATIVE = "negative"
    NOT_RATED = "not_rated"


class InterventionOutcome(StrEnum):
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    MIXED = "mixed"
    NEGATIVE = "negative"
    NOT_APPLICABLE = "not_applicable"
    NOT_RATED = "not_rated"


class UnitKind(StrEnum):
    ARC = "arc"
    EPISODE = "episode"


class WhatMakesUs(StrEnum):
    NATURE = "nature"
    NOT_NATURE = "not_nature"
    NURTURE = "nurture"
    WILL = "will"
    LUCK = "luck"
    TOGETHER = "together"
    OPEN = "open"
    NONE = "none"
    FLAGGED = "flagged"
    NOT_APPLICABLE = "not_applicable"


# Slice order is clockwise from 12 o'clock, the same as the site's portrayal pie.
PORTRAYAL_SLICES = ("positive", "neutral", "mixed", "negative")
PORTRAYAL_LEFT_OUT = ("not_rated",)
PORTRAYAL_LABELS = {"positive": "Positive", "neutral": "Neutral", "mixed": "Mixed", "negative": "Negative"}
# The site's colours (site/static/style.css), validated there for colour blindness.
PORTRAYAL_COLOURS = {"positive": "#008300", "neutral": "#8a8984", "mixed": "#eda100", "negative": "#e34948"}

# The outcome has the portrayal's four values, so it takes the same order, labels and colours.
OUTCOME_SLICES = PORTRAYAL_SLICES
OUTCOME_LEFT_OUT = ("not_applicable", "not_rated")
# The outer ring (the curator, 2026-12-20): works with some negative outcome (mixed and negative),
# neutral and positive. Some negative takes the red of negative (the curator, 2026-12-20).
OUTCOME_GROUPS = (
    ("positive", ("positive",)),
    ("neutral", ("neutral",)),
    ("some_negative", ("mixed", "negative")),
)
OUTCOME_GROUP_LABELS = {"positive": "Positive", "neutral": "Neutral", "some_negative": "Some negative"}
OUTCOME_GROUP_COLOURS = {"positive": "#008300", "neutral": "#8a8984", "some_negative": "#e34948"}

# The inner disc, clockwise from 12 o'clock: nature, the two together, the forces that defeat
# nature, and the stories that leave it open. Each broad group of the outer ring is a run of
# neighbouring slices (TENSION_GROUPS, the curator, 2026-12-20).
TENSION_SLICES = ("nature", "together", "nurture", "not_nature", "will", "luck", "open")
TENSION_LEFT_OUT = ("none", "not_applicable")
TENSION_LABELS = {
    "nature": "Nature",
    "together": "Together",
    "nurture": "Nurture",
    "not_nature": "Force unstated",
    "will": "Will",
    "luck": "Luck",
    "open": "Open",
}
# From the dataviz default palette and the site, in an order whose shown neighbours passed the
# dataviz validator (light surface) on 2026-12-20: #2a78d6,#00b894,#8a5cd0,#ee7fac,#f2a600.
# Luck (no work yet) is unvalidated beside will and open. Open is grey: no answer.
TENSION_COLOURS = {
    "nature": "#2a78d6",
    "together": "#00b894",
    "nurture": "#8a5cd0",
    "not_nature": "#ee7fac",
    "will": "#f2a600",
    "luck": "#ec4647",
    "open": "#8a8984",
}
TENSION_GROUPS = (
    ("nature", ("nature",)),
    ("together", ("together",)),
    ("not_nature_group", ("nurture", "not_nature", "will", "luck")),
    ("open", ("open",)),
)
TENSION_GROUP_LABELS = {
    "nature": "Nature",
    "together": "Together",
    "not_nature_group": "Not nature",
    "open": "Open",
}
# A ring that names a single slice takes its colour; the group of several takes a dark ink.
TENSION_GROUP_COLOURS = {
    "nature": "#2a78d6",
    "together": "#00b894",
    "not_nature_group": "#3d4250",
    "open": "#8a8984",
}

SOURCE_TABLE = "works.csv"
SOURCE_POOLED = "pooled from the units, one vote per arc"

_WORKS_COLUMNS = ("imdb_id", "title", "track", "overall_portrayal", "intervention_outcome", "what_makes_us")
_UNITS_COLUMNS = ("imdb_id", "unit", "kind", "what_makes_us")
_SET_ASIDE = frozenset({WhatMakesUs.NONE, WhatMakesUs.OPEN})
# Open when the values other than the commonest hold at least a third of the deciding votes, as
# the portrayal's pooling has `mixed` at a third (judgements_format D20; the curator, 2026-12-20).
_OPEN_SHARE_DENOMINATOR = 3


def _read_table(path: Path, columns: Sequence[str]) -> pd.DataFrame:
    """Every cell as written: `NA`, `none` and empty stay strings."""
    table = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in columns if column not in table.columns]
    if missing:
        msg = f"{path}: missing columns {missing}"
        raise ValueError(msg)
    return table[list(columns)]


def _check_values(table: pd.DataFrame, column: str, allowed: Iterable[str], path: Path) -> None:
    allowed_set = set(allowed)
    bad = table[~table[column].isin(allowed_set)]
    if not bad.empty:
        first = bad.iloc[0]
        msg = f"{path}: work {first['imdb_id']}: {column} {first[column]!r} not in {sorted(allowed_set)}"
        raise ValueError(msg)


def read_works(path: Path) -> pd.DataFrame:
    works = _read_table(path, _WORKS_COLUMNS)
    duplicated = works[works["imdb_id"].duplicated()]["imdb_id"].tolist()
    if duplicated:
        msg = f"{path}: works listed twice: {duplicated}"
        raise ValueError(msg)
    _check_values(works, "overall_portrayal", Portrayal, path)
    _check_values(works, "intervention_outcome", InterventionOutcome, path)
    _check_values(works, "what_makes_us", WhatMakesUs, path)
    return works


def read_units(path: Path) -> pd.DataFrame:
    units = _read_table(path, _UNITS_COLUMNS)
    _check_values(units, "kind", UnitKind, path)
    _check_values(units, "what_makes_us", WhatMakesUs, path)
    return units


def pool_votes(votes: Sequence[WhatMakesUs]) -> WhatMakesUs:
    """One value from several votes, by the rule of the portrayal's pooling (judgements_format D20).

    `none` and `open` are set aside. Among the rest, the commonest value wins unless the other
    values together hold at least a third of them; then `open`. With nothing left: `open` if any
    vote was open, else `none`.
    """
    deciding = [vote for vote in votes if vote not in _SET_ASIDE]
    if not deciding:
        return WhatMakesUs.OPEN if WhatMakesUs.OPEN in votes else WhatMakesUs.NONE
    tally = Counter(deciding)
    top_value, top_count = max(sorted(tally.items()), key=lambda item: item[1])
    others = len(deciding) - top_count
    if others * _OPEN_SHARE_DENOMINATOR >= len(deciding):
        return WhatMakesUs.OPEN
    return top_value


def pool_series(units: Sequence[tuple[UnitKind, WhatMakesUs]]) -> WhatMakesUs:
    """A series' value from its units as (kind, what_makes_us): each arc one vote, the stand-alone
    episodes together one vote (their own pooled value)."""
    arc_votes = [value for kind, value in units if kind == UnitKind.ARC]
    episode_votes = [value for kind, value in units if kind == UnitKind.EPISODE]
    if episode_votes:
        arc_votes.append(pool_votes(episode_votes))
    return pool_votes(arc_votes)


def make_tension_table(works: pd.DataFrame, units: pd.DataFrame) -> pd.DataFrame:
    """One row per work: imdb_id, title, what_makes_us, source."""
    units_by_work = {
        imdb_id: tuple(
            zip(
                (UnitKind(kind) for kind in group["kind"]),
                (WhatMakesUs(value) for value in group["what_makes_us"]),
                strict=True,
            )
        )
        for imdb_id, group in units.groupby("imdb_id", sort=True)
    }
    rows = []
    for imdb_id, title, what_makes_us in zip(
        works["imdb_id"], works["title"], works["what_makes_us"], strict=True
    ):
        if what_makes_us == WhatMakesUs.FLAGGED:
            if imdb_id not in units_by_work:
                msg = f"work {imdb_id} has what_makes_us 'flagged' and no units in units.csv"
                raise ValueError(msg)
            value = pool_series(units_by_work[imdb_id])
            source = SOURCE_POOLED
        else:
            value = WhatMakesUs(what_makes_us)
            source = SOURCE_TABLE
        rows.append({"imdb_id": imdb_id, "title": title, "what_makes_us": str(value), "source": source})
    table = pd.DataFrame(rows, columns=["imdb_id", "title", "what_makes_us", "source"])
    if len(table) != len(works):
        msg = f"tension table has {len(table)} works, works.csv {len(works)}"
        raise ValueError(msg)
    return table


def count_values(
    values: pd.Series, slices: Sequence[str], left_out: Sequence[str]
) -> tuple[tuple[tuple[str, int], ...], tuple[tuple[str, int], ...]]:
    """Counts of each slice, in order, and of each value left out of the chart."""
    unplaced = sorted(set(values) - set(slices) - set(left_out))
    if unplaced:
        msg = f"values with no place in the chart: {unplaced}"
        raise ValueError(msg)
    counts = values.value_counts()
    counted = tuple((value, int(counts.get(value, 0))) for value in slices)
    excluded = tuple((value, int(counts.get(value, 0))) for value in left_out if counts.get(value, 0))
    return counted, excluded


_HALF_CIRCLE = 0.5  # beyond it, SVG draws the large arc
_RADIUS = 110
_CENTRE = (160, 205)
_LEGEND_X = 320
_WIDTH = 650
_FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"


_WHOLE = 1 - 1e-9  # a slice this wide is the whole circle, which one SVG arc cannot draw
# The two-ring chart: the inner disc, a white gap, then the ring of broad groups.
_INNER_RADIUS = 96
_RING_INNER = 104
_RING_OUTER = 128


def _point(fraction: float, radius: float) -> tuple[float, float]:
    angle = 2 * math.pi * fraction
    return _CENTRE[0] + radius * math.sin(angle), _CENTRE[1] - radius * math.cos(angle)


def _slice_path(start: float, end: float, radius: float = _RADIUS) -> str:
    """SVG path of a slice between two fractions of the circle (0 = 12 o'clock, clockwise)."""
    cx, cy = _CENTRE
    if end - start > _WHOLE:
        return (
            f"M {cx} {cy - radius} A {radius} {radius} 0 1 1 {cx} {cy + radius} "
            f"A {radius} {radius} 0 1 1 {cx} {cy - radius} Z"
        )
    (x0, y0), (x1, y1) = _point(start, radius), _point(end, radius)
    large = 1 if end - start > _HALF_CIRCLE else 0
    return f"M {cx} {cy} L {x0:.2f} {y0:.2f} A {radius} {radius} 0 {large} 1 {x1:.2f} {y1:.2f} Z"


def _ring_path(start: float, end: float) -> str:
    """SVG path of a piece of the outer ring between two fractions of the circle."""
    end = min(end, start + _WHOLE)
    (ox0, oy0), (ox1, oy1) = _point(start, _RING_OUTER), _point(end, _RING_OUTER)
    (ix0, iy0), (ix1, iy1) = _point(start, _RING_INNER), _point(end, _RING_INNER)
    large = 1 if end - start > _HALF_CIRCLE else 0
    return (
        f"M {ox0:.2f} {oy0:.2f} A {_RING_OUTER} {_RING_OUTER} 0 {large} 1 {ox1:.2f} {oy1:.2f} "
        f"L {ix1:.2f} {iy1:.2f} A {_RING_INNER} {_RING_INNER} 0 {large} 0 {ix0:.2f} {iy0:.2f} Z"
    )


def count_groups(
    counted: Sequence[tuple[str, int]], groups: Sequence[tuple[str, Sequence[str]]]
) -> tuple[tuple[str, int], ...]:
    """Each group's total. The groups cover every slice once, as runs of neighbouring slices."""
    grouped = [value for _, members in groups for value in members]
    slices = [value for value, _ in counted]
    missing = sorted(set(slices) - set(grouped))
    if missing:
        msg = f"slices in no group: {missing}"
        raise ValueError(msg)
    if [value for value in grouped if value in set(slices)] != slices:
        msg = f"the groups {grouped} do not follow the order of the slices {slices}"
        raise ValueError(msg)
    counts = dict(counted)
    return tuple((group, sum(counts.get(value, 0) for value in members)) for group, members in groups)


def format_two_ring_svg(
    *,
    title: str,
    subtitle: str,
    counted: Sequence[tuple[str, int]],
    groups: Sequence[tuple[str, Sequence[str]]],
    labels: Mapping[str, str],
    colours: Mapping[str, str],
    group_labels: Mapping[str, str],
    group_colours: Mapping[str, str],
) -> str:
    """A pie of the slices inside a ring of their broad groups, with a legend by group.

    Empty slices and groups are left out. A group of several slices lists them under it.
    """
    group_counts = count_groups(counted, groups)
    counts = dict(counted)
    total = sum(count for _, count in counted)
    legend: list[tuple[str, str, int, str]] = []  # (kind, label, count, colour)
    for (group, members), (_, group_count) in zip(groups, group_counts, strict=True):
        if not group_count:
            continue
        legend.append(("group", group_labels[group], group_count, group_colours[group]))
        shown_members = [value for value in members if counts.get(value, 0)]
        if len(members) > 1:
            legend.extend(("member", labels[value], counts[value], colours[value]) for value in shown_members)
    height = max(360, 140 + 26 * len(legend))
    parts = [
        (
            f"<svg xmlns='http://www.w3.org/2000/svg' width='{_WIDTH}' height='{height}' "
            f"viewBox='0 0 {_WIDTH} {height}' {_FONT}>"
        ),
        f"<rect width='{_WIDTH}' height='{height}' fill='#ffffff'/>",
        f"<text x='20' y='30' font-size='18' font-weight='600' fill='#1d1f23'>{_escape(title)}</text>",
        f"<text x='20' y='52' font-size='13' fill='#5c5e63'>{_escape(subtitle)}</text>",
    ]
    start = 0.0
    for value, count in counted:
        if not count:
            continue
        end = start + count / total
        parts.append(
            f"<path d='{_slice_path(start, end, _INNER_RADIUS)}' fill='{colours[value]}' "
            "stroke='#ffffff' stroke-width='2'/>"
        )
        start = end
    start = 0.0
    for group, count in group_counts:
        if not count:
            continue
        end = start + count / total
        parts.append(
            f"<path d='{_ring_path(start, end)}' fill='{group_colours[group]}' stroke='#ffffff' stroke-width='2'/>"
        )
        start = end
    legend_top = _CENTRE[1] - 13 * len(legend)
    for index, (kind, label, count, colour) in enumerate(legend):
        y = legend_top + 26 * index
        indent = 0 if kind == "group" else 22
        weight = "600" if kind == "group" else "400"
        share = round(100 * count / total)
        parts.extend(
            [
                f"<rect x='{_LEGEND_X + indent}' y='{y}' width='14' height='14' rx='3' fill='{colour}'/>",
                (
                    f"<text x='{_LEGEND_X + indent + 22}' y='{y + 12}' font-size='14' font-weight='{weight}' "
                    f"fill='#1d1f23'>{_escape(label)}</text>"
                ),
                (
                    f"<text x='{_WIDTH - 20}' y='{y + 12}' font-size='14' font-weight='{weight}' fill='#1d1f23' "
                    f"text-anchor='end'>{count} ({share}%)</text>"
                ),
            ]
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def _escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def format_pie_svg(
    *,
    title: str,
    subtitle: str,
    counted: Sequence[tuple[str, int]],
    labels: Mapping[str, str],
    colours: Mapping[str, str],
) -> str:
    """A pie with a legend that gives each slice's count and share; empty slices are left out."""
    shown = [(value, count) for value, count in counted if count]
    total = sum(count for _, count in shown)
    height = max(360, 150 + 28 * len(shown))
    parts = [
        (
            f"<svg xmlns='http://www.w3.org/2000/svg' width='{_WIDTH}' height='{height}' "
            f"viewBox='0 0 {_WIDTH} {height}' {_FONT}>"
        ),
        f"<rect width='{_WIDTH}' height='{height}' fill='#ffffff'/>",
        f"<text x='20' y='30' font-size='18' font-weight='600' fill='#1d1f23'>{_escape(title)}</text>",
        f"<text x='20' y='52' font-size='13' fill='#5c5e63'>{_escape(subtitle)}</text>",
    ]
    start = 0.0
    for value, count in shown:
        end = start + count / total
        # A 2px white stroke separates the slices.
        parts.append(
            f"<path d='{_slice_path(start, end)}' fill='{colours[value]}' stroke='#ffffff' stroke-width='2'/>"
        )
        start = end
    legend_top = _CENTRE[1] - 14 * len(shown)
    for index, (value, count) in enumerate(shown):
        y = legend_top + 28 * index
        share = round(100 * count / total)
        parts.extend(
            [
                f"<rect x='{_LEGEND_X}' y='{y}' width='14' height='14' rx='3' fill='{colours[value]}'/>",
                f"<text x='{_LEGEND_X + 22}' y='{y + 12}' font-size='14' fill='#1d1f23'>{_escape(labels[value])}</text>",
                (
                    f"<text x='{_WIDTH - 20}' y='{y + 12}' font-size='14' fill='#1d1f23' text-anchor='end'>"
                    f"{count} ({share}%)</text>"
                ),
            ]
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def _format_left_out(left_out: Sequence[tuple[str, int]], names: Mapping[str, str]) -> str:
    return "; ".join(f"{count} {names[value]}" for value, count in left_out)


def write_counts(path: Path, counted: Sequence[tuple[str, int]], left_out: Sequence[tuple[str, int]]) -> None:
    total = sum(count for _, count in counted)
    rows = [
        {
            "value": value,
            "n_works": count,
            "share": f"{count / total:.3f}" if total else "0.000",
            "in_chart": "yes",
        }
        for value, count in counted
    ]
    rows += [
        {"value": value, "n_works": count, "share": "not_applicable", "in_chart": "no"}
        for value, count in left_out
    ]
    pd.DataFrame(rows).to_csv(path, index=False, lineterminator="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, default=ROOT / "results" / "codings")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "pilot_descriptive")
    args = parser.parse_args()

    works = read_works(args.codings / "works.csv")
    units = read_units(args.codings / "units.csv")
    args.out.mkdir(parents=True, exist_ok=True)

    counted, left_out = count_values(works["overall_portrayal"], PORTRAYAL_SLICES, PORTRAYAL_LEFT_OUT)
    n_rated = sum(count for _, count in counted)
    subtitle = f"{n_rated} works rated, pilot coding; left out: " + _format_left_out(
        left_out, {"not_rated": "not rated (tags only)"}
    )
    (args.out / "portrayal.svg").write_text(
        format_pie_svg(
            title="How does the work see genetics?",
            subtitle=subtitle,
            counted=counted,
            labels=PORTRAYAL_LABELS,
            colours=PORTRAYAL_COLOURS,
        ),
        encoding="utf-8",
    )
    write_counts(args.out / "portrayal_counts.csv", counted, left_out)
    print(f"portrayal: {dict(counted)}; left out {dict(left_out)}")

    counted, left_out = count_values(works["intervention_outcome"], OUTCOME_SLICES, OUTCOME_LEFT_OUT)
    n_rated = sum(count for _, count in counted)
    subtitle = f"{n_rated} works rated, pilot coding; left out: " + _format_left_out(
        left_out, {"not_applicable": "with no genetic intervention", "not_rated": "not rated (tags only)"}
    )
    (args.out / "outcome.svg").write_text(
        format_two_ring_svg(
            title="How does the genetic intervention turn out?",
            subtitle=subtitle,
            counted=counted,
            groups=OUTCOME_GROUPS,
            labels=PORTRAYAL_LABELS,
            colours=PORTRAYAL_COLOURS,
            group_labels=OUTCOME_GROUP_LABELS,
            group_colours=OUTCOME_GROUP_COLOURS,
        ),
        encoding="utf-8",
    )
    write_counts(args.out / "outcome_counts.csv", counted, left_out)
    write_counts(args.out / "outcome_group_counts.csv", count_groups(counted, OUTCOME_GROUPS), left_out)
    print(f"outcome: {dict(counted)}; left out {dict(left_out)}")

    tension = make_tension_table(works, units)
    tension.sort_values("imdb_id").to_csv(args.out / "tension_works.csv", index=False, lineterminator="\n")
    counted, left_out = count_values(tension["what_makes_us"], TENSION_SLICES, TENSION_LEFT_OUT)
    n_staged = sum(count for _, count in counted)
    subtitle = f"{n_staged} works whose story stages it, pilot coding; left out: " + _format_left_out(
        left_out, {"none": "without the tension", "not_applicable": "tags only"}
    )
    (args.out / "tension.svg").write_text(
        format_two_ring_svg(
            title="Nature, nurture or will: what the story bears out",
            subtitle=subtitle,
            counted=counted,
            groups=TENSION_GROUPS,
            labels=TENSION_LABELS,
            colours=TENSION_COLOURS,
            group_labels=TENSION_GROUP_LABELS,
            group_colours=TENSION_GROUP_COLOURS,
        ),
        encoding="utf-8",
    )
    write_counts(args.out / "tension_counts.csv", counted, left_out)
    write_counts(args.out / "tension_group_counts.csv", count_groups(counted, TENSION_GROUPS), left_out)
    n_derived = int((tension["source"] == SOURCE_POOLED).sum())
    print(f"tension: {dict(counted)}; left out {dict(left_out)}; {n_derived} series pooled from their arcs")


if __name__ == "__main__":
    main()
