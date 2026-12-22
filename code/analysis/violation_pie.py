"""The goods the stories show violated: a pie of the goods harmed by someone, a storyline counted once under
each good harmed in it.

Violations: the conflicts entries MV-<good>, a good of the conflicts sheet (§4) harmed by an agent with a
will and condemned by the work (sheet §5). NV, harm by a force with no will, is left out and counted (the
curator, 2026-12-22). Violators not human (aliens, creatures) are kept: keeping only the entries with a
human among the violators moves the slices' angles by under 1 point and the legend's shares by up to 2.5
(welfare, 86% to 84%) on the codings of 2026-12-22 (`runs/explore/violations/human_check.py`). Unit: the
storyline-good pair, over the storylines of `tension_sides.make_storylines`: rated for portrayal or not,
those of works whose conflicts were never coded left out and counted (the curator, 2026-12-22). Central
and secondary entries alike.

The slices: welfare, dignity, freedom, knowledge, belonging and the order of things, and the other goods of
the sheet in one slice (the curator, 2026-12-22: the four smallest goods, esteem, possession, security and
integrity, are one slice; cleanliness, harmed by no storyline so far, goes with them). A storyline counts
once under each slice, so the slices add up to more than the storylines; a slice's angle is its storylines
over that sum, and its share in the legend is its storylines over the storylines with a violation. Plain
counts, not weighted by the draws.

Reads `works.csv`, `units.csv` and `conflicts.csv` of the codings tables. Writes:
- `violation_pie.svg`: the pie and its legend;
- `slice_counts.csv`: per slice, in the order of the pie, its storylines and their share;
- `good_counts.csv`: per good, its slice and its storylines, in the order of the slices then the good;
- `violation_storylines.csv`: each storyline-good pair, sorted by work, unit and good;
- `README.md`.

Run: uv run code/analysis/violation_pie.py --codings DIR --out DIR
"""

import argparse
import math
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

import tension_sides

NOT_RATED = "not_rated"
NO_ONE = "NV"  # harm by a force with no will: left out (the curator, 2026-12-22)
PREFIX = "MV-"
KEY = ("imdb_id", "unit")
COLUMNS = ("imdb_id", "unit", "code")
SOURCE = "conflicts.csv"


@dataclass(frozen=True, slots=True, kw_only=True)
class Slice:
    """A slice of the pie: its key, the goods in it, its label, what it means, its colour and the ink of its
    number."""

    key: str
    goods: tuple[str, ...]
    label: str
    meaning: str
    colour: str
    ink: str


OTHER_GOODS = ("esteem", "possession", "security", "integrity", "cleanliness")
# In the order of the pie, clockwise from the top. Colours: the dataviz skill's categorical slots in order
# (validated there), grey for the other goods. Labels in plain words for the sheet's §4, by the session.
SLICES: tuple[Slice, ...] = (
    Slice(
        key="welfare",
        goods=("welfare",),
        label="Welfare",
        meaning="life, health, happiness",
        colour="#257de0",
        ink="#ffffff",
    ),
    Slice(
        key="dignity",
        goods=("dignity",),
        label="Dignity",
        meaning="a person used as a thing",
        colour="#f47230",
        ink="#0b0b0b",
    ),
    Slice(
        key="freedom",
        goods=("freedom",),
        label="Freedom",
        meaning="one's choices overridden",
        colour="#00b894",
        ink="#0b0b0b",
    ),
    Slice(
        key="knowledge",
        goods=("knowledge",),
        label="Knowledge",
        meaning="the truth hidden or the search stopped",
        colour="#f2a600",
        ink="#0b0b0b",
    ),
    Slice(
        key="belonging",
        goods=("belonging",),
        label="Belonging",
        meaning="bonds of love, kin or group broken",
        colour="#ee7fac",
        ink="#0b0b0b",
    ),
    Slice(
        key="received_order",
        goods=("received_order",),
        label="The order of things",
        meaning="nature's or tradition's order broken",
        colour="#008a17",
        ink="#ffffff",
    ),
    Slice(
        key="other_goods",
        goods=OTHER_GOODS,
        label="Other goods",
        meaning=", ".join(OTHER_GOODS),
        colour="#c9c8c4",
        ink="#0b0b0b",
    ),
)
SLICE_OF: frozendict[str, str] = frozendict((good, slice_.key) for slice_ in SLICES for good in slice_.goods)
BY_KEY: frozendict[str, Slice] = frozendict((slice_.key, slice_) for slice_ in SLICES)


# ---- reading ----


def read_violations(path: Path) -> pd.DataFrame:
    """The violation entries of conflicts.csv (MV-<good> and NV), each good checked against the sheet's."""
    conflicts = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [column for column in COLUMNS if column not in conflicts.columns]
    if missing:
        msg = f"{path}: missing columns {missing}"
        raise ValueError(msg)
    conflicts = conflicts[list(COLUMNS)]
    violations = conflicts[conflicts["code"].str.startswith(PREFIX) | (conflicts["code"] == NO_ONE)]
    for imdb_id, unit, code in zip(
        violations["imdb_id"], violations["unit"], violations["code"], strict=True
    ):
        if code != NO_ONE and str(code).removeprefix(PREFIX) not in SLICE_OF:
            msg = f"{path}: {imdb_id}, {unit}: code {code!r} is not a good of the sheet"
            raise ValueError(msg)
    return violations


# ---- counting ----


def _check_storylines(entries: pd.DataFrame, storylines: pd.DataFrame) -> None:
    """Every entry belongs to one of the storylines."""
    joined = entries.merge(storylines, on=list(KEY), how="left", validate="many_to_one", indicator=True)
    unmatched = joined[joined["_merge"] != "both"]
    if not unmatched.empty:
        where = sorted(set(zip(unmatched["imdb_id"], unmatched["unit"], strict=True)))
        msg = f"{SOURCE}: violation entries of what is not a storyline with coded conflicts: {where}"
        raise ValueError(msg)


def make_pairs(violations: pd.DataFrame, storylines: pd.DataFrame) -> pd.DataFrame:
    """One row per storyline and good harmed in it by someone (MV), sorted by work, unit and good. An entry
    of what is not one of the storylines, NV included, is an error."""
    _check_storylines(violations, storylines)
    harmed = violations[violations["code"] != NO_ONE]
    good_pairs = harmed.assign(good=harmed["code"].str.removeprefix(PREFIX))[[*KEY, "good"]].drop_duplicates()
    return good_pairs.sort_values([*KEY, "good"], ignore_index=True)


def _count_storylines(rows: pd.DataFrame) -> int:
    return len(rows[list(KEY)].drop_duplicates())


def count_no_one(violations: pd.DataFrame, good_pairs: pd.DataFrame) -> tuple[int, int]:
    """The storylines with a harm by no one (NV), and those of them whose only harm is by no one."""
    no_one = violations.loc[violations["code"] == NO_ONE, list(KEY)].drop_duplicates()
    harmed = set(zip(good_pairs["imdb_id"], good_pairs["unit"], strict=True))
    n_only = sum(key not in harmed for key in zip(no_one["imdb_id"], no_one["unit"], strict=True))
    return len(no_one), n_only


def count_slices(good_pairs: pd.DataFrame) -> pd.DataFrame:
    """One row per slice, in the order of the pie: its storylines (each once, whatever goods of the slice
    it harms) and their share of the storylines with a violation, three decimals."""
    n_with_violation = _count_storylines(good_pairs)
    in_slice = good_pairs.assign(slice=good_pairs["good"].map(SLICE_OF))[[*KEY, "slice"]].drop_duplicates()
    rows = []
    for slice_ in SLICES:
        n_storylines = int((in_slice["slice"] == slice_.key).sum())
        rows.append(
            {
                "slice": slice_.key,
                "n_storylines": n_storylines,
                "share": f"{n_storylines / n_with_violation:.3f}",
            }
        )
    return pd.DataFrame(rows)


def count_goods(good_pairs: pd.DataFrame) -> pd.DataFrame:
    """One row per good of the sheet: its slice and its storylines; in the order of the slices, then of the
    good's name."""
    rows = [
        {"good": good, "slice": slice_.key, "n_storylines": int((good_pairs["good"] == good).sum())}
        for slice_ in SLICES
        for good in sorted(slice_.goods)
    ]
    return pd.DataFrame(rows)


def count_not_rated(good_pairs: pd.DataFrame, storylines: pd.DataFrame) -> int:
    """The storylines with a violation that are not rated for portrayal."""
    with_violation = (
        good_pairs[list(KEY)].drop_duplicates().merge(storylines, on=list(KEY), validate="one_to_one")
    )
    return int((with_violation["portrayal"] == NOT_RATED).sum())


FULL_TURN = 360  # degrees
HALF_TURN = 180  # degrees: a slice wider than this takes SVG's large arc


def calc_angles(table: pd.DataFrame) -> tuple[tuple[str, float, float], ...]:
    """Each slice with storylines, its start and end angle in degrees, clockwise from the top; the angles
    are the slice's storylines over the sum of all the slices'."""
    n_slice_pairs = int(table["n_storylines"].sum())
    angles = []
    start = 0
    for key, n_storylines in zip(table["slice"], table["n_storylines"], strict=True):
        if not n_storylines:
            continue
        end = start + int(n_storylines)
        angles.append((str(key), FULL_TURN * start / n_slice_pairs, FULL_TURN * end / n_slice_pairs))
        start = end
    return tuple(angles)


# ---- drawing ----

FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
WIDTH, HEIGHT = 940, 520
CENTRE_X, CENTRE_Y, RADIUS = 250, 290, 190
LABEL_AT = 0.68  # the number of a slice, as a fraction of the radius
LEGEND_X, LEGEND_Y, LEGEND_ROW = 500, 130, 42
INK, MUTED, FAINT = "#1a1a1a", "#5c5c5c", "#6b6b6b"


def _point(degrees: float, radius: float) -> tuple[float, float]:
    angle = math.radians(degrees - 90)
    return CENTRE_X + radius * math.cos(angle), CENTRE_Y + radius * math.sin(angle)


def _format_slices(table: pd.DataFrame, n_with_violation: int) -> list[str]:
    counts = dict(zip(table["slice"], table["n_storylines"], strict=True))
    parts = []
    for key, start, end in calc_angles(table):
        slice_, n_storylines = BY_KEY[key], int(counts[key])
        tip = (
            f"<title>{slice_.label} ({slice_.meaning}): {n_storylines} storylines, "
            f"{n_storylines / n_with_violation:.0%} of those with a violation</title>"
        )
        if end - start >= FULL_TURN:
            shape = f"<circle cx='{CENTRE_X}' cy='{CENTRE_Y}' r='{RADIUS}' fill='{slice_.colour}'/>"
            x, y = CENTRE_X, CENTRE_Y
        else:
            (x0, y0), (x1, y1) = _point(start, RADIUS), _point(end, RADIUS)
            large = 1 if end - start > HALF_TURN else 0
            shape = (
                f"<path d='M{CENTRE_X},{CENTRE_Y} L{x0:.1f},{y0:.1f} A{RADIUS},{RADIUS} 0 {large} 1 {x1:.1f},{y1:.1f} Z' "
                f"fill='{slice_.colour}' stroke='#ffffff' stroke-width='2'/>"
            )
            x, y = _point((start + end) / 2, LABEL_AT * RADIUS)
        parts.append(
            f"<g>{tip}{shape}</g><text x='{x:.1f}' y='{y + 5:.1f}' font-size='13' font-weight='600' "
            f"text-anchor='middle' fill='{slice_.ink}'>{n_storylines}</text>"
        )
    return parts


def _format_legend(table: pd.DataFrame, n_with_violation: int) -> list[str]:
    x, y = LEGEND_X, LEGEND_Y
    parts = [
        (
            f"<text x='{x + 300}' y='{y - 22}' font-size='11' text-anchor='end' fill='{FAINT}'>storylines</text>"
            f"<text x='{x + 400}' y='{y - 22}' font-size='11' text-anchor='end' fill='{FAINT}'>% of {n_with_violation}</text>"
        )
    ]
    for key, n_storylines in zip(table["slice"], table["n_storylines"], strict=True):
        slice_ = BY_KEY[key]
        parts.append(
            f"<rect x='{x}' y='{y - 12}' width='14' height='14' rx='2' fill='{slice_.colour}'/>"
            f"<text x='{x + 22}' y='{y}' font-size='13' font-weight='600' fill='{INK}'>{slice_.label}</text>"
            f"<text x='{x + 22}' y='{y + 16}' font-size='11' fill='{MUTED}'>{slice_.meaning}</text>"
            f"<text x='{x + 300}' y='{y}' font-size='13' text-anchor='end' fill='{INK}'>{n_storylines}</text>"
            f"<text x='{x + 400}' y='{y}' font-size='13' text-anchor='end' fill='{MUTED}'>"
            f"{n_storylines / n_with_violation:.0%}</text>"
        )
        y += LEGEND_ROW
    return parts


def format_chart_svg(table: pd.DataFrame, *, n_with_violation: int, n_storylines: int) -> str:
    """The pie, its legend and notes."""
    n_slice_pairs = int(table["n_storylines"].sum())
    head = [
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDTH}' height='{HEIGHT}' viewBox='0 0 {WIDTH} {HEIGHT}' {FONT}>",
        f"<rect width='{WIDTH}' height='{HEIGHT}' fill='#ffffff'/>",
        f"<text x='20' y='32' font-size='19' font-weight='600' fill='{INK}'>The goods the stories show violated</text>",
        (
            f"<text x='20' y='54' font-size='12' fill='{MUTED}'>{n_with_violation} of {n_storylines} storylines show a good "
            "harmed by someone and condemn it.</text>"
        ),
        (
            f"<text x='20' y='70' font-size='12' fill='{MUTED}'>A storyline counts under every good harmed in it, so the "
            f"slices add up to {n_slice_pairs}: the number in a slice is its storylines.</text>"
        ),
    ]
    foot = [
        (
            f"<text x='20' y='{HEIGHT - 14}' font-size='11' fill='{MUTED}'>Storylines rated for portrayal or not; central and "
            "secondary violations; harms by no one left out. Plain counts.</text>"
        )
    ]
    return (
        "\n".join(
            [
                *head,
                *_format_slices(table, n_with_violation),
                *_format_legend(table, n_with_violation),
                *foot,
                "</svg>",
            ]
        )
        + "\n"
    )


# ---- writing ----


def _plural(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


@dataclass(frozen=True, slots=True, kw_only=True)
class Totals:
    """The numbers of the README."""

    n_with_violation: int
    n_storylines: int
    n_not_rated: int
    n_no_one: int
    n_no_one_only: int
    n_not_coded: int
    n_slice_pairs: int
    n_good_pairs: int


def format_readme(totals: Totals) -> str:
    """The README of the analysis folder."""
    n_out = totals.n_storylines - totals.n_with_violation
    n_none = n_out - totals.n_no_one_only
    lines = [
        "# The goods the stories show violated",
        "",
        "Written by `code/analysis/violation_pie.py`; do not edit. Inputs: `../inputs/codings/works.csv`, `units.csv`",
        "and `conflicts.csv`; their runs and rules versions are in `../README.md`.",
        "",
        (
            f"- {totals.n_with_violation} of {totals.n_storylines} storylines show a good harmed by someone and condemned "
            f"(conflicts MV-<good>), {totals.n_not_rated} of them not rated for portrayal (they count: the curator, 2026-12-22). "
            f"The other {n_out}: {totals.n_no_one_only} whose only harm is by no one (NV, left out: the curator, 2026-12-22), "
            f"{n_none} with no violation."
        ),
        (
            f"- {_plural(totals.n_no_one, 'storyline shows', 'storylines show')} a harm by no one (NV); "
            f"{_plural(totals.n_not_coded, 'storyline', 'storylines')} of works whose conflicts were never coded left out."
        ),
        "- Violators not human (aliens, creatures) count. Keeping only the entries with a human among the violators",
        "  moved the angles by under 1 point and the legend's shares by up to 2.5 (welfare, 86% to 84%) on the codings",
        "  of 2026-12-22 (`runs/explore/violations/human_check.py`).",
        f"- A storyline counts once under each slice, so the slices add up to {totals.n_slice_pairs} storyline-slice pairs;",
        "  a slice's angle is its storylines over that sum, its share in the legend its storylines over the storylines",
        f"  with a violation. The {totals.n_good_pairs} storyline-good pairs are more: a storyline that harms two of the other",
        "  goods counts once in their slice. Central and secondary entries alike.",
        f"- Other goods, one slice: {', '.join(OTHER_GOODS)} (the curator, 2026-12-22, for the four smallest;",
        "  cleanliness, harmed by no storyline so far, with them).",
        "- Plain counts, not weighted by the draws (the curator, 2026-12-22).",
        "- `slice_counts.csv`: per slice, in the order of the pie. `good_counts.csv`: per good of the sheet, with its",
        "  slice. `violation_storylines.csv`: the storyline-good pairs, sorted by work, unit and good.",
    ]
    return "\n".join(lines) + "\n"


def run(*, codings: Path, out: Path) -> None:
    """Make the pairs, count the slices and goods, write the pie, the tables and the README."""
    storylines, n_not_coded = tension_sides.make_storylines(codings)
    violations = read_violations(codings / SOURCE)
    good_pairs = make_pairs(violations, storylines)
    if good_pairs.empty:
        msg = f"{codings}: no storyline shows a violation by someone"
        raise ValueError(msg)
    table = count_slices(good_pairs)
    n_with_violation = _count_storylines(good_pairs)
    n_no_one, n_no_one_only = count_no_one(violations, good_pairs)
    totals = Totals(
        n_with_violation=n_with_violation,
        n_storylines=len(storylines),
        n_not_rated=count_not_rated(good_pairs, storylines),
        n_no_one=n_no_one,
        n_no_one_only=n_no_one_only,
        n_not_coded=n_not_coded,
        n_slice_pairs=int(table["n_storylines"].sum()),
        n_good_pairs=len(good_pairs),
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "violation_pie.svg").write_text(
        format_chart_svg(table, n_with_violation=n_with_violation, n_storylines=len(storylines)),
        encoding="utf-8",
    )
    table.to_csv(out / "slice_counts.csv", index=False, lineterminator="\n")
    count_goods(good_pairs).to_csv(out / "good_counts.csv", index=False, lineterminator="\n")
    good_pairs.to_csv(out / "violation_storylines.csv", index=False, lineterminator="\n")
    (out / "README.md").write_text(format_readme(totals), encoding="utf-8")
    print(
        f"violations: {n_with_violation} of {len(storylines)} storylines; {n_not_coded} never coded left out"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(codings=args.codings, out=args.out)


if __name__ == "__main__":
    main()
