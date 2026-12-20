"""The kinds of main scientist in each plot group.

Crosses two groupings: the main scientists by kind (ruthless, caring, haunted;
`results/practitioners/groups/members.csv`) and the stories by plot (the creature, breeding people,
bad blood, the germ; `results/plots/groups/members.csv`). A person's storylines are those of their
practitioner coding (`runs/codification/practitioners_trial2/settled/`). Each person has one vote,
shared equally among their storylines that were grouped, as in the practitioner counts (the curator,
2026-12-20; docs/rulings.md, "Analysis of the pilot", 10). A person in no grouped storyline (their
stories were too thin to group) is left out and counted.

Writes to `results/plots/`:

- `kinds_by_plot.csv`: the votes and people of each kind in each plot;
- `kinds_by_plot.svg`: the same as bands from the kinds to the plots.

This is analysis: nothing here goes into the coding (the curator, 2026-12-20).

Run: uv run code/analysis/kinds_by_plot.py [--kinds FILE] [--plots FILE] [--codings DIR] [--out DIR]
"""

import argparse
import csv
import json
from collections import defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KINDS = ROOT / "results" / "practitioners" / "groups" / "members.csv"
PLOTS = ROOT / "results" / "plots" / "groups" / "members.csv"
CODINGS = ROOT / "runs" / "codification" / "practitioners_trial2" / "settled"
OUT = ROOT / "results" / "plots"

type Key = tuple[str, str]  # imdb_id with a participant, or with a storyline


class Kind(StrEnum):
    """The curator's names, 2026-12-20."""

    RUTHLESS = "ruthless"
    CARING = "caring"
    HAUNTED = "haunted"


NOT_GROUPED = "not_grouped"  # main scientists with too few traits shown to group (practitioner_groups.py)


class Plot(StrEnum):
    """The curator's names, 2026-12-20."""

    CREATURE = "creature"
    BREEDING = "breeding_people"
    BAD_BLOOD = "bad_blood"
    GERM = "germ"


# plot_groups.py numbers the groups from the largest; the names were given to that numbering
# (the curator, 2026-12-20, four groups of 75, 19, 16 and 10 stories).
PLOT_BY_GROUP = {"1": Plot.CREATURE, "2": Plot.BREEDING, "3": Plot.BAD_BLOOD, "4": Plot.GERM}
PLOT_SIZES = {Plot.CREATURE: 75, Plot.BREEDING: 19, Plot.BAD_BLOOD: 16, Plot.GERM: 10}

KIND_LABELS = {Kind.RUTHLESS: "Ruthless", Kind.CARING: "Caring", Kind.HAUNTED: "Haunted"}
PLOT_LABELS = {
    Plot.CREATURE: "The creature",
    Plot.BREEDING: "Breeding people",
    Plot.BAD_BLOOD: "Bad blood",
    Plot.GERM: "The germ",
}
# The first three slots of the dataviz reference palette, validated together on a light surface.
KIND_COLOURS = {Kind.RUTHLESS: "#257de0", Kind.CARING: "#f47230", Kind.HAUNTED: "#00b894"}
PLOT_COLOUR = "#8a8984"
INK = "#1d1f23"
INK_SECONDARY = "#5c5e63"


@dataclass(frozen=True, slots=True, kw_only=True)
class Person:
    imdb_id: str
    participant: str
    name: str
    kind: Kind

    @property
    def key(self) -> Key:
        return (self.imdb_id, self.participant)


def _parse[T: (Kind, Plot)](kind: type[T], text: str, where: str) -> T:
    try:
        return kind(text)
    except ValueError as err:
        message = f"{where}: unknown {kind.__name__.lower()} {text!r}"
        raise ValueError(message) from err


def read_people(path: Path) -> tuple[Person, ...]:
    """The main scientists given a kind; those not grouped are skipped."""
    with path.open(encoding="utf-8", newline="") as file:
        return tuple(
            Person(
                imdb_id=row["imdb_id"],
                participant=row["participant"],
                name=row["name"],
                kind=_parse(Kind, row["group"], f"{path}, row {number}"),
            )
            for number, row in enumerate(csv.DictReader(file), start=2)
            if row["group"] != NOT_GROUPED
        )


def read_plots(path: Path) -> frozendict[Key, Plot]:
    plots: dict[Key, Plot] = {}
    sizes: defaultdict[Plot, int] = defaultdict(int)
    with path.open(encoding="utf-8", newline="") as file:
        for number, row in enumerate(csv.DictReader(file), start=2):
            if row["group"] not in PLOT_BY_GROUP:
                message = f"{path}, row {number}: unknown group {row['group']!r}"
                raise ValueError(message)
            plot = PLOT_BY_GROUP[row["group"]]
            plots[row["imdb_id"], row["story"]] = plot
            sizes[plot] += 1
    if sizes != PLOT_SIZES:
        message = f"{path}: group sizes {dict(sizes)} are not those the curator named {PLOT_SIZES}"
        raise ValueError(message)
    return frozendict(plots)


def read_storylines(folder: Path) -> frozendict[Key, tuple[str, ...]]:
    storylines: defaultdict[Key, list[str]] = defaultdict(list)
    for path in sorted(folder.glob("*.practitioners.json")):
        with path.open(encoding="utf-8") as file:
            coding = json.load(file)
        for record in coding["records"]:
            storylines[coding["imdb_id"], record["participant"]].append(record["unit"])
    return frozendict({key: tuple(units) for key, units in storylines.items()})


def count_votes(
    people: Iterable[Person], storylines: Mapping[Key, Sequence[str]], plots: Mapping[Key, Plot]
) -> tuple[frozendict[tuple[Kind, Plot], float], tuple[Person, ...]]:
    """Each kind's votes in each plot, and the people in no grouped storyline."""
    votes = dict.fromkeys(((kind, plot) for kind in Kind for plot in Plot), 0.0)
    left_out = []
    for person in people:
        if person.key not in storylines:
            message = f"{' '.join(person.key)}: no storylines in the practitioner codings"
            raise ValueError(message)
        grouped = [
            plots[person.imdb_id, unit] for unit in storylines[person.key] if (person.imdb_id, unit) in plots
        ]
        if not grouped:
            left_out.append(person)
        for plot in grouped:
            votes[person.kind, plot] += 1 / len(grouped)
    return frozendict(votes), tuple(left_out)


_WHOLE = 0.05  # votes this close to a whole number are written without a decimal


def _format_votes(votes: float) -> str:
    return f"{votes:.0f}" if abs(votes - round(votes)) < _WHOLE else f"{votes:.1f}"


def _escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


_WIDTH = 760
_TOP = 96
_HEIGHT = 330
_GAP = 16
_NODE = 12
_LEFT = 200
_RIGHT = 548
_MIN_LABELLED = 14  # a band this many pixels high carries its number
_LABEL_ROOM = 34  # the height of a node's two lines of label
_MIN_NODE = 2  # a node is drawn at least this high


def _stack(sizes: Sequence[float], scale: float) -> list[float]:
    """The top of each node, stacked with gaps; each takes at least the room of its two-line label."""
    tops: list[float] = []
    y = float(_TOP)
    for size in sizes:
        tops.append(y)
        y += max(size * scale, _LABEL_ROOM) + _GAP
    return tops


def format_sankey_svg(votes: Mapping[tuple[Kind, Plot], float], n_people: int) -> str:
    total = sum(votes.values())
    by_kind = [sum(votes.get((kind, plot), 0.0) for plot in Plot) for kind in Kind]
    by_plot = [sum(votes.get((kind, plot), 0.0) for kind in Kind) for plot in Plot]
    scale = (_HEIGHT - _GAP * (len(Plot) - 1)) / total
    kind_tops, plot_tops = _stack(by_kind, scale), _stack(by_plot, scale)
    bottom = max(top + max(size * scale, _LABEL_ROOM) for top, size in zip(plot_tops, by_plot, strict=True))
    height = int(bottom) + 90
    parts = [
        (
            f"<svg xmlns='http://www.w3.org/2000/svg' width='{_WIDTH}' height='{height}' "
            f"viewBox='0 0 {_WIDTH} {height}' font-family='Helvetica, Arial, sans-serif'>"
        ),
        f"<rect width='{_WIDTH}' height='{height}' fill='#ffffff'/>",
        (
            f"<text x='20' y='32' font-size='18' font-weight='600' fill='{INK}'>"
            "The kinds of scientist in each kind of plot</text>"
        ),
        (
            f"<text x='20' y='56' font-size='13' fill='{INK_SECONDARY}'>{n_people} main scientists "
            "(protagonists and antagonists); one vote per person, shared among their storylines</text>"
        ),
    ]
    kind_y = dict(zip(Kind, kind_tops, strict=True))
    plot_y = dict(zip(Plot, plot_tops, strict=True))
    for plot in Plot:  # within a kind, bands in the order of the plots
        for kind in Kind:
            value = votes.get((kind, plot), 0.0)
            if not value:
                continue
            band = value * scale
            y0, y1 = kind_y[kind], plot_y[plot]
            kind_y[kind] += band
            plot_y[plot] += band
            x0, x1 = _LEFT + _NODE, _RIGHT
            middle = (x0 + x1) / 2
            path = (
                f"M{x0},{y0:.1f} C{middle},{y0:.1f} {middle},{y1:.1f} {x1},{y1:.1f} "
                f"L{x1},{y1 + band:.1f} C{middle},{y1 + band:.1f} {middle},{y0 + band:.1f} {x0},{y0 + band:.1f} Z"
            )
            parts.append(
                f"<path data-votes='{value:.2f}' data-height='{band:.3f}' d='{path}' "
                f"fill='{KIND_COLOURS[kind]}' fill-opacity='0.45' stroke='#ffffff' stroke-width='1'/>"
            )
            if band >= _MIN_LABELLED:
                parts.append(
                    f"<text x='{x1 - 8}' y='{y1 + band / 2 + 4:.1f}' font-size='12' text-anchor='end' "
                    f"fill='{INK}'>{_format_votes(value)}</text>"
                )
    for kind, top, size in zip(Kind, kind_tops, by_kind, strict=True):
        middle = top + size * scale / 2
        parts += [
            (
                f"<rect x='{_LEFT}' y='{top:.1f}' width='{_NODE}' height='{size * scale:.1f}' rx='2' "
                f"fill='{KIND_COLOURS[kind]}'/>"
            ),
            (
                f"<text x='{_LEFT - 10}' y='{middle:.1f}' font-size='15' font-weight='600' text-anchor='end' "
                f"fill='{INK}'>{KIND_LABELS[kind]}</text>"
            ),
            (
                f"<text x='{_LEFT - 10}' y='{middle + 17:.1f}' font-size='12' text-anchor='end' "
                f"fill='{INK_SECONDARY}'>{_format_votes(size)} people</text>"
            ),
        ]
    for plot, top, size in zip(Plot, plot_tops, by_plot, strict=True):
        middle = top + max(size * scale, _LABEL_ROOM) / 2 - 6
        parts += [
            (
                f"<rect x='{_RIGHT}' y='{top:.1f}' width='{_NODE}' height='{max(size * scale, _MIN_NODE):.1f}' rx='2' "
                f"fill='{PLOT_COLOUR}'/>"
            ),
            (
                f"<text x='{_RIGHT + _NODE + 10}' y='{middle:.1f}' font-size='15' font-weight='600' "
                f"fill='{INK}'>{PLOT_LABELS[plot]}</text>"
            ),
            (
                f"<text x='{_RIGHT + _NODE + 10}' y='{middle + 17:.1f}' font-size='12' fill='{INK_SECONDARY}'>"
                f"{_format_votes(size)} {'vote' if _format_votes(size) == '1' else 'votes'} · {PLOT_SIZES[plot]} stories</text>"
            ),
        ]
    note_y = int(bottom) + 44
    parts += [
        f"<text x='20' y='{note_y}' font-size='12' fill='{INK_SECONDARY}'>{_escape('Pilot of 86 works, coded and read by agents. Kinds of scientist: results/practitioners/groups;')}</text>",
        f"<text x='20' y='{note_y + 18}' font-size='12' fill='{INK_SECONDARY}'>{_escape('plots: results/plots/groups. Scientists whose stories were too thin to group are left out.')}</text>",
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


def _write_counts(
    path: Path, votes: Mapping[tuple[Kind, Plot], float], people: Mapping[tuple[Kind, Plot], int]
) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["kind", "plot", "votes", "n_people"])
        for kind in Kind:
            for plot in Plot:
                writer.writerow([kind, plot, f"{votes[kind, plot]:.2f}", people[kind, plot]])


def count_people(
    people: Iterable[Person], storylines: Mapping[Key, Sequence[str]], plots: Mapping[Key, Plot]
) -> frozendict[tuple[Kind, Plot], int]:
    """How many people of each kind have at least one storyline in each plot."""
    counts = dict.fromkeys(((kind, plot) for kind in Kind for plot in Plot), 0)
    for person in people:
        for plot in {
            plots[person.imdb_id, u] for u in storylines[person.key] if (person.imdb_id, u) in plots
        }:
            counts[person.kind, plot] += 1
    return frozendict(counts)


def main() -> None:
    parser = argparse.ArgumentParser(description="Cross the kinds of scientist with the plot groups.")
    parser.add_argument("--kinds", type=Path, default=KINDS)
    parser.add_argument("--plots", type=Path, default=PLOTS)
    parser.add_argument("--codings", type=Path, default=CODINGS)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    people = read_people(args.kinds)
    storylines = read_storylines(args.codings)
    plots = read_plots(args.plots)
    votes, left_out = count_votes(people, storylines, plots)
    counted = len(people) - len(left_out)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    _write_counts(out / "kinds_by_plot.csv", votes, count_people(people, storylines, plots))
    (out / "kinds_by_plot.svg").write_text(format_sankey_svg(votes, counted), encoding="utf-8")
    names = ", ".join(f"{person.name} ({person.imdb_id})" for person in left_out)
    print(f"{counted} of {len(people)} people in grouped stories; left out: {names}")


if __name__ == "__main__":
    main()
