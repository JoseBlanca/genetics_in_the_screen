"""Exploration (the curator, 2026-12-27): two other ways to show the harms of the three fields.

- `how_many.svg`: how many kinds of harm a story shows, and which;
- `together.svg`: for each two kinds of harm, the share of a field's stories that show both;
- `pairs.csv`: these shares, with the share expected if the two harms fell in the stories independently.

Reads v1's `inputs/story_harms.csv` (column `in_all`) and checks its counts against v1's `harms/harm_counts.csv`.

Run: PYTHONPATH=code/analysis uv run runs/explore/harms/harms_together.py
"""

import csv
from html import escape
from itertools import combinations
from pathlib import Path

import field_harms as F
import framing_bars as B

HERE = Path(__file__).resolve().parent
V1 = HERE.parents[2] / "results" / "why_they_fear_us" / "v1"
NAMES = {
    F.Field.GENETICS: "Genetics",
    F.Field.RESEARCH: "Medical research",
    F.Field.TREATING: "Medical treatment",
}
COLOURS = {field: F._FIELD_STYLES[field][1] for field in F.Field}
KINDS = [harm for harm in F.Harm if harm is not F.Harm.NONE]
# How many kinds: name, fewest, most, colour, ink of the number on it.
GROUPS = (
    ("none", 0, 0, "#e6e4ec", B.INK),
    ("1", 1, 1, "#bdb2dc", B.INK),
    ("2 or 3", 2, 3, "#8069ba", "#ffffff"),
    ("4 or more", 4, len(KINDS), "#3c2675", "#ffffff"),
)
MUTED = B.Style(size=12, colour=B.MUTED)
HEAD = B.Style(size=15, weight=600)

Stories = dict[F.Field, list[frozenset[F.Harm]]]


def read_harms() -> Stories:
    stories = F.read_stories(V1 / "inputs" / "story_harms.csv")
    harms = {f: [s.in_all - {F.Harm.NONE} for s in stories if s.field is f and s.practised] for f in NAMES}
    with (V1 / "harms" / "harm_counts.csv").open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            found = harms[F.Field(row["field"])]
            harm = F.Harm(row["harm"])
            n = sum(harm in one if harm is not F.Harm.NONE else not one for one in found)
            if (n, len(found)) != (int(row["n_with_harm"]), int(row["n_stories"])):
                raise ValueError(f"{row}: {n} of {len(found)} here")
    return harms


def get_share(found: list[frozenset[F.Harm]], *harms: F.Harm) -> float:
    return sum(set(harms) <= one for one in found) / len(found)


def sort_kinds(harms: Stories) -> list[F.Harm]:
    return sorted(KINDS, key=lambda harm: -get_share(harms[F.Field.GENETICS], harm))


def name_field(harms: Stories, field: F.Field, x: float, y: float) -> list[str]:
    unit = "storylines" if field is F.Field.GENETICS else "works"
    return [
        B.format_text(x, y, NAMES[field], B.Style(size=14, weight=600)),
        B.format_text(x, y + 17, f"{len(harms[field])} {unit}", MUTED),
    ]


def draw_how_many(harms: Stories) -> str:
    left, plot = 190, 620
    parts = [
        B.format_text(20, 34, "Stories about genetics pile up harms", B.Style(size=20, weight=600)),
        B.format_text(20, 68, "How many kinds of harm does a story show?", HEAD),
    ]
    x = left
    for name, _, _, colour, _ in GROUPS:
        parts += [
            f"<rect x='{x}' y='82' width='13' height='13' rx='2' fill='{colour}'/>",
            B.format_text(x + 19, 93, name, B.Style(size=12)),
        ]
        x += 42 + 7 * len(name)
    y = 108
    for field, found in harms.items():
        parts += name_field(harms, field, 20, y + 15)
        start = float(left)
        for name, low, high, colour, ink in GROUPS:
            n = sum(low <= len(one) <= high for one in found)
            width = n / len(found) * plot
            tip = escape(f"{NAMES[field]}, {name}: {n} of {len(found)}")
            parts += [
                f"<rect x='{start:.1f}' y='{y}' width='{width - 2:.1f}' height='34' fill='{colour}'>"
                f"<title>{tip}</title></rect>",
                B.format_text(start + width / 2 - 1, y + 22, f"{n / len(found):.0%}",
                              B.Style(size=13, weight=600, colour=ink, anchor="middle")),
            ]  # fmt: skip
            start += width
        y += 46

    y += 34
    parts.append(B.format_text(20, y, "Which harms? Share of the stories that show each", HEAD))
    y += 26
    x = left
    for field in harms:
        parts += [
            f"<circle cx='{x + 6}' cy='{y - 4}' r='7' fill='{COLOURS[field]}'/>",
            B.format_text(x + 19, y, NAMES[field], B.Style(size=12)),
        ]
        x += 50 + 7 * len(NAMES[field])
    y += 16
    top, step = y, 36
    bottom = top + step * len(KINDS)
    for tick in (0, 0.25, 0.5, 0.75, 1):
        at = left + tick * plot
        parts += [
            f"<line x1='{at}' x2='{at}' y1='{top}' y2='{bottom}' stroke='{B.RULE}'/>",
            B.format_text(at, bottom + 16, f"{tick:.0%}", B.Style(size=11, colour=B.MUTED, anchor="middle")),
        ]
    for i, harm in enumerate(sort_kinds(harms)):
        middle = top + step * i + step / 2
        label, note = F._HARM_LABELS[harm]
        shares = {field: get_share(found, harm) for field, found in harms.items()}
        ends = [left + share * plot for share in (min(shares.values()), max(shares.values()))]
        parts += [
            B.format_text(20, middle, label, B.Style(size=13, weight=600)),
            B.format_text(20, middle + 13, note, B.Style(size=10, colour=B.MUTED)),
            f"<line x1='{ends[0]:.1f}' x2='{ends[1]:.1f}' y1='{middle}' y2='{middle}' stroke='#b9b9b4' stroke-width='3'/>",
        ]
        parts += [
            f"<circle cx='{left + shares[field] * plot:.1f}' cy='{middle}' r='8' fill='{COLOURS[field]}' "
            f"stroke='#ffffff' stroke-width='2'><title>{label}, {NAMES[field]}: {shares[field]:.0%}</title></circle>"
            for field in reversed(harms)
        ]
        low, high = (f"{share:.0%}" for share in (min(shares.values()), max(shares.values())))
        parts += [
            B.format_text(ends[0] - 13, middle + 4, low, B.Style(size=11, colour=B.MUTED, anchor="end"))
            if ends[0] - left > 40 else "",
            B.format_text(ends[1] + 13, middle + 4, high, B.Style(size=11, colour=B.MUTED)),
        ]  # fmt: skip
    foot = (
        "Kinds of harm, not how grave they are nor how many suffer them. The field's own acts and what followed from them; for",
        "treatment, without what nobody does (the illness itself, a complication, an accident).",
    )
    parts += [
        B.format_text(20, bottom + 44 + 15 * i, line, B.Style(size=11, colour=B.MUTED))
        for i, line in enumerate(foot)
    ]
    return B.format_svg([part for part in parts if part], width=860, height=bottom + 74)


def mix(share: float, most: float) -> str:
    """White to the darkest violet, by the share."""
    dark = (60, 38, 117)
    return "#" + "".join(f"{round(255 + (c - 255) * min(share / most, 1)):02x}" for c in dark)


def draw_together(harms: Stories) -> str:
    kinds = [h for h in sort_kinds(harms) if h not in (F.Harm.GENOME, F.Harm.REPRODUCTION)]
    cell, most = 40, 0.5
    parts = [
        B.format_text(20, 34, "Which harms go together?", B.Style(size=20, weight=600)),
        B.format_text(20, 56, "Share of the stories of each field that show both harms. Darker: more stories.", B.Style(colour=B.MUTED)),
    ]  # fmt: skip
    top = 130
    for k, (field, found) in enumerate(harms.items()):
        left = 90 + k * 340
        parts += name_field(harms, field, left, 92)
        for i, row in enumerate(kinds[1:], start=1):
            y = top + (i - 1) * cell
            parts.append(
                B.format_text(left - 8, y + 25, F._HARM_LABELS[row][0], B.Style(size=12, anchor="end"))
            )
            for j, column in enumerate(kinds[:i]):
                share = get_share(found, row, column)
                n = sum({row, column} <= one for one in found)
                names = " and ".join(F._HARM_LABELS[h][0].lower() for h in (column, row))
                parts += [
                    f"<rect x='{left + j * cell}' y='{y}' width='{cell - 2}' height='{cell - 2}' rx='3' "
                    f"fill='{mix(share, most)}' stroke='#e6e4ec'><title>{NAMES[field]}: {names}, {n} of {len(found)}</title></rect>",
                    B.format_text(left + j * cell + 19, y + 24, f"{share:.0%}",
                                  B.Style(size=12, anchor="middle", colour="#ffffff" if share > 0.3 else B.INK)),
                ]  # fmt: skip
        for j, column in enumerate(kinds[:-1]):
            parts.append(
                B.format_text(left + j * cell + 19, top + (len(kinds) - 1) * cell + 14, F._HARM_LABELS[column][0],
                              B.Style(size=10, anchor="middle"))
            )  # fmt: skip
    y = top + (len(kinds) - 1) * cell + 44
    foot = (
        "A story counts in every pair it shows. Harm to the genome and to reproduction are left out: few stories show them.",
        "In the medical fields one story is about one point.",
    )
    parts += [
        B.format_text(20, y + 15 * i, line, B.Style(size=11, colour=B.MUTED)) for i, line in enumerate(foot)
    ]
    return B.format_svg(parts, width=1030, height=y + 30)


def write_pairs(harms: Stories) -> None:
    with (HERE / "pairs.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["field", "harm", "other", "n_stories", "n_both", "share_both", "share_expected"])
        for field, found in harms.items():
            for one, other in combinations(sort_kinds(harms), 2):
                both = sum({one, other} <= story for story in found)
                expected = get_share(found, one) * get_share(found, other)
                writer.writerow(
                    [field, one, other, len(found), both, f"{both / len(found):.3f}", f"{expected:.3f}"]
                )


if __name__ == "__main__":
    HARMS = read_harms()
    (HERE / "how_many.svg").write_text(draw_how_many(HARMS), encoding="utf-8")
    (HERE / "together.svg").write_text(draw_together(HARMS), encoding="utf-8")
    write_pairs(HARMS)
