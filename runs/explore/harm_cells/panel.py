"""Draw panel.svg from counts.csv (cells.py) and warning_counts.csv (warnings_cells.py): uv run runs/explore/harm_cells/panel.py

A, the share of stories with harm; B, the problems (the warnings of the stories), each bar split by the kind of harm (the curator, 2026-12-28)."""

import csv
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "code/analysis"))
import framing_bars as B  # noqa: E402
from cells import ACCEPTED, ALL, NOT_SOUGHT, PEOPLE, SOUGHT, UNFORESEEN  # noqa: E402

COLUMNS = (("nature research", "Naturalists", "works"), ("medical research", "Medical research", "works"), ("genetic research", "Genetic research", "storylines"),
           ("medical practice", "Medical practice", "works"), ("genetic technology", "Genetic technology", "storylines"))
GROUPS = (("Seeking knowledge (science)", 0, 2), ("Applying it (technology)", 3, 4))
KINDS = ((NOT_SOUGHT, "Harm not sought: unforeseen, or accepted as a cost", "#1f5fae", ("#e8f1fb", "#123f7a")), (SOUGHT, "Harm sought", "#b3261e", ("#fdecea", "#8c1912")))
NOT_TOLD, GREY = "not told", "#c4c4cc"
WARNINGS = (
    ("Harm to those it is tried on", (("A6", "Untested or flawed: they sicken or die"), ("B5", "Experiments without consent"), ("B6", "Genes, cells or bodies taken and used"), ("F2", "Animals made to suffer or die"))),
    ("What is made or disturbed gets out of hand", (("A5", "Changed people become monsters"), ("A7", "Creations turn on their makers"), ("F1", "Dangerous living things disturbed"))),
    ("Power over others", (("B3", "People or beings made into weapons"), ("B4", "Beings made as property or spare parts"), ("A3", "Germs made into weapons"),
                           ("B8", "Dangers hidden, those who know silenced"), ("D1", "Those made or born different are hated"))),
    ("Care that fails the patient", (("E2", "Care denied or sacrificed"), ("E4", "Patients deceived, trust abused"), ("E1", "Error, carelessness or neglect"))),
    ("", (("other", "Other problems, outside our list"),)),
)
MIN_SHARE, TOP_SHADE = 0.10, 0.75  # chosen by the session: to be shown among the warnings; the share with the darkest shade
LEFT, COL, GAP, SPLIT, SCALE, ROW, BAR = 280, 136, 18, 26, 225, 23, 15  # SCALE: pixels for 100%
X_OF = [LEFT + k * (COL + GAP) + (SPLIT if k > 2 else 0) for k in range(len(COLUMNS))]  # noqa: PLR2004
WIDTH = X_OF[-1] + COL + 20


def read_table(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def mix(ends: tuple[str, str], share: float) -> str:
    low, high = ([int(c[k : k + 2], 16) for k in (1, 3, 5)] for c in ends)
    t = min(share / TOP_SHADE, 1)
    return "#" + "".join(f"{round(a + (b - a) * t):02x}" for a, b in zip(low, high, strict=True))


def head(letter: str, title: str, note: str, y: int) -> list[str]:
    return [B.format_text(20, y, letter, B.Style(size=17, weight=700)), B.format_text(44, y, title, B.Style(size=16, weight=600)), B.format_text(44, y + 19, note, B.Style(size=12, colour=B.MUTED))]


def draw_heatmap(y: int, shares: dict[tuple[str, str], float]) -> list[str]:
    """A row for each kind of harm, over the columns of the figure; `shares` by cell and kind."""
    parts, height = [], 48
    for r, (kind, title, _, ends) in enumerate(KINDS):
        top = y + r * (height + 4)
        name, _, rest = title.partition(": ")
        parts.append(B.format_text(LEFT - 12, top + (22 if rest else 30), name, B.Style(size=14, weight=600, anchor="end")))
        if rest:
            parts.append(B.format_text(LEFT - 12, top + 39, rest, B.Style(size=12, colour=B.MUTED, anchor="end")))
        for x, (cell, column, _) in zip(X_OF, COLUMNS, strict=True):
            share = shares[cell, kind]
            parts += [f"<rect x='{x}' y='{top}' width='{COL}' height='{height}' fill='{mix(ends, share)}'><title>{escape(f'{column}: {title}, {share:.0%}')}</title></rect>",
                      B.format_text(x + COL / 2, top + height / 2 + 7, f"{share:.0%}", B.Style(size=20, weight=600, colour="#ffffff" if share > TOP_SHADE * 0.5 else B.INK, anchor="middle"))]
    y += len(KINDS) * (height + 4) + 10
    for k, (_, _, _, ends) in enumerate(KINDS):
        x = LEFT + k * 250
        parts += [f"<defs><linearGradient id='shade{k}'><stop offset='0' stop-color='{ends[0]}'/><stop offset='1' stop-color='{ends[1]}'/></linearGradient></defs>",
                  f"<rect x='{x + 26}' y='{y}' width='130' height='9' fill='url(#shade{k})'/>", B.format_text(x, y + 9, "0%", B.Style(size=11, colour=B.MUTED)),
                  B.format_text(x + 162, y + 9, f"{TOP_SHADE:.0%}", B.Style(size=11, colour=B.MUTED))]
    return parts


def draw_columns(y: int, size: dict[str, int]) -> list[str]:
    parts = []
    for title, first, last in GROUPS:
        parts += [B.format_text(X_OF[first], y, title, B.Style(size=14, weight=600)), f"<line x1='{X_OF[first]}' x2='{X_OF[last] + COL}' y1='{y + 7}' y2='{y + 7}' stroke='#8a8a8a'/>"]
    for x, (cell, name, unit) in zip(X_OF, COLUMNS, strict=True):
        parts += [B.format_text(x, y + 25, name, B.Style(size=13, weight=600)), B.format_text(x, y + 40, f"{size[cell]} {unit}", B.Style(size=11, colour=B.MUTED))]
    return parts


def draw_bars(y: int, rows: tuple[tuple[str, str], ...], shares: dict[tuple[str, str, str], float]) -> list[str]:
    """`shares` by cell, problem and kind of harm ("any": all); a cell and problem that are missing were not asked."""
    parts = []
    for r, (key, label) in enumerate(rows):
        top = y + r * ROW
        parts.append(B.format_text(LEFT - 12, top + 12, label, B.Style(size=13, anchor="end")))
        for x, (cell, name, _) in zip(X_OF, COLUMNS, strict=True):
            if (cell, key, "any") not in shares:
                parts.append(B.format_text(x + 5, top + 12, "not asked", B.Style(size=11, colour=B.MUTED)))
                continue
            start, total = float(x), shares[cell, key, "any"]
            for kind, title, colour in (*((k, t, c) for k, t, c, _ in KINDS), (NOT_TOLD, "Not clear, only feared, or done by others", GREY)):
                if share := shares[cell, key, kind]:
                    tip = escape(f"{name}: {label}. {title}: {share:.1%} of {total:.1%}")
                    parts.append(f"<rect x='{start:.1f}' y='{top}' width='{share * SCALE:.1f}' height='{BAR}' fill='{colour}'><title>{tip}</title></rect>")
                    start += share * SCALE
            words = "0" if not total else "<1%" if total < 0.005 else f"{total:.0%}"  # noqa: PLR2004
            parts.append(B.format_text(start + 5, top + 12, words, B.Style(size=12, colour=B.INK if total else B.MUTED)))
    return parts + [f"<line x1='{x}' x2='{x}' y1='{y - 4}' y2='{y + len(rows) * ROW - 4}' stroke='#c9c9c9'/>" for x in X_OF]


def main() -> None:
    harms, size = {}, {}
    for r in read_table("counts.csv"):
        size[r["cell"]] = int(r["stories"])
        if r["scope"] == ALL and r["who"] == PEOPLE:
            harms[r["cell"], r["harm_is"], r["harm"]] = int(r["stories_with_it"]) / int(r["stories"])
    warned, due = {}, set()
    for r in read_table("warning_counts.csv"):
        share = int(r["stories_with_it"]) / int(r["stories"])
        if not (r["cell"].startswith("genetic") and r["warning"][0] in "EF"):  # added after the genetics works were coded
            warned[r["cell"], r["warning"], r["harm_is"]] = share
        if share >= MIN_SHARE and r["harm_is"] == "any":
            due.add(r["warning"])
    for cell, code in {(c, w) for c, w, _ in warned}:  # a problem has one kind, so the two add up
        warned[cell, code, NOT_SOUGHT] = warned[cell, code, UNFORESEEN] + warned[cell, code, ACCEPTED]
    shown = {code for _, rows in WARNINGS for code, _ in rows}
    if due != shown:
        raise ValueError(f"the warnings shown are not those due: {due ^ shown}")

    parts = [B.format_text(20, 34, "Harm and problems in stories about nature, medicine and genetics", B.Style(size=20, weight=600)),
             B.format_text(20, 56, "Films and TV fiction. Applied knowledge of nature was not collected.", B.Style(colour=B.MUTED))]
    y = 94
    parts += head("A", "How many stories show harm to people", "Share of the stories of each column. A story can show both kinds of harm.", y)
    parts += draw_columns(y + 50, size)
    parts += draw_heatmap(y + 104, {(c, kind): harms[c, kind, "any"] for c in size for kind, *_ in KINDS})
    y += 288
    parts += head("B", "Which are the problems", f"Share of the stories of each column that show each problem: those in at least {MIN_SHARE:.0%} of the stories of some column. The colours are those of A.", y)
    x = 44
    for title, colour in (*((t, c) for _, t, c, _ in KINDS), ("Not clear, only feared, or done by others", GREY)):
        parts += [f"<rect x='{x}' y='{y + 32}' width='13' height='13' rx='2' fill='{colour}'/>", B.format_text(x + 19, y + 43, title, B.Style(size=12))]
        x += 44 + round(6.4 * len(title))
    y += 78
    parts += draw_columns(y, size)
    y += 58
    for title, rows in WARNINGS:
        if title:
            parts.append(B.format_text(20, y + 8, title, B.Style(size=13, weight=600)))
            y += 18
        parts += draw_bars(y, rows, warned)
        y += len(rows) * ROW + 12
    y += 18
    for line in ("Harm accepted as a cost was foreseen, such as that of a painful treatment. Harm sought or accepted: through the work of the field only; quarantine and restraint are sought, since the loss of liberty is meant.",
                 "Harm that came later counts only when the story blames it on the work. Harm done by something the practitioners made is unforeseen, unless it was made as a weapon.",
                 "Left out of A: harm meant in acts that are not the work of the field, of unclear intention, in defence and to animals.",
                 "B: the warnings of the stories, but for those the story shows to be unfounded. One with both kinds of harm is red.",
                 "Not asked: added after the genetics works were coded. Genetics is counted by storylines, and one can be in both of its columns; in nature and medicine, a series is usually one episode."):
        parts.append(B.format_text(20, y, line, B.Style(size=11, colour=B.MUTED)))
        y += 16
    (HERE / "panel.svg").write_text(B.format_svg(parts, width=WIDTH, height=y + 4), encoding="utf-8")


if __name__ == "__main__":
    main()
