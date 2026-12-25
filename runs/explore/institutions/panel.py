"""Draws panel.svg: how scientists are shown by who they work for, by where they stand inside a powerful
institution, and how the institutions themselves are shown.

One bar per row: villain, ambivalent, neutral, hero; one vote per work, over the cases judged. Bars of fewer
than MIN_WORKS works are not drawn, those of fewer than FEW are pale (as in v1's deeds panel).

Run (after institutions.py): uv run runs/explore/institutions/panel.py
"""

from html import escape
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
MIN_WORKS, FEW = 5, 15
COLOURS = (("villain", "Villain", "#e34948"), ("ambivalent", "Ambivalent", "#eda100"),
           ("neutral", "Neutral", "#8a8984"), ("hero", "Hero", "#008300"))
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
INK, MUTED, RULE = "#1d1f23", "#5c5e63", "#dcdcd8"
LEFT, BAR, HEIGHT, ROW, WIDTH = 330, 400, 20, 30, 960
POWER = "Company, army or government"


def text(x, y, words, size=13, colour=INK, weight=400, anchor="start"):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{colour}' font-weight='{weight}' "
            f"text-anchor='{anchor}'>{escape(words)}</text>")


def draw_row(cases, y, label, weight, indent):
    judged = cases[cases.framing != "not_applicable"]
    works = judged.imdb_id.nunique()
    middle = y + 15
    out = [text(20 + indent, middle, label, colour=MUTED if indent else INK, weight=weight)]
    counted = f"{len(judged)} cases, {works} works"
    if works < MIN_WORKS:
        return [*out, text(LEFT, middle, f"too few ({counted})", 12, MUTED)]
    share = (1 / judged.groupby("imdb_id").imdb_id.transform("size")).groupby(judged.framing).sum() / works
    out.append(f"<g opacity='{0.45 if works < FEW else 1}'>")
    at = LEFT
    for key, name, colour in COLOURS:
        width = share.get(key, 0) * BAR
        if width:
            tip = escape(f"{label}: {name} {share[key]:.0%} ({counted})")
            out.append(f"<rect x='{at:.1f}' y='{y}' width='{max(width - 2, 0.5):.1f}' height='{HEIGHT}' fill='{colour}'>"
                       f"<title>{tip}</title></rect>")
        at += width
    out += ["</g>", text(LEFT - 10, middle, f"{share.get('villain', 0):.0%}", weight=600, anchor="end"),
            text(LEFT + BAR + 8, middle, f"{share.get('hero', 0):.0%}", weight=600),
            text(WIDTH - 24, middle, counted, 11, MUTED, anchor="end")]
    return out


def main():
    people = pd.read_csv(HERE / "people.csv", dtype=str, keep_default_na=False)
    orgs = pd.read_csv(HERE / "organisation_cases.csv", dtype=str, keep_default_na=False)
    works_for = {label: people[people.affiliation.isin(values)] for label, values in (
        ("University or hospital", ["academia", "medical"]), ("University", ["academia"]), ("Hospital or clinic", ["medical"]),
        ("On their own", ["independent"]), (POWER, ["corporation", "military", "government"]),
        ("Company", ["corporation"]), ("Army", ["military"]), ("Government", ["government"]))}
    power = people[people.group == "powerful"]
    blocks = (
        ("Who do they work for?", [(k, v, k in ("University", "Hospital or clinic", "Company", "Army", "Government"))
                                   for k, v in works_for.items()]),
        (f"Inside a {POWER.lower()}: where do they stand?", [(label, power[power.place == place], False) for label, place in (
            ("Forced to work for it", "coerced"), ("Against it from the start", "against"),
            ("Serves it, then turns against it", "aligned_then_against"), ("Uses it for aims of their own", "independent"),
            ("Serves its goals to the end", "aligned"), ("Heads it", "heads"))]),
        ("And the institution itself, when it does or orders the genetic work?",
         [(label, orgs[orgs.affiliation == a], False) for label, a in
          (("Government", "government"), ("Army", "military"), ("Company", "corporation"))]),
    )
    out = [text(20, 32, "Heroes or villains? Who the scientists work for, and where they stand", 18, weight=600),
           text(20, 54, "Scientists and clinicians in films and series about genetics; a case is one of them in one storyline. "
                        "Each bar adds up to 100%.", 13, MUTED)]
    at = 20
    for _, name, colour in COLOURS:
        out += [f"<rect x='{at}' y='72' width='13' height='13' rx='2' fill='{colour}'/>", text(at + 19, 83, name)]
        at += 40 + 8 * len(name)
    out.append(text(at + 8, 83, f"Left of each bar: villains; right: heroes. Pale: fewer than {FEW} works.", 12, MUTED))
    y = 106
    for heading, rows in blocks:
        out += [f"<line x1='20' x2='{WIDTH - 24}' y1='{y}' y2='{y}' stroke='{RULE}'/>", text(20, y + 24, heading, 14, weight=600)]
        y += 38
        for label, cases, is_part in rows:
            out += draw_row(cases, y, label, 400, 18 if is_part else 0)
            y += ROW
        y += 10
    rest = people[~people.group.isin(["powerful", "knowledge", "independent"])]
    unseen = power[power.place.isin(["not_shown", "not_applicable"])]
    j = lambda t: int((t.framing != "not_applicable").sum())  # noqa: E731
    out += [text(20, y + 10, "One vote per work in each bar, over the cases the story judges. Not shown: "
                 f"{j(rest)} cases who work for criminals, cults, families or an unnamed organisation,", 11, MUTED),
            text(20, y + 25, f"and in the second part {j(unseen)} whose position the story does not show. Exploratory, not reviewed.", 11, MUTED)]
    height = y + 42
    svg = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {WIDTH} {height}' width='{WIDTH}' height='{height}' {FONT}>",
           f"<rect width='{WIDTH}' height='{height}' fill='#ffffff'/>", *out, "</svg>"]
    (HERE / "panel.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
