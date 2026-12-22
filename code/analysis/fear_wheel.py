"""What the storylines fear: a wheel of the fears and their warnings.

The fears group the warnings of the warnings sheet (docs/agent_docs/sheets/warnings/warnings.md §4),
as the curator decided on 2026-12-22 (`FEARS`). Hiding what genetics did (`B8`) is no fear of its
own: it hides the problems the other warnings show, so it is left out and counted in the README.

Unit: the rated storyline, as in the portrayal analysis (`storyline_portrayal.make_storylines`).
A storyline counts once under each warning it carries, and once under a fear when it carries any of
the fear's warnings. The wheel's angles are storyline-warning pairs, so a fear's segment is the sum
of its warnings'. Plain counts, not weighted by the draws.

Example of a warning: among the works whose genetics is the plot's theme (draw `prominence`
plot_theme) with a central entry of the warning that the work endorses, the one with most IMDb
votes, ties to the lower id; each work is used once, the warnings with fewest candidates first;
`other` gets none.

Reads `works.csv`, `units.csv`, `warnings.csv` of the codings tables, the two draws, and the IMDb
votes (`imdb_id`, `num_votes`; `not_found` ranks last). Writes to the output folder:

- `fear_wheel.svg`: pictograms of the large fears inside, a ring of the fears, a ring of their
  warnings, the warnings labelled outside with their counts and examples, a legend;
- `fear_counts.csv`: storylines per fear and their share of the rated storylines;
- `warning_counts.csv`: storylines per warning, its fear and its example;
- `README.md`: what it counts and the decisions it rests on.

Run: uv run code/analysis/fear_wheel.py --codings DIR --draws DIR --votes FILE --out DIR
"""

import argparse
import json
import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

import pandas as pd

import pictograms
import storyline_portrayal as storylines_of

NA = "not_applicable"
NOT_RATED = "not_rated"
PLOT_THEME = "plot_theme"
CENTRAL, ENDORSED, REJECTED = "central", "endorsed", "rejected"
WEIGHTS = ("central", "passing")
STANCES = ("endorsed", "open", "rejected")
VOTES_NOT_FOUND = "not_found"
PROMINENCE = ("plot_theme", "mention", "not_applicable")  # the draws' values
NO_EXAMPLE = "none"  # a warning with no candidate; `other` is not_applicable (no example asked)


@dataclass(frozen=True, slots=True, kw_only=True)
class Fear:
    """A group of warnings. `ring_name` is written on its segment in `ink` and `pictogram` drawn
    inside the wheel; both are "" for the fears too small to carry them (the curator, 2026-12-22)."""

    key: str
    name: str
    ring_name: str
    codes: tuple[str, ...]
    colour: str
    ink: str
    pictogram: str


# The fears, their warnings, short names and pictograms: the curator, 2026-12-22. Colours: the
# dataviz palette's categorical slots 1-7 in order, then gray.
FEARS: tuple[Fear, ...] = (
    Fear(
        key="bad_science",
        name="Science gone wrong",
        ring_name="BAD SCIENCE",
        codes=("A6", "A2", "B5", "B6", "B4", "A10"),
        colour="#257de0",
        ink="#ffffff",
        pictogram=pictograms.BAD_SCIENCE,
    ),
    Fear(
        key="oppression",
        name="A society ranked by genes",
        ring_name="OPPRESSION",
        codes=("B1", "B2", "B9", "C3", "B10", "C1", "B7", "D1", "D2", "A8"),
        colour="#f47230",
        ink="#ffffff",
        pictogram=pictograms.OPPRESSION,
    ),
    Fear(
        key="weapons",
        name="Biological weapons",
        ring_name="WEAPONS",
        codes=("A3", "A4", "B3"),
        colour="#00b894",
        ink="#ffffff",
        pictogram=pictograms.WEAPONS,
    ),
    Fear(
        key="altered_nature",
        name="Altered human nature",
        ring_name="ALTERED NATURE",
        codes=("A5", "C2", "C4"),
        colour="#f2a600",
        ink="#1a1a1a",  # white is too faint on this yellow
        pictogram=pictograms.ALTERED_NATURE,
    ),
    Fear(
        key="creation_rebels",
        name="The creation turns against us",
        ring_name="CREATION REBELS",
        codes=("A1", "A7", "A9"),
        colour="#ee7fac",
        ink="#ffffff",
        pictogram=pictograms.CREATION_REBELS,
    ),
    Fear(
        key="defying_death",
        name="Defying death",
        ring_name="",
        codes=("C5",),
        colour="#008a17",
        ink="#ffffff",
        pictogram="",
    ),
    Fear(
        key="fear_of_science",
        name="Fear turned on science",
        ring_name="",
        codes=("D3",),
        colour="#6a4ce2",
        ink="#ffffff",
        pictogram="",
    ),
    Fear(
        key="other",
        name="Other warnings",
        ring_name="",
        codes=("other",),
        colour="#8a8984",
        ink="#ffffff",
        pictogram="",
    ),
)
COVER_UP = "B8"  # hiding what genetics did: left out, it hides the problems shown (the curator, 2026-12-22)
OTHER = "other"
FEAR_OF = {code: fear.key for fear in FEARS for code in fear.codes}
FEAR_BY_KEY = {fear.key: fear for fear in FEARS}
CODES = frozenset((*FEAR_OF, COVER_UP))

# Short names of the warnings for the figure, from the sheet's sentences.
SHORT = {
    "A1": "Created creatures escape and kill",
    "A2": "Made germs escape and spread",
    "A3": "Germs made into weapons",
    "A4": "Weapons that pick victims by their genes",
    "A5": "People turned into monsters",
    "A6": "Made beings are flawed, sicken or die young",
    "A7": "Creations turn on their makers",
    "A8": "A superior kind rules or replaces us",
    "A9": "Powers too dangerous for others",
    "A10": "Altered food with hidden harm",
    "B1": "People bred to serve the powerful",
    "B2": "Some decide who is fit to be born or live",
    "B3": "People made into weapons and soldiers",
    "B4": "People made as property or spare parts",
    "B5": "Experiments without consent",
    "B6": "Genes and bodies taken and used",
    "B7": "Genetic data used to sort and track",
    "B9": "Women made to bear children for a plan",
    "B10": "Made 'normal' by removing who they are",
    "C1": "Labelled born bad",
    "C2": "Copies with no self of their own",
    "C3": "Children made into products",
    "C4": "Family ties confused or broken",
    "C5": "Death abolished, the dead brought back",
    "D1": "Hating the made or different",
    "D2": "Families reject a member",
    "D3": "People turn on science",
    "other": "Warnings outside the list",
}

type Counts = dict[str, int]


# ---- reading ----


def _read_csv(path: Path, columns: Sequence[str], sep: str = ",") -> pd.DataFrame:
    table = pd.read_csv(path, dtype=str, keep_default_na=False, sep=sep)
    missing = [column for column in columns if column not in table.columns]
    if missing:
        msg = f"{path}: missing columns {missing}"
        raise ValueError(msg)
    return table[list(columns)]


def _check_values(
    table: pd.DataFrame, column: str, allowed: Sequence[str] | frozenset[str], path: Path
) -> None:
    bad = table[~table[column].isin(allowed)]
    if not bad.empty:
        first = bad.iloc[0]
        msg = f"{path}: work {first['imdb_id']}, unit {first['unit']}: {column} {first[column]!r} not in {sorted(allowed)}"
        raise ValueError(msg)


def read_warnings(path: Path) -> pd.DataFrame:
    """warnings.csv: one row per warning entry, its storyline, weight and stance."""
    warnings = _read_csv(path, ("imdb_id", "unit", "warning", "weight", "stance"))
    _check_values(warnings, "warning", CODES, path)
    _check_values(warnings, "weight", WEIGHTS, path)
    _check_values(warnings, "stance", STANCES, path)
    return warnings


def read_votes(path: Path) -> dict[str, int]:
    """IMDb votes by work; `not_found` is 0, so it ranks last."""
    votes = _read_csv(path, ("imdb_id", "num_votes"), sep="\t")
    out: dict[str, int] = {}
    for imdb_id, value in zip(votes["imdb_id"], votes["num_votes"], strict=True):
        if value != VOTES_NOT_FOUND and not value.isdigit():
            msg = f"{path}: work {imdb_id}: num_votes {value!r} is neither a count nor {VOTES_NOT_FOUND}"
            raise ValueError(msg)
        out[imdb_id] = 0 if value == VOTES_NOT_FOUND else int(value)
    return out


def read_prominence(draws: Path) -> dict[str, str]:
    """Each drawn work's prominence of genetics, from every draw in the folder; a work drawn twice
    must agree."""
    prominence: dict[str, str] = {}
    for path in sorted(draws.glob("*.json")):
        with path.open(encoding="utf-8") as handle:
            for work in json.load(handle)["works"]:
                if work["prominence"] not in PROMINENCE:
                    msg = f"{path}: work {work['imdb_id']}: prominence {work['prominence']!r} not in {list(PROMINENCE)}"
                    raise ValueError(msg)
                seen = prominence.setdefault(work["imdb_id"], work["prominence"])
                if seen != work["prominence"]:
                    msg = f"{path}: work {work['imdb_id']}: prominence {work['prominence']!r}, {seen!r} in another draw"
                    raise ValueError(msg)
    return prominence


def _read_titles(path: Path) -> dict[str, str]:
    works = _read_csv(path, ("imdb_id", "title", "year"))
    return {
        i: f"{title} ({year})"
        for i, title, year in zip(works["imdb_id"], works["title"], works["year"], strict=True)
    }


# ---- counting ----


def select_rated(warnings: pd.DataFrame, storylines: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """The warning entries of rated storylines, and how many entries of storylines not rated were left
    out. An entry of a storyline that is not in the storylines is an error."""
    keyed = warnings.merge(
        storylines, on=["imdb_id", "unit"], how="left", validate="many_to_one", indicator=True
    )
    unmatched = keyed[keyed["_merge"] != "both"]
    if not unmatched.empty:
        msg = f"warnings of storylines not coded: {sorted(set(zip(unmatched['imdb_id'], unmatched['unit'], strict=True)))}"
        raise ValueError(msg)
    rated = keyed["portrayal"] != NOT_RATED
    return warnings[rated.to_numpy()].reset_index(drop=True), int((~rated).sum())


def select_held(warnings: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """The warning entries the story does not reject (a rejected warning is shown unfounded: no fear;
    the curator, 2026-12-22), and how many were left out."""
    rejected = warnings["stance"] == REJECTED
    return warnings[~rejected].reset_index(drop=True), int(rejected.sum())


def _shown(warnings: pd.DataFrame) -> pd.DataFrame:
    return warnings[warnings["warning"] != COVER_UP]


def count_warnings(warnings: pd.DataFrame) -> Counts:
    """Storylines per warning (each storyline once per warning), the cover-up left out."""
    pairs = _shown(warnings)[["imdb_id", "unit", "warning"]].drop_duplicates()
    return {str(code): int(n) for code, n in pairs.groupby("warning").size().sort_index().items()}


def count_fears(warnings: pd.DataFrame) -> Counts:
    """Storylines per fear (each storyline once per fear), every fear listed."""
    shown = _shown(warnings).assign(fear=lambda t: t["warning"].map(FEAR_OF))
    per = shown[["imdb_id", "unit", "fear"]].drop_duplicates().groupby("fear").size()
    return {fear.key: int(per.get(fear.key, 0)) for fear in FEARS}


def _count_storylines(warnings: pd.DataFrame, code: str) -> int:
    return warnings.loc[warnings["warning"] == code, ["imdb_id", "unit"]].drop_duplicates().shape[0]


def find_examples(
    warnings: pd.DataFrame, prominence: Mapping[str, str], votes: Mapping[str, int]
) -> dict[str, str]:
    """For each warning but `other` and the cover-up, the example work (see the module's docstring);
    a warning with no candidate has none. A candidate missing from the draws or the votes is an error."""
    strong = warnings[(warnings["weight"] == CENTRAL) & (warnings["stance"] == ENDORSED)]
    missing = sorted(set(strong["imdb_id"]) - set(prominence)) or sorted(set(strong["imdb_id"]) - set(votes))
    if missing:
        msg = f"works with a central endorsed warning but no prominence in the draws or no IMDb votes: {missing}"
        raise ValueError(msg)
    strong = strong[strong["imdb_id"].map(prominence) == PLOT_THEME]
    candidates = {
        code: sorted(set(group["imdb_id"]), key=lambda work: (-votes[work], work))
        for code, group in strong.groupby("warning")
        if code not in {OTHER, COVER_UP}
    }
    examples: dict[str, str] = {}
    for code in sorted(candidates, key=lambda c: (len(candidates[c]), c)):
        free = [i for i in candidates[code] if i not in examples.values()]
        if free:
            examples[str(code)] = str(free[0])
    return dict(sorted(examples.items()))


# ---- drawing ----

CX, CY, WIDTH = 640, 470, 1280
R_DISC, R_FEAR0, R_FEAR1, R_WARN0, R_WARN1 = 212, 216, 250, 254, 284
BADGE_MAX, BADGE_MIN, RIM = 58, 17, 12  # badge radius of the largest fear, the floor, room to the disc's edge
LABEL_LINE = 30  # height of a warning's label, two lines
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"


def _pt(r: float, a: float) -> tuple[float, float]:
    return CX + r * math.sin(a), CY - r * math.cos(a)


def _arc(r0: float, r1: float, a0: float, a1: float) -> str:
    """A ring segment between radii r0 and r1, from angle a0 to a1 (radians, clockwise from 12)."""
    large = 1 if a1 - a0 > math.pi else 0
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = _pt(r1, a0), _pt(r1, a1), _pt(r0, a1), _pt(r0, a0)
    return (
        f"M {x0:.2f} {y0:.2f} A {r1:.2f} {r1:.2f} 0 {large} 1 {x1:.2f} {y1:.2f} "
        f"L {x2:.2f} {y2:.2f} A {r0:.2f} {r0:.2f} 0 {large} 0 {x3:.2f} {y3:.2f} Z"
    )


def _mix(colour: str, towards_white: float) -> str:
    rgb = [int(colour[i : i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(c + (255 - c) * towards_white):02x}" for c in rgb)


def _escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def calc_label_tops(items: Sequence[tuple[float, float]], low: float, high: float) -> list[float]:
    """Tops of labels (wanted centre, height), in order, that do not overlap, kept within `low` and
    `high` where there is room."""
    tops: list[float] = []
    previous = low
    for centre, height in items:
        top = max(centre - height / 2, previous)
        tops.append(top)
        previous = top + height
    excess = previous - high
    for i in range(len(tops) - 1, -1, -1):
        if excess <= 0:
            break
        room = tops[i] - (tops[i - 1] + items[i - 1][1]) if i else tops[0] - low
        shift = min(excess, max(room, 0))
        for j in range(i, len(tops)):
            tops[j] -= shift
        excess -= shift
    return tops


def calc_badge_angles(targets: Sequence[float], radii: Sequence[float]) -> list[float]:
    """Angles near the targets, in their circular order, at which badges pushed out to the disc's rim
    do not touch: neighbours that overlap are pushed apart, and each is pulled back to its target."""
    order = sorted(range(len(targets)), key=lambda k: targets[k])
    angles = [targets[k] for k in order]
    sizes = [radii[k] for k in order]
    reach = [R_DISC - r - RIM for r in sizes]
    n = len(angles)

    def needed(a: int, b: int) -> float:
        return 2 * math.asin(min(1.0, (sizes[a] + sizes[b] + 10) / (2 * min(reach[a], reach[b]))))

    for _ in range(3000):  # converges in far fewer; fixed so the output is deterministic
        for a in range(n):  # pull towards the target first, so the last step is a push apart
            angles[a] += 0.002 * math.remainder(targets[order[a]] - angles[a], 2 * math.pi)
        for a in range(n if n > 1 else 0):
            b = (a + 1) % n
            gap = angles[b] - angles[a] + (2 * math.pi if b == 0 else 0)
            deficit = needed(a, b) - gap
            if deficit > 0:
                angles[a] -= deficit / 2
                angles[b] += deficit / 2
    placed = [0.0] * n
    for position, k in enumerate(order):
        placed[k] = angles[position]
    return placed


@dataclass(frozen=True, slots=True, kw_only=True)
class Segment:
    """A fear's segment, and its warnings' (code, start, end); angles in radians clockwise from 12."""

    fear: str
    start: float
    end: float
    warnings: tuple[tuple[str, float, float], ...]


def calc_segments(warnings: Counts) -> tuple[Segment, ...]:
    """The fears' segments in FEARS order, by storyline-warning pairs; a fear's segment is the sum of its
    warnings', largest first; fears with no storylines are left out."""
    total = sum(warnings.values())
    segments: list[Segment] = []
    angle = 0.0
    for fear in FEARS:
        codes = sorted((c for c in fear.codes if warnings.get(c, 0)), key=lambda c: (-warnings[c], c))
        if not codes:
            continue
        start = angle
        parts: list[tuple[str, float, float]] = []
        for code in codes:
            stop = angle + 2 * math.pi * warnings[code] / total
            parts.append((code, angle, stop))
            angle = stop
        segments.append(Segment(fear=fear.key, start=start, end=angle, warnings=tuple(parts)))
    return tuple(segments)


def _format_segments(
    segments: Sequence[Segment],
    warnings: Counts,
    fears: Counts,
    examples: Mapping[str, str],
    titles: Mapping[str, str],
) -> list[str]:
    parts: list[str] = []
    for segment in segments:
        fear = FEAR_BY_KEY[segment.fear]
        parts.append(
            f"<g><title>{_escape(fear.name)}: {fears[fear.key]} storylines</title>"
            f"<path d='{_arc(R_FEAR0, R_FEAR1, segment.start + 0.004, segment.end - 0.004)}' fill='{fear.colour}'/></g>"
        )
        for j, (code, start, stop) in enumerate(segment.warnings):
            example = f" · e.g. {_escape(titles[examples[code]])}" if code in examples else ""
            parts.append(
                f"<g><title>{_escape(SHORT[code])}: {warnings[code]} storylines{example}</title>"
                f"<path d='{_arc(R_WARN0, R_WARN1, start + 0.003, stop - 0.003)}' "
                f"fill='{_mix(fear.colour, 0.3 if j % 2 == 0 else 0.55)}'/></g>"
            )
    return parts


def _plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def format_wheel_svg(
    *,
    warnings: Counts,
    fears: Counts,
    examples: Mapping[str, str],
    titles: Mapping[str, str],
    n_storylines: int,
    n_cover_up: int,
) -> str:
    """The wheel: angles by storyline-warning pairs; fears with no storylines are left out."""
    segments = calc_segments(warnings)
    mid = {segment.fear: (segment.start + segment.end) / 2 for segment in segments}
    marks = [(code, (start + stop) / 2) for segment in segments for code, start, stop in segment.warnings]
    parts = _format_segments(segments, warnings, fears, examples, titles)
    parts.append(f"<circle cx='{CX}' cy='{CY}' r='{R_DISC}' fill='#fafafa'/>")
    parts += format_ring_names(mid)
    parts += _format_badges(mid, fears)
    parts.append(
        f"<text x='{CX}' y='{CY - 6}' font-size='15' font-weight='600' text-anchor='middle' fill='#1a1a1a'>What the</text>"
    )
    parts.append(
        f"<text x='{CX}' y='{CY + 12}' font-size='15' font-weight='600' text-anchor='middle' fill='#1a1a1a'>stories fear</text>"
    )
    labels, bottom = _format_labels(marks, warnings, examples, titles)
    parts += labels
    legend_top = max(CY + R_WARN1 + 50, bottom) + 30
    parts += _format_legend(fears, n_storylines, legend_top)
    height = legend_top + 2 * 24 + 60
    notes = (
        (
            f"{n_storylines} rated storylines; angles: storylines carrying each warning (a storyline counts under every "
            "warning and fear it has, so the shares add to more than 100%)."
        ),
        (
            "Examples: a well-known work (IMDb votes) whose genetics is the plot's theme, with the warning central and "
            "endorsed; each work named once."
        ),
        f"Not shown: hiding what genetics did ({_plural(n_cover_up, 'storyline')}), a cover-up of the problems shown. Plain counts.",
    )
    foot = [
        f"<text x='120' y='{height - 42 + 14 * i}' font-size='11' fill='#5c5c5c'>{_escape(note)}</text>"
        for i, note in enumerate(notes)
    ]
    head = [
        (
            f"<svg xmlns='http://www.w3.org/2000/svg' width='{WIDTH}' height='{height:.0f}' "
            f"viewBox='0 0 {WIDTH} {height:.0f}' {FONT}>"
        ),
        f"<rect width='{WIDTH}' height='{height:.0f}' fill='#ffffff'/>",
    ]
    return "\n".join([*head, *parts, *foot, "</svg>"]) + "\n"


def format_ring_names(mid: Mapping[str, float]) -> list[str]:
    """The short names along the large fears' segments; on the lower half the text runs anticlockwise
    so that it reads upright."""
    parts: list[str] = []
    half = 0.9  # radians of arc the text may run along
    for fear in FEARS:
        if not fear.ring_name or fear.key not in mid:
            continue
        m = mid[fear.key]
        bottom = math.cos(m) < 0
        r = (R_FEAR0 + R_FEAR1) / 2 + (5 if bottom else -5)
        (x0, y0), (x1, y1) = (
            (_pt(r, m + half), _pt(r, m - half)) if bottom else (_pt(r, m - half), _pt(r, m + half))
        )
        parts.append(
            f"<path id='ring_{fear.key}' d='M {x0:.2f} {y0:.2f} A {r:.2f} {r:.2f} 0 0 {0 if bottom else 1} "
            f"{x1:.2f} {y1:.2f}' fill='none'/>"
        )
        parts.append(
            f"<text font-size='14' font-weight='700' letter-spacing='1.5' fill='{fear.ink}'>"
            f"<textPath href='#ring_{fear.key}' startOffset='50%' text-anchor='middle'>{fear.ring_name}</textPath></text>"
        )
    return parts


def calc_badge_radii(storylines: Sequence[int]) -> tuple[float, ...]:
    """Badge radii: area proportional to the storylines, the largest BADGE_MAX, none below BADGE_MIN."""
    largest = max(storylines)
    return tuple(max(BADGE_MAX * math.sqrt(n_storylines / largest), BADGE_MIN) for n_storylines in storylines)


def _format_badges(mid: Mapping[str, float], fears: Counts) -> list[str]:
    """The pictograms, each on a disc whose area is proportional to its fear's storylines (with a
    floor so it stays readable), near the rim at its fear's angle."""
    shown = [fear for fear in FEARS if fear.pictogram and fear.key in mid]
    if not shown:
        return []
    radii = calc_badge_radii(tuple(fears[fear.key] for fear in shown))
    angles = calc_badge_angles([mid[fear.key] for fear in shown], radii)
    parts = []
    for fear, angle, radius in zip(shown, angles, radii, strict=True):
        x, y = _pt(R_DISC - radius - RIM, angle)
        scale = 2 * radius * 0.74 / 100
        parts.append(
            f"<g class='pictogram'><circle cx='{x:.1f}' cy='{y:.1f}' r='{radius:.1f}' fill='{_mix(fear.colour, 0.82)}' "
            f"stroke='{fear.colour}' stroke-width='2.5'/>"
            f"<g transform='translate({x - 50 * scale:.2f},{y - 50 * scale:.2f}) scale({scale:.4f})'>{fear.pictogram}</g></g>"
        )
    return parts


def _format_labels(
    marks: Sequence[tuple[str, float]],
    warnings: Counts,
    examples: Mapping[str, str],
    titles: Mapping[str, str],
) -> tuple[list[str], float]:
    """The warnings' labels outside the wheel, on its side, spread so they do not overlap, with leader
    lines; and the bottom of the lowest label."""
    parts: list[str] = []
    bottom = 0.0
    for side in (1, -1):
        items = sorted(
            (
                (CY - (R_WARN1 + 24) * math.cos(m), code, m)
                for code, m in marks
                if (math.sin(m) >= 0) == (side == 1)
            )
        )
        if not items:
            continue
        tops = calc_label_tops([(y, LABEL_LINE) for y, _, _ in items], 40, 2 * CY + 60)
        bottom = max(bottom, tops[-1] + LABEL_LINE)
        anchor = "start" if side == 1 else "end"
        x = CX + side * (R_WARN1 + 70)
        for (_, code, m), top in zip(items, tops, strict=True):
            (x0, y0), (x1, y1), y = _pt(R_WARN1 + 2, m), _pt(R_WARN1 + 16, m), top + 12
            parts.append(
                f"<path d='M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f} L {x - side * 6:.1f} {y - 4:.1f}' "
                "fill='none' stroke='#a8a8a8' stroke-width='1'/>"
            )
            parts.append(
                f"<text x='{x}' y='{y:.1f}' text-anchor='{anchor}' font-size='12.5' fill='#1a1a1a'>"
                f"{_escape(SHORT[code])} <tspan fill='#6b6b6b'>{warnings[code]}</tspan></text>"
            )
            if code in examples:
                parts.append(
                    f"<text x='{x}' y='{y + 14:.1f}' text-anchor='{anchor}' font-size='11' font-style='italic' "
                    f"fill='#5c5c5c'>{_escape(titles[examples[code]])}</text>"
                )
    return parts, bottom


def _format_legend(fears: Counts, n_storylines: int, top: float) -> list[str]:
    parts: list[str] = []
    columns = 4
    for i, fear in enumerate(FEARS):
        x, y = 120 + (i % columns) * 270, top + (i // columns) * 24
        n = fears[fear.key]
        parts.append(f"<rect x='{x}' y='{y - 11}' width='14' height='14' rx='3' fill='{fear.colour}'/>")
        parts.append(
            f"<text x='{x + 20}' y='{y}' font-size='12.5' fill='#1a1a1a'>{_escape(fear.name)} "
            f"<tspan fill='#6b6b6b'>{n} ({n / n_storylines:.0%})</tspan></text>"
        )
    return parts


# ---- writing ----


def format_readme(
    *,
    n_storylines: int,
    n_dropped: int,
    n_rejected: int,
    n_cover_up: int,
    n_no_warning: int,
    n_only_cover_up: int,
    fears: Counts,
) -> str:
    """The README of the analysis folder."""
    dropped = "warning" if n_dropped == 1 else "warnings"
    stories = "storyline" if n_cover_up == 1 else "storylines"
    lines = [
        "# What the storylines fear",
        "",
        "Written by `code/analysis/fear_wheel.py`; do not edit. The inputs, their runs and rules versions are in",
        "`../README.md` and `../manifest.json`.",
        "",
        f"- {n_storylines} rated storylines (the unit, as in `../portrayal/`); {n_dropped} {dropped} of storylines",
        "  not rated left out.",
        "- The fears group the warnings of the warnings sheet (the curator, 2026-12-22); `warning_counts.csv` gives",
        "  each warning's fear. A storyline counts once under each warning it carries and once under each fear, so",
        "  the shares add to more than 100%. The warnings outside the list (`other`) count as one warning.",
        f"- {_plural(n_rejected, 'warning')} the story rejects (shows unfounded) left out: no fear (the curator,",
        "  2026-12-22).",
        (
            f"- {n_no_warning + n_only_cover_up} rated storylines carry no warning shown: {n_no_warning} have none, "
            f"{n_only_cover_up} only the cover-up."
        ),
        f"- Not shown: the cover-up (B8): {n_cover_up} {stories}. It hides the problems the other warnings show.",
        "- Examples: among works whose genetics is the plot's theme, with the warning central and endorsed, the most",
        "  IMDb votes (`../inputs/votes.tsv`); each work once, the warnings with fewest candidates first.",
        "- The pictograms are drawn for this project (`code/analysis/pictograms.py`); defying death, fear turned on",
        "  science and the other warnings have none, and no name on their segment (the curator, 2026-12-22).",
        "- `fear_counts.csv` is in the order of the fears below; `warning_counts.csv` is sorted by code as text;",
        "  its `example` is `none` when no work qualifies and `not_applicable` for `other`.",
        "- Plain counts, not weighted by the draws (how to combine the two draws is not decided).",
        "",
        "| fear | storylines |",
        "|---|---|",
        *(f"| {fear.name} | {fears[fear.key]} |" for fear in FEARS),
    ]
    return "\n".join(lines) + "\n"


def run(*, codings: Path, draws: Path, votes: Path, out: Path) -> None:
    """Read the inputs, count, pick the examples and write the wheel, the tables and the README."""
    storylines = storylines_of.make_storylines(
        storylines_of.read_works(codings / "works.csv"), storylines_of.read_units(codings / "units.csv")
    )
    rated_storylines = storylines[storylines["portrayal"] != NOT_RATED]
    if rated_storylines.empty:
        msg = f"{codings}: no storyline is rated"
        raise ValueError(msg)
    rated_warnings, n_dropped = select_rated(read_warnings(codings / "warnings.csv"), storylines)
    warnings, n_rejected = select_held(rated_warnings)
    warning_counts, fear_counts = count_warnings(warnings), count_fears(warnings)
    examples = find_examples(warnings, read_prominence(draws), read_votes(votes))
    n_cover_up = _count_storylines(warnings, COVER_UP)
    n_storylines = len(rated_storylines)
    rated_keys = set(zip(rated_storylines["imdb_id"], rated_storylines["unit"], strict=True))
    with_warning = set(zip(warnings["imdb_id"], warnings["unit"], strict=True))
    shown = _shown(warnings)
    with_shown = set(zip(shown["imdb_id"], shown["unit"], strict=True))
    out.mkdir(parents=True, exist_ok=True)
    svg = format_wheel_svg(
        warnings=warning_counts,
        fears=fear_counts,
        examples=examples,
        titles=_read_titles(codings / "works.csv"),
        n_storylines=n_storylines,
        n_cover_up=n_cover_up,
    )
    (out / "fear_wheel.svg").write_text(svg, encoding="utf-8")
    pd.DataFrame(
        [
            {
                "fear": fear.key,
                "name": fear.name,
                "n_storylines": fear_counts[fear.key],
                "share": f"{fear_counts[fear.key] / n_storylines:.3f}",
            }
            for fear in FEARS
        ]
    ).to_csv(out / "fear_counts.csv", index=False, lineterminator="\n")
    pd.DataFrame(
        [
            {
                "warning": code,
                "fear": FEAR_OF[code],
                "n_storylines": n,
                "example": examples.get(code, NA if code == OTHER else NO_EXAMPLE),
            }
            for code, n in warning_counts.items()
        ]
    ).to_csv(out / "warning_counts.csv", index=False, lineterminator="\n")
    (out / "README.md").write_text(
        format_readme(
            n_storylines=n_storylines,
            n_dropped=n_dropped,
            n_rejected=n_rejected,
            n_cover_up=n_cover_up,
            n_no_warning=len(rated_keys - with_warning),
            n_only_cover_up=len(with_warning - with_shown),
            fears=fear_counts,
        ),
        encoding="utf-8",
    )
    print(f"fears: {fear_counts}; {n_storylines} rated storylines; cover-up {n_cover_up}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    parser.add_argument("--draws", type=Path, required=True)
    parser.add_argument("--votes", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(codings=args.codings, draws=args.draws, votes=args.votes, out=args.out)


if __name__ == "__main__":
    main()
