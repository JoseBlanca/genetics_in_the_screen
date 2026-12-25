"""Draft panel (2026-12-25): is creating life shown worse whoever the scientist works for, do company scientists
who heal escape it, and what explains the penalty. Writes panel.svg, panel.csv and panel_gaps.csv beside this file.

Run: PYTHONPATH=code/analysis uv run runs/explore/deeds_by_institution/panel.py
"""

from pathlib import Path

import pandas as pd

import framing_bars as fb
from adjust import compare
from cross import read_cases
from framing_bars import INK, MUTED, RULE, Framing, Style, format_text

HERE = Path(__file__).parent
WIDTH, LEFT = 960, 248
DEEDS = (("observe", "Observes"), ("alter", "Alters"), ("create", "Creates"))
EMPLOYERS = (
    ("knowledge", "University or hospital"),
    ("own", "On their own"),
    ("powerful", "Company, army or government"),
)
COL, COL_WIDTH = 236, 212
SMALL = Style(size=11, colour=MUTED)
RED, GREEN = "#e34948", "#008300"


def tally(cases: pd.DataFrame) -> fb.Tally:
    keys = zip(cases["imdb_id"], cases["participant"], cases["framing"], strict=True)
    return fb.count_tally([fb.Judged(imdb_id=i, participant=p, framing=f) for i, p, f in keys])


def format_bar(t: fb.Tally, x: float, y: float, width: int, where: str) -> list[str]:
    """The bar, with the villains', the cases' and the heroes' numbers under it."""
    if t.n_works < fb.MIN_WORKS:
        return [fb.format_too_few(t, x, y + 15)]
    return [
        *fb.format_segments(t, fb.Box(x=x, y=y, width=width, height=20), where),
        format_text(x, y + 35, f"{t.shares[Framing.VILLAIN]:.0%}", Style(size=12, weight=600)),
        format_text(x + width / 2, y + 35, fb.format_counted(t), Style(size=11, colour=MUTED, anchor="middle")),
        format_text(x + width, y + 35, f"{t.shares[Framing.HERO]:.0%}", Style(size=12, weight=600, anchor="end")),
    ]


def format_heading(y: float, words: str) -> list[str]:
    return [
        f"<line x1='20' x2='{WIDTH - 24}' y1='{y}' y2='{y}' stroke='{RULE}'/>",
        format_text(20, y + 24, words, Style(size=14, weight=600)),
    ]


def format_gap(x: float, y: float, creators: float, alterers: float, colour: str) -> list[str]:
    """Alterers (hollow) and creators (full) on a scale of 0 to 80%."""
    scale = 300 / 80
    a, c = x + alterers * scale, x + creators * scale
    right = creators >= alterers
    return [
        f"<line x1='{x}' x2='{x + 300}' y1='{y}' y2='{y}' stroke='{RULE}'/>",
        f"<line x1='{a:.1f}' x2='{c:.1f}' y1='{y}' y2='{y}' stroke='{colour}' stroke-width='3' opacity='0.45'/>",
        f"<circle cx='{a:.1f}' cy='{y}' r='5.5' fill='#ffffff' stroke='{colour}' stroke-width='2'/>",
        f"<circle cx='{c:.1f}' cy='{y}' r='6.5' fill='{colour}'/>",
        format_text(a + (-11 if right else 11), y + 4, f"{alterers:.0f}%", Style(size=12, colour=MUTED, anchor="end" if right else "start")),
        format_text(c + (11 if right else -11), y + 4, f"{creators:.0f}%", Style(size=12, weight=600, anchor="start" if right else "end")),
    ]


def main() -> None:
    cases = read_cases()
    table, gaps = [], []
    parts = fb.format_head(
        "Is creating life shown worse, whoever the scientist works for?",
        "Under each bar: villains at the left, heroes at the right.",
    )
    y = 106
    parts += format_heading(y, "1. Who do they work for?")
    for i, (_, label) in enumerate(DEEDS):
        parts.append(format_text(LEFT + i * COL, y + 24, label, Style(size=14, weight=600)))
    y += 42
    for group, name in EMPLOYERS:
        parts.append(format_text(20, y + 15, name))
        for i, (deed, label) in enumerate(DEEDS):
            t = tally(cases[(cases["group"] == group) & (cases["deed"] == deed)])
            table.append(("employer_and_deed", f"{group}/{deed}", *fb.format_tally_cells(t)))
            parts += format_bar(t, LEFT + i * COL, y, COL_WIDTH, f"{name}, {label.lower()}")
        y += 50

    y += 6
    parts += format_heading(y, "2. Company scientists: does healing or protecting save them?")
    y += 42
    firm = cases[cases["affiliation"] == "corporation"]
    heal = firm["aim"] == "heal_or_protect"
    rows = (
        ("heal", "To heal or protect", heal, 0),
        ("heal/nothing", "costing the being nothing", heal & (firm["cost"] == "nothing"), 18),
        ("heal/injury_or_death", "with injury or death", heal & (firm["cost"] == "injury_or_death"), 18),
        ("not_heal", "For any other aim", ~heal, 0),
    )
    for key, name, mask, indent in rows:
        t = tally(firm[mask])
        table.append(("company_aim", key, *fb.format_tally_cells(t)))
        parts.append(format_text(20 + indent, y + 15, name, Style(colour=MUTED if indent else INK)))
        parts += format_bar(t, LEFT, y, 2 * COL + COL_WIDTH, f"Company, {name}")
        y += 50

    y += 6
    parts += format_heading(y, "3. What explains the difference between those who create and those who alter?")
    y += 50
    x_villain, x_hero = LEFT, LEFT + 370
    parts.append(format_text(x_villain, y, "Villains", Style(weight=600)))
    parts.append(format_text(x_hero, y, "Heroes", Style(weight=600)))
    parts += [
        f"<circle cx='26' cy='{y - 4}' r='6' fill='{MUTED}'/>",
        format_text(38, y, "create", Style(size=12, colour=MUTED)),
        f"<circle cx='92' cy='{y - 4}' r='5.5' fill='#ffffff' stroke='{MUTED}' stroke-width='2'/>",
        format_text(104, y, "alter", Style(size=12, colour=MUTED)),
    ]
    y += 28
    for name, by in (
        ("As they are", []),
        ("If they had the same employers", ["group"]),
        ("If it cost the being the same", ["cost"]),
        ("If it were for the same aims", ["aim"]),
    ):
        r = compare(cases, "alter", by, "framing")
        if r["creators covered %"] != 100:
            msg = f"{name}: some creators have no alterer to compare with"
            raise ValueError(msg)
        parts.append(format_text(20, y + 4, name))
        parts += format_gap(x_villain, y, r["create villain"], r["alter villain"], RED)
        parts += format_gap(x_hero, y, r["create hero"], r["alter hero"], GREEN)
        gaps.append({"row": name, **r})
        y += 32
    heal = {
        deed: tally(cases[(cases["aim"] == "heal_or_protect") & (cases["deed"] == deed)])
        for deed in ("create", "alter")
    }
    villains = {deed: f"{t.shares[Framing.VILLAIN]:.0%}" for deed, t in heal.items()}
    heroes = {deed: f"{t.shares[Framing.HERO]:.0%}" for deed, t in heal.items()}
    notes = (
        "One vote per work in each bar, over the cases judged, by the story's verdict at the start. Part 1 leaves out "
        "other employers (criminals, cults, families, unnamed).",
        "Part 3: all employers; those who alter are reweighted to the creators' mix of employers, costs or aims. "
        "The same aims close the gap on average, not among those who heal",
        f"or protect: there {villains['create']} of the creators are villains and {heroes['create']} heroes "
        f"({heal['create'].n_works} works), against {villains['alter']} and {heroes['alter']} of those who alter "
        f"({heal['alter'].n_works} works).",
    )
    parts += [format_text(20, y + 6 + 15 * i, note, SMALL) for i, note in enumerate(notes)]
    (HERE / "panel.svg").write_text(fb.format_svg(parts, width=WIDTH, height=int(y + 52)), encoding="utf-8")
    pd.DataFrame(table, columns=["part", "row", *fb.TALLY_COLUMNS]).to_csv(HERE / "panel.csv", index=False)
    pd.DataFrame(gaps).to_csv(HERE / "panel_gaps.csv", index=False)


if __name__ == "__main__":
    main()
