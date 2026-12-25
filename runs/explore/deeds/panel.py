"""Draws panel.svg from people.csv: how scientists are shown, by what they do (columns), what it
costs the being (upper rows) and, where it costs nothing, what it is for (lower rows).

One bar per cell: the shares of villain, ambivalent, neutral and hero, one vote per work, over the
people judged. Cells under MIN_JUDGED are not drawn; under FEW they are drawn pale. People who only
use a being (no making, altering or finding out) are left out: 92.

Run (after deeds.py): uv run runs/explore/deeds/panel.py
"""

from html import escape
from pathlib import Path

import pandas as pd

from deeds import WHOLE

HERE = Path(__file__).parent
MIN_JUDGED, FEW = 5, 15  # guessed, not measured
DEEDS = (("observe", "Observes"), ("alter", "Alters"), ("create", "Creates"))
COSTS = (("nothing", "Nothing"), ("disturbance_captivity", "Distress or captivity"), ("injury_death", "Injury or death"))
AIMS = (("health", "To heal or protect"), ("child_or_return", "To have a child or copy someone"),
        ("tool", "To use it as a tool"), ("other", "Other aims"))
COLOURS = (("villain", "Villain", "#e34948"), ("ambivalent", "Ambivalent", "#eda100"),
           ("neutral", "Neutral", "#8a8984"), ("hero", "Hero", "#008300"))
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
INK, MUTED = "#1d1f23", "#5c5e63"
LEFT, CELL, GAP, BAR, ROW = 250, 220, 28, 22, 50
WIDTH = LEFT + 3 * CELL + 2 * GAP + 24


def text(x, y, words, size=13, colour=INK, weight=400, anchor="start"):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{colour}' font-weight='{weight}' "
            f"text-anchor='{anchor}'>{escape(words)}</text>")


def cell(people, x, y, where):
    """One 100% bar, the villain share at its left end and the hero share at its right."""
    judged = people[people.framing != WHOLE]
    if len(judged) < MIN_JUDGED:
        return [text(x, y + 15, f"too few ({len(judged)})", 12, MUTED)]
    votes = judged.assign(vote=1 / judged.groupby("imdb_id").imdb_id.transform("size"))
    share = votes.groupby("framing").vote.sum() / votes.vote.sum()
    out = [f"<g opacity='{0.45 if len(judged) < FEW else 1}'>"]
    at = x
    for key, label, colour in COLOURS:
        width = share.get(key, 0) * CELL
        if width:
            tip = escape(f"{where}: {label} {share[key]:.0%} ({len(judged)} people, {judged.imdb_id.nunique()} works)")
            out.append(f"<rect x='{at:.1f}' y='{y}' width='{max(width - 2, 0.5):.1f}' height='{BAR}' "
                       f"fill='{colour}'><title>{tip}</title></rect>")
        at += width
    out.append("</g>")
    out.append(text(x, y + BAR + 14, f"{share.get('villain', 0):.0%}", 12, weight=600))
    out.append(text(x + CELL / 2, y + BAR + 14, f"{len(judged)} people", 11, MUTED, anchor="middle"))
    out.append(text(x + CELL - 2, y + BAR + 14, f"{share.get('hero', 0):.0%}", 12, weight=600, anchor="end"))
    return out


def main():
    people = pd.read_csv(HERE / "people.csv", dtype=str, keep_default_na=False)
    xs = [LEFT + i * (CELL + GAP) for i in range(3)]
    out = [text(20, 32, "Heroes or villains? What scientists do to a being, what it costs, and what it is for", 18, weight=600),
           text(20, 54, "Scientists and clinicians in films and series about genetics. Each bar adds up to 100%.", 13, MUTED)]
    at = 20
    for _, label, colour in COLOURS:
        out += [f"<rect x='{at}' y='72' width='13' height='13' rx='2' fill='{colour}'/>", text(at + 19, 83, label)]
        at += 40 + 8 * len(label)
    out.append(text(at + 8, 83, "Under each bar: villains at the left, heroes at the right. Pale: fewer than 15 people.", 12, MUTED))
    y = 120
    out += [text(x, y, label, 15, weight=600) for x, (_, label) in zip(xs, DEEDS, strict=True)]
    y += 14
    free = people[people.cost == "nothing"]
    for heading, table, column, rows in (
        ("Everyone", people.assign(every="all"), "every", (("all", "All cases"),)),
        ("What does it cost the being?", people, "cost", COSTS),
        ("When it costs nothing: what is it for?", free, "made_for", AIMS),
    ):
        out.append(f"<line x1='20' x2='{WIDTH - 24}' y1='{y}' y2='{y}' stroke='#dcdcd8'/>")
        if heading != "Everyone":
            out.append(text(20, y + 22, heading, 14, weight=600))
            y += 22
        y += 14
        for value, label in rows:
            out.append(text(20, y + 16, label))
            for x, (deed, name) in zip(xs, DEEDS, strict=True):
                out += cell(table[(table.deed == deed) & (table[column] == value)], x, y, f"{name}, {label.lower()}")
            y += ROW
        y += 4
    out.append(text(20, y + 14, "One vote per work in each bar. Bars count the people the story judges; minor characters often are not. "
                                "Exploratory, not reviewed.", 11, MUTED))
    height = y + 30
    svg = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {WIDTH} {height}' width='{WIDTH}' height='{height}' {FONT}>",
           f"<rect width='{WIDTH}' height='{height}' fill='#ffffff'/>", *out, "</svg>"]
    (HERE / "panel.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
