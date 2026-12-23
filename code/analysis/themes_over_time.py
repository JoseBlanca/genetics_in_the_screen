"""Themes of genetics fiction over time: the number of works per period, and the share of each period's
works that carry four themes, one panel per theme on a shared time axis, each with its events.

Population: every entry of the database in the scope of the draws (not a documentary; in the genetics
group with genetics as the plot's theme, or in the eugenics or nature-nurture group), coded or not.
Unit: the work; a series and its episodes are one work (as in the draws), dated by the earliest year
among them and carrying the union of their tags. Themes: the entries' thematic tags (AI-assigned, about
a third double-coded, none reviewed by the curator); "eugenics or nature vs nurture" is a work with
either tag (the curator, 2026-12-22). The themes are shown in the order of their peaks, each with its
events placed on the point of the period that contains them (the curator's choices, 2026-12-22; cloning's
2026-12-23). Plain counts.

Reads the population snapshot (`inputs/population.csv`, one row per entry). Writes:
- `themes_over_time.svg`: the chart;
- `themes_by_period.csv`: per period and theme, the works with the theme, the period's works, the share;
- `README.md`: what it counts and the decisions it rests on.

Run: uv run code/analysis/themes_over_time.py --population FILE --out DIR
"""

import argparse
import csv
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

NA = "not_applicable"
PENDING = "pending"
TYPES = ("film", "series", "episode")
EPISODE = "episode"
DOCUMENTARY = ("yes", "no")
GROUPS = frozenset({"genetics", "eugenics", "nature_nurture", "forensics"})  # works/schema: scope.groups
PROMINENCE = ("plot_theme", "mention", "not_applicable")  # works/schema: scope.prominence
# Why an entry is out of scope, in the order of the checks.
OUT_DOCUMENTARY, OUT_MENTION, OUT_NO_GROUP = (
    "documentary",
    "genetics only mentioned",
    "in no group of the site",
)
COLUMNS = ("imdb_id", "type", "year", "documentary", "groups", "prominence", "series_imdb_id", "themes")
# The thematic tags of the entries (works/schema): any other value is an error.
TAGS = frozenset(
    {
        "animal_experimentation",
        "bioweapon",
        "cloning",
        "de_extinction",
        "dna_identification",
        "donor_conception",
        "engineered_pathogens",
        "eugenics",
        "evolution",
        "gene_therapy",
        "genetic_discrimination",
        "genetic_disease",
        "genetic_engineering",
        "genetic_testing",
        "gmo",
        "heredity",
        "human_enhancement",
        "human_experimentation",
        "hybrids_chimeras",
        "mutants",
        "nature_nurture",
        "nazi",
        "pandemic",
        "post_apocalyptic",
        "real_science",
        "regeneration",
        "religion",
        "zombies",
    }
)
# The periods (the curator, 2026-12-22: start early, the decades before 1960 merged as too small):
# (name, first year).
PERIODS: tuple[tuple[str, int], ...] = (
    ("before 1960", 0),
    ("1960s", 1960),
    ("1970s", 1970),
    ("1980s", 1980),
    ("1990s", 1990),
    ("2000s", 2000),
    ("2010s", 2010),
    ("2020s", 2020),
)
EVENT_LINE = 13  # px between the labels of two events of a panel
SMALL_PERIOD = 20  # works; a period with fewer is drawn hollow (guessed, not measured)


@dataclass(frozen=True, slots=True)
class Event:
    """Something that happened in the world, marked on a theme's panel."""

    year: int
    label: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Theme:
    """A theme: the tags that give it, its colour, and the events marked on its panel, in time order."""

    key: str
    name: str
    tags: frozenset[str]
    colour: str
    events: tuple[Event, ...]


# In the order of their peaks, with their events (the curator, 2026-12-22). Cloning's events replace the
# first test-tube baby of 1978, which most of the decade's cloning works precede (the curator, 2026-12-23).
# Colours: the dataviz palette's categorical slots.
THEMES: tuple[Theme, ...] = (
    Theme(
        key="eugenics_or_nature_nurture",
        name="Eugenics or nature vs nurture",
        tags=frozenset({"eugenics", "nature_nurture"}),
        colour="#257de0",
        events=(Event(1946, "1946-47 Nuremberg Doctors' Trial"),),
    ),
    Theme(
        key="mutants",
        name="Mutants",
        tags=frozenset({"mutants"}),
        colour="#f2a600",
        events=(Event(1952, "1952 first H-bomb test"),),
    ),
    Theme(
        key="cloning",
        name="Cloning",
        tags=frozenset({"cloning"}),
        colour="#00b894",
        events=(
            Event(1971, "1971 Watson: “Moving Toward the Clonal Man”"),
            Event(1997, "1997 Dolly the sheep announced"),
        ),
    ),
    Theme(
        key="genetic_engineering",
        name="Genetic engineering",
        tags=frozenset({"genetic_engineering"}),
        colour="#f47230",
        events=(Event(1975, "1975 Asilomar: recombinant DNA reaches the news"),),
    ),
)


# ---- reading and selecting ----


def read_population(path: Path) -> pd.DataFrame:
    """The population snapshot: one row per entry; `groups` and `themes` as tuples, `year` as int."""
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [column for column in COLUMNS if column not in (reader.fieldnames or ())]
        if missing:
            msg = f"{path}: missing columns {missing}"
            raise ValueError(msg)
        records = list(reader)
    twice = sorted(i for i, n in Counter(record["imdb_id"] for record in records).items() if n > 1)
    if twice:
        msg = f"{path}: entries listed twice: {twice}"
        raise ValueError(msg)
    rows = []
    for record in records:
        where = f"{path}: entry {record['imdb_id']}"
        if not record["year"].isdigit():
            msg = f"{where}: year {record['year']!r} is not a year"
            raise ValueError(msg)
        if record["type"] not in TYPES:
            msg = f"{where}: type {record['type']!r} not in {list(TYPES)}"
            raise ValueError(msg)
        _check_closed(where, "documentary", record["documentary"], DOCUMENTARY)
        _check_closed(where, "prominence", record["prominence"], PROMINENCE)
        groups = tuple(record["groups"].split("|")) if record["groups"] else ()
        for group in groups:
            _check_closed(where, "group", group, GROUPS)
        if record["type"] == EPISODE and record["series_imdb_id"] == NA:
            msg = f"{where}: an episode without its series"
            raise ValueError(msg)
        themes = () if record["themes"] in {"", PENDING} else tuple(record["themes"].split("|"))
        unknown = sorted(set(themes) - TAGS)
        if unknown:
            msg = f"{where}: themes {unknown} not in the tags of the schema"
            raise ValueError(msg)
        rows.append(
            {
                "imdb_id": record["imdb_id"],
                "type": record["type"],
                "year": int(record["year"]),
                "documentary": record["documentary"],
                "groups": groups,
                "prominence": record["prominence"],
                "series_imdb_id": record["series_imdb_id"],
                "themes": themes,
                "tagged": record["themes"] != PENDING,
            }
        )
    return pd.DataFrame(rows)


def _check_closed(where: str, column: str, value: str, allowed: Sequence[str] | frozenset[str]) -> None:
    if value not in allowed:
        msg = f"{where}: {column} {value!r} not in {sorted(allowed)}"
        raise ValueError(msg)


def _is_in_scope(documentary: str, groups: Sequence[str], prominence: str) -> bool:
    """The draws' scope: not a documentary; genetics as the plot's theme, or eugenics or nature-nurture."""
    if documentary != "no":
        return False
    return (
        ("genetics" in groups and prominence == "plot_theme")
        or "eugenics" in groups
        or "nature_nurture" in groups
    )


def _get_reason_out(documentary: str, groups: Sequence[str]) -> str:
    """Why an entry out of scope is out."""
    if documentary == "yes":
        return OUT_DOCUMENTARY
    return OUT_MENTION if "genetics" in groups else OUT_NO_GROUP


def select_in_scope(population: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """The entries in scope, and the entries left out by reason. An entry in scope whose tags are
    pending is an error."""
    reasons = dict.fromkeys((OUT_DOCUMENTARY, OUT_MENTION, OUT_NO_GROUP), 0)
    if population.empty:
        return population, reasons
    keep = []
    for documentary, groups, prominence in zip(
        population["documentary"], population["groups"], population["prominence"], strict=True
    ):
        inside = _is_in_scope(documentary, groups, prominence)
        keep.append(inside)
        if not inside:
            reasons[_get_reason_out(documentary, groups)] += 1
    kept = population[keep].reset_index(drop=True)
    untagged = sorted(kept.loc[~kept["tagged"], "imdb_id"])
    if untagged:
        msg = f"entries in scope with their tags pending: {untagged}"
        raise ValueError(msg)
    return kept, reasons


def make_works(population: pd.DataFrame) -> pd.DataFrame:
    """One row per work (work, year, themes), sorted by work: a series and its episodes in scope
    together, dated by the earliest year among them, with the union of their tags."""
    work = [
        series if entry_type == EPISODE else imdb_id
        for imdb_id, entry_type, series in zip(
            population["imdb_id"], population["type"], population["series_imdb_id"], strict=True
        )
    ]
    grouped = population.assign(work=work).groupby("work", sort=True)
    return pd.DataFrame(
        {
            "work": list(grouped.groups),
            "year": grouped["year"].min().to_list(),
            "themes": [
                tuple(sorted({tag for tags in entry_tags for tag in tags}))
                for entry_tags in grouped["themes"].agg(tuple)
            ],
        }
    )


# ---- counting ----


def get_period(year: int) -> str:
    """The period that contains the year."""
    return [name for name, start in PERIODS if year >= start][-1]


def count_by_period(works: pd.DataFrame) -> pd.DataFrame:
    """One row per period and theme, in that order: the works with the theme, the period's works, and the
    share (three decimals; `not_applicable` for a period with no works)."""
    period = works["year"].map(get_period)
    rows = []
    for name, _ in PERIODS:
        in_period = works[period == name]
        for theme in THEMES:
            n_works = sum(1 for tags in in_period["themes"] if theme.tags & set(tags))
            share = f"{n_works / len(in_period):.3f}" if len(in_period) else NA
            rows.append(
                {
                    "period": name,
                    "theme": theme.key,
                    "n_works": n_works,
                    "n_period": len(in_period),
                    "share": share,
                }
            )
    return pd.DataFrame(rows)


# ---- drawing ----

FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
GREY = "#8a8984"
WIDTH, LEFT, RIGHT, TOP, PANEL, GAP = 790, 260, 60, 116, 96, 40
SHARE_MAX = 0.8  # the theme panels' common scale; a share above it is an error (widen the scale)
WORKS_SCALE_MIN, WORKS_SCALE_STEP = 400, 100  # the works panel's scale: at least 400, in steps of 100
INK, MUTED = "#1a1a1a", "#6b6b6b"
ROOM_ABOVE = 44  # pixels above a point an arrow from the top needs; with less it comes from below


def _calc_xs() -> list[float]:
    """The x of each period's point."""
    return [LEFT + 18 + j * (WIDTH - LEFT - RIGHT - 36) / (len(PERIODS) - 1) for j in range(len(PERIODS))]


def _format_panel(
    *,
    y0: float,
    title: str,
    subtitle: str,
    colour: str,
    values: Sequence[float],
    top: float,
    labels: Sequence[str],
    tips: Sequence[str],
    ticks: Sequence[tuple[float, str]],
    hollow: Sequence[bool],
) -> tuple[list[str], list[float]]:
    """A panel: its name, grid, filled line and labelled points; and the points' y."""
    xs = _calc_xs()
    parts = [
        (
            f"<text x='{LEFT - 44}' y='{y0 + PANEL / 2 - 2}' font-size='13.5' font-weight='600' text-anchor='end' "
            f"fill='{INK}'>{title}</text>"
        ),
        f"<text x='{LEFT - 44}' y='{y0 + PANEL / 2 + 14}' font-size='11' text-anchor='end' fill='{MUTED}'>{subtitle}</text>",
    ]
    for value, label in ticks:
        y = y0 + PANEL - value / top * PANEL
        parts.append(
            f"<line x1='{LEFT}' x2='{WIDTH - RIGHT}' y1='{y:.1f}' y2='{y:.1f}' stroke='#ececec'/>"
            f"<text x='{LEFT - 6}' y='{y + 3.5:.1f}' font-size='9.5' text-anchor='end' fill='#9a9a9a'>{label}</text>"
        )
    ys = [y0 + PANEL - min(v, top) / top * PANEL for v in values]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys, strict=True))
    parts.append(
        f"<path d='M {xs[0]:.1f} {y0 + PANEL:.1f} L {line.replace(' ', ' L ')} L {xs[-1]:.1f} {y0 + PANEL:.1f} Z' "
        f"fill='{colour}' fill-opacity='0.12'/>"
    )
    parts.append(
        f"<polyline points='{line}' fill='none' stroke='{colour}' stroke-width='2.4' stroke-linejoin='round'/>"
    )
    for x, y, label, tip, empty in zip(xs, ys, labels, tips, hollow, strict=True):
        fill, stroke = ("#ffffff", colour) if empty else (colour, "#ffffff")
        parts.append(
            f"<g><title>{tip}</title><circle cx='{x:.1f}' cy='{y:.1f}' r='4' fill='{fill}' stroke='{stroke}' "
            f"stroke-width='1.8'/></g>"
        )
        parts.append(
            f"<text x='{x:.1f}' y='{y - 8:.1f}' font-size='10' text-anchor='middle' fill='#4a4a4a'>{label}</text>"
        )
    return parts, ys


def _format_event(y0: float, ys: Sequence[float], event: Event, n_later: int) -> list[str]:
    """A dashed arrow onto the point of the event's period, its label beside it; from below when the
    point is near the panel's top. The label is raised a line for each later event of the panel, to
    stay clear of its label."""
    j = [name for name, _ in PERIODS].index(get_period(event.year))
    x, y_point = _calc_xs()[j], ys[j]
    raised = n_later * EVENT_LINE
    dash = "stroke='#3d3d3d' stroke-width='1.3' stroke-dasharray='3 2'"
    head = "fill='none' stroke='#3d3d3d' stroke-width='1.5'"
    label = f"font-size='11' font-style='italic' fill='#3d3d3d'>{event.label}</text>"
    if y_point - y0 < ROOM_ABOVE:
        bottom = y0 + PANEL
        return [
            f"<path d='M {x:.1f} {bottom:.1f} L {x:.1f} {y_point + 18:.1f}' {dash}/>",
            f"<path d='M {x - 4:.1f} {y_point + 22:.1f} L {x:.1f} {y_point + 15:.1f} L {x + 4:.1f} {y_point + 22:.1f}' {head}/>",
            f"<text x='{x + 6:.1f}' y='{bottom - 6 - raised:.1f}' {label}",
        ]
    return [
        f"<path d='M {x:.1f} {y0 - raised:.1f} L {x:.1f} {y_point - 20:.1f}' {dash}/>",
        f"<path d='M {x - 4:.1f} {y_point - 24:.1f} L {x:.1f} {y_point - 17:.1f} L {x + 4:.1f} {y_point - 24:.1f}' {head}/>",
        f"<text x='{x + 6:.1f}' y='{y0 - 2 - raised:.1f}' {label}",
    ]


def _get_n_period(table: pd.DataFrame) -> list[int]:
    periods = [name for name, _ in PERIODS]
    return (
        table.drop_duplicates("period").set_index("period")["n_period"].reindex(periods).astype(int).to_list()
    )


def _format_theme_panels(table: pd.DataFrame, n_period: Sequence[int]) -> tuple[list[str], float]:
    """The theme panels under the works panel, each with its events; and the bottom of the last."""
    periods = [name for name, _ in PERIODS]
    hollow = [n < SMALL_PERIOD for n in n_period]
    parts: list[str] = []
    y0 = TOP
    for theme in THEMES:
        y0 += PANEL + GAP
        rows = table[table["theme"] == theme.key].set_index("period").reindex(periods)
        shares = [float(share) if share != NA else 0.0 for share in rows["share"]]
        above = [period for period, share in zip(periods, shares, strict=True) if share > SHARE_MAX]
        if above:
            msg = f"{theme.key}: share above the scale ({SHARE_MAX:.0%}) in {above}"
            raise ValueError(msg)
        tips = [
            f"{theme.name}, {period}: {n_theme} of {n_works} works"
            for period, n_theme, n_works in zip(periods, rows["n_works"], n_period, strict=True)
        ]
        panel, ys = _format_panel(
            y0=y0,
            title=theme.name,
            subtitle="share of the period's works",
            colour=theme.colour,
            values=shares,
            top=SHARE_MAX,
            labels=[f"{share:.0%}" for share in shares],
            tips=tips,
            ticks=[(0, "0%"), (SHARE_MAX / 2, f"{SHARE_MAX / 2:.0%}"), (SHARE_MAX, f"{SHARE_MAX:.0%}")],
            hollow=hollow,
        )
        parts += panel
        for n_later, event in enumerate(reversed(theme.events)):
            parts += _format_event(y0, ys, event, n_later)
    return parts, y0 + PANEL


def _format_small_periods(periods: Sequence[str], n_period: Sequence[int]) -> str:
    small = [f"{period} ({n})" for period, n in zip(periods, n_period, strict=True) if n < SMALL_PERIOD]
    return f"periods of fewer than {SMALL_PERIOD} works, drawn hollow: {', '.join(small)}" if small else ""


def format_chart_svg(table: pd.DataFrame, n_works: int) -> str:
    """The chart: the works per period on top (grey), then one panel per theme on one scale."""
    periods = [name for name, _ in PERIODS]
    n_period = _get_n_period(table)
    top = max(WORKS_SCALE_MIN, (max(n_period) // WORKS_SCALE_STEP + 1) * WORKS_SCALE_STEP)
    parts, _ = _format_panel(
        y0=TOP,
        title="Works",
        subtitle="per period",
        colour=GREY,
        values=n_period,
        top=top,
        labels=[str(n) for n in n_period],
        tips=[f"{period}: {n} works" for period, n in zip(periods, n_period, strict=True)],
        ticks=[(0, "0"), (top / 2, f"{top // 2}"), (top, f"{top}")],
        hollow=[False] * len(periods),
    )
    panels, bottom = _format_theme_panels(table, n_period)
    parts += panels
    y_axis = bottom + 20
    parts += [
        f"<text x='{x:.1f}' y='{y_axis}' font-size='11.5' text-anchor='middle' fill='#4a4a4a'>"
        f"{period.replace('before ', 'pre-')}</text>"
        for x, period in zip(_calc_xs(), periods, strict=True)
    ]
    height = y_axis + 40
    notes = [
        (
            f"{n_works} works in scope (no documentaries, no works where genetics is only mentioned); a series counts "
            "once, dated by its earliest entry."
        ),
        "Themes are AI-assigned tags; a work can have several. Panels share one scale. Arrows: events, at their period.",
    ]
    small = _format_small_periods(periods, n_period)
    if small:
        notes.append(small[0].upper() + small[1:] + ".")
    head = [
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDTH}' height='{height:.0f}' viewBox='0 0 {WIDTH} {height:.0f}' {FONT}>",
        f"<rect width='{WIDTH}' height='{height:.0f}' fill='#ffffff'/>",
        f"<text x='20' y='32' font-size='19' font-weight='600' fill='{INK}'>Themes of genetics fiction over time</text>",
        *(
            f"<text x='20' y='{54 + 16 * i}' font-size='12' fill='#5c5c5c'>{note}</text>"
            for i, note in enumerate(notes)
        ),
    ]
    foot = [
        (
            f"<text x='20' y='{height - 12:.0f}' font-size='11' fill='#5c5c5c'>The last period runs to the latest "
            "year in the database. Eugenics or nature vs nurture: works with either tag.</text>"
        )
    ]
    return "\n".join([*head, *parts, *foot, "</svg>"]) + "\n"


# ---- writing ----


def format_readme(*, n_entries: int, left_out: dict[str, int], n_works: int, n_period: Sequence[int]) -> str:
    """The README of the analysis folder."""
    n_out = sum(left_out.values())
    documentaries = "documentary" if left_out[OUT_DOCUMENTARY] == 1 else "documentaries"
    small = _format_small_periods([name for name, _ in PERIODS], n_period)
    lines = [
        "# Themes of genetics fiction over time",
        "",
        "Written by `code/analysis/themes_over_time.py`; do not edit. Its input is `../inputs/population.csv`, a",
        "snapshot of every entry of the database (see `../manifest.json`).",
        "",
        (
            f"- {n_works} works from {n_entries} entries in scope, the draws' scope ({n_out} "
            f"{'entry' if n_out == 1 else 'entries'} out of scope: {left_out[OUT_DOCUMENTARY]} {documentaries}, "
            f"{left_out[OUT_MENTION]} with genetics only mentioned, {left_out[OUT_NO_GROUP]} in no group of the site)."
        ),
        "- The scope is applied to each entry, as in the draws; then a series and its episodes in scope are one",
        "  work, dated by the earliest year among them, with the union of their tags. An episode out of scope",
        "  neither dates its series nor adds its tags.",
        "- Themes: the entries' thematic tags (AI-assigned; about a third double-coded and agreed or adjudicated;",
        "  none reviewed by the curator). Eugenics or nature vs nurture: a work with either tag (the curator,",
        "  2026-12-22). A work can carry several themes, so the panels do not add up.",
        "- The whole database, not the coded sample: what the collection holds, not all fiction ever made.",
        "- Periods: the decades, those before 1960 merged" + (f"; {small}." if small else "."),
        "- Events (the curator, 2026-12-22; cloning's 2026-12-23), each on the point of its period: "
        + "; ".join(f"{theme.name}: {', '.join(event.label for event in theme.events)}" for theme in THEMES)
        + ".",
        "- `themes_by_period.csv`: one row per period and theme, in the order of the chart. Plain counts.",
    ]
    return "\n".join(lines) + "\n"


def run(*, population: Path, out: Path) -> None:
    """Read the population, count the works by period and theme, write the chart, the table, the README."""
    entries = read_population(population)
    in_scope, left_out = select_in_scope(entries)
    if in_scope.empty:
        msg = f"{population}: no entry in scope"
        raise ValueError(msg)
    works = make_works(in_scope)
    table = count_by_period(works)
    out.mkdir(parents=True, exist_ok=True)
    (out / "themes_over_time.svg").write_text(format_chart_svg(table, len(works)), encoding="utf-8")
    table.to_csv(out / "themes_by_period.csv", index=False, lineterminator="\n")
    (out / "README.md").write_text(
        format_readme(
            n_entries=len(in_scope), left_out=left_out, n_works=len(works), n_period=_get_n_period(table)
        ),
        encoding="utf-8",
    )
    print(f"themes over time: {len(works)} works from {len(in_scope)} entries; out of scope: {left_out}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--population", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(population=args.population, out=args.out)


if __name__ == "__main__":
    main()
