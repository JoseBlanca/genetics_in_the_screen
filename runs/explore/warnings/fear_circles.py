"""Exploration: the fears as circles, one per fear: a pictogram in the middle (the curator's choice,
2026-12-22), the fear's warnings as a ring around it, numbered and listed below with an example.

Data as in fear_rectangles.py (imported from it): a warning's share of the ring is its storylines; the
ring's area is proportional to the fear's storyline-warning pairs (the pictogram disc is the same size
for every fear, so small fears keep a readable pictogram). Run: uv run runs/explore/warnings/fear_circles.py"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import fear_rectangles as R  # noqa: E402

OUT = Path(__file__).parent
INK = "#1f1f1f"

# ---- pictograms, drawn on a 100 x 100 box, flat, one ink ----
ICONS = {
    # a sick face (the curator's model, 2026-12-22): open ring, squinting eyes, frown, thermometer, sweat drop
    "Science gone wrong": f"""
<g fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'>
 <path d='M 80.93 45.29 A 36 36 0 0 1 15.47 73.08'/><path d='M 11.39 44.08 A 36 36 0 0 1 68.16 25.63'/>
 <path d='M 31 40 L 39 46 L 31 52'/><path d='M 61 40 L 53 46 L 61 52'/>
 <path d='M 35 74 Q 46 63 57 74'/>
 <path d='M 43 69 L 9 61'/>
</g>
<circle cx='7' cy='60.5' r='6.5' fill='{INK}'/>
<path d='M 85 8 Q 74 22 74 28 A 11 11 0 0 0 96 28 Q 96 22 85 8 Z' fill='{INK}'/>""",
    # a big person on the right pointing with one arm at many small people on the left
    "A society ranked by genes": f"""
<circle cx='74' cy='17' r='10' fill='{INK}'/>
<path d='M 62 32 q 12 -6 24 0 l 4 34 l -7 0 l -2 28 l -6 0 l -1 -22 l -1 22 l -6 0 l -2 -28 l -6 0 z' fill='{INK}'/>
<path d='M 64 36 L 36 50' stroke='{INK}' stroke-width='6.5' stroke-linecap='round'/>
<path d='M 37 50 L 30 52' stroke='{INK}' stroke-width='3' stroke-linecap='round'/>
<g fill='{INK}'>
 <circle cx='10' cy='70' r='4.2'/><path d='M 5 76 h 10 l 1 10 h -3 l -1 8 h -4 l -1 -8 h -3 z'/>
 <circle cx='25' cy='70' r='4.2'/><path d='M 20 76 h 10 l 1 10 h -3 l -1 8 h -4 l -1 -8 h -3 z'/>
 <circle cx='40' cy='70' r='4.2'/><path d='M 35 76 h 10 l 1 10 h -3 l -1 8 h -4 l -1 -8 h -3 z'/>
</g>""",
    # the biohazard symbol: crescents (circle r15 at 11 minus circle r10.5 at 16), ring r19, gaps, hole
    "Biological weapons": "",
    # many identical persons: clones
    "Altered human nature": "".join(
        f"<circle cx='{x}' cy='{y}' r='6.2' fill='{INK}'/>"
        f"<path d='M {x - 8} {y + 8} h 16 l 2 14 h -5 l -1 12 h -8 l -1 -12 h -5 z' fill='{INK}'/>"
        for y in (10, 58)
        for x in (14, 38, 62, 86)
    ),
    # Frankenstein's creature's head: flat top, fringe, scar, bolts
    "The creation turns against us": f"""
<path d='M 26 22 h 48 v 50 q 0 18 -24 18 q -24 0 -24 -18 z' fill='{INK}'/>
<path d='M 24 10 h 52 v 18 l -6 -6 l -6 6 l -6 -6 l -6 6 l -6 -6 l -6 6 l -6 -6 l -6 6 l -4 -4 z' fill='{INK}'/>
<path d='M 36 34 h 28' stroke='#fff' stroke-width='2'/>
<path d='M 40 31 v 6 M 46 31 v 6 M 52 31 v 6 M 58 31 v 6' stroke='#fff' stroke-width='1.6'/>
<rect x='34' y='45' width='10' height='5' fill='#fff'/><rect x='56' y='45' width='10' height='5' fill='#fff'/>
<path d='M 40 72 h 20' stroke='#fff' stroke-width='3' stroke-linecap='round'/>
<rect x='14' y='60' width='12' height='7' rx='2' fill='{INK}'/><rect x='74' y='60' width='12' height='7' rx='2' fill='{INK}'/>""",
    # the eye of providence: a triangle with an eye, rays
    "Defying death": f"""
<g stroke='{INK}' stroke-width='3' stroke-linecap='round'>
 <path d='M 50 4 V 12 M 22 14 L 28 21 M 78 14 L 72 21 M 8 40 L 17 42 M 92 40 L 83 42'/>
</g>
<path d='M 50 16 L 88 86 L 12 86 Z' fill='{INK}'/>
<path d='M 30 64 q 20 -20 40 0 q -20 20 -40 0 z' fill='#fff'/>
<circle cx='50' cy='64' r='7.5' fill='{INK}'/><circle cx='52' cy='62' r='2' fill='#fff'/>""",
    # a person burned at the stake
    "Fear turned on science": f"""
<rect x='47' y='8' width='6' height='80' fill='{INK}'/>
<circle cx='50' cy='16' r='8' fill='{INK}'/>
<path d='M 40 28 h 20 l 2 30 h -24 z' fill='{INK}'/>
<path d='M 38 36 h 24 M 38 48 h 24' stroke='#fff' stroke-width='2.2'/>
<path d='M 46 58 v 14 M 54 58 v 14' stroke='{INK}' stroke-width='5'/>
<path d='M 12 96 q -4 -16 8 -26 q -2 10 6 12 q -2 -14 10 -22 q 0 12 8 16 q 4 -8 6 -14 q 10 10 8 20 q 6 -4 6 -12 q 12 12 6 26 z' fill='{INK}'/>
<path d='M 30 96 q 0 -8 6 -12 q 0 6 4 8 q 4 -6 10 -10 q 4 8 2 14 z' fill='#fff'/>
<path d='M 10 97 h 80' stroke='{INK}' stroke-width='3'/>""",
}



def _biohazard(a: float = 1.55) -> str:
    """The biohazard sign on the 100 x 100 box (unit a)."""
    def pt(d: float, ang: float) -> tuple[float, float]:
        return 50 + d * a * math.sin(ang), 50 - d * a * math.cos(ang)
    angles = (0, 2 * math.pi / 3, 4 * math.pi / 3)
    outer = "".join(f"<circle cx='{pt(11, g)[0]:.2f}' cy='{pt(11, g)[1]:.2f}' r='{15 * a:.2f}'/>" for g in angles)
    hollow = "".join(f"<circle cx='{pt(16, g)[0]:.2f}' cy='{pt(16, g)[1]:.2f}' r='{10.5 * a:.2f}'/>" for g in angles)
    edge = "".join(f"<circle cx='{pt(16, g)[0]:.2f}' cy='{pt(16, g)[1]:.2f}' r='{9.9 * a:.2f}' fill='none' stroke='#000' "
                   f"stroke-width='{1.2 * a:.2f}'/>" for g in angles)
    spokes = "".join(f"<path d='M 50 50 L {pt(11, g + math.pi)[0]:.2f} {pt(11, g + math.pi)[1]:.2f}'/>" for g in angles)
    return (f"<mask id='bio'><rect width='100' height='100' fill='#000'/><g fill='#fff'>{outer}</g><g fill='#000'>{hollow}</g>"
            f"<circle cx='50' cy='50' r='{19 * a:.2f}' fill='none' stroke='#fff' stroke-width='{3 * a:.2f}'/>{edge}"
            f"<g stroke='#000' stroke-width='{1.2 * a:.2f}'>{spokes}</g><circle cx='50' cy='50' r='{3 * a:.2f}' fill='#000'/></mask>"
            f"<rect width='100' height='100' fill='{INK}' mask='url(#bio)'/>")


ICONS["Biological weapons"] = _biohazard()

# ---- geometry ----
R_IN = 54  # the pictogram disc
K = math.pi * (140**2 - R_IN**2) / max(sum(R.n_pairs.get(c, 0) for c in codes) for codes, _ in R.THEMES.values())


def _outer(n: int) -> float:
    return math.sqrt(R_IN**2 + K * n / math.pi)


def _arc(cx: float, cy: float, r0: float, r1: float, a0: float, a1: float) -> str:
    """A ring segment from angle a0 to a1 (radians, clockwise from 12 o'clock)."""
    def pt(r: float, a: float) -> tuple[float, float]:
        return cx + r * math.sin(a), cy - r * math.cos(a)
    large = 1 if a1 - a0 > math.pi else 0
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pt(r1, a0), pt(r1, a1), pt(r0, a1), pt(r0, a0)
    return (f"M {x0:.2f} {y0:.2f} A {r1:.2f} {r1:.2f} 0 {large} 1 {x1:.2f} {y1:.2f} "
            f"L {x2:.2f} {y2:.2f} A {r0:.2f} {r0:.2f} 0 {large} 0 {x3:.2f} {y3:.2f} Z")


def draw_fear(theme: str, k: int, cx: float, cy: float) -> list[str]:
    codes, classic = R.THEMES[theme]
    codes = sorted(codes, key=lambda c: (-R.n_pairs.get(c, 0), c))
    col = R.COLOURS[k]
    total = sum(R.n_pairs.get(c, 0) for c in codes)
    r1 = _outer(total)
    out, a = [], 0.0
    gap = 0.035 if len(codes) > 1 else 0
    for j, c in enumerate(codes, 1):
        n = R.n_pairs.get(c, 0)
        span = 2 * math.pi * n / total
        a0, a1 = a + gap / 2, a + span - gap / 2
        if len(codes) == 1:
            out.append(f"<g><title>{R.SHORT[c]}: {n} storylines</title><circle cx='{cx}' cy='{cy}' r='{(R_IN + 3 + r1) / 2:.2f}' "
                       f"fill='none' stroke='{col}' stroke-width='{r1 - R_IN - 3:.2f}'/></g>")
        else:
            out.append(f"<g><title>{R.SHORT[c]}: {n} storylines</title>"
                       f"<path d='{_arc(cx, cy, R_IN + 3, r1, a0, a1)}' fill='{col}'/></g>")
        if len(codes) > 1:
            mid = (a0 + a1) / 2
            lx, ly = cx + (r1 + 10) * math.sin(mid), cy - (r1 + 10) * math.cos(mid) + 4
            out.append(f"<text x='{lx:.1f}' y='{ly:.1f}' font-size='11' font-weight='600' text-anchor='middle' fill='#3d3d3d'>{j}</text>")
        a += span
    out.append(f"<circle cx='{cx}' cy='{cy}' r='{R_IN}' fill='#ffffff' stroke='{col}' stroke-width='2'/>")
    if theme in ICONS:
        s = 2 * R_IN * 0.74 / 100
        out.append(f"<g transform='translate({cx - 50 * s:.2f},{cy - 50 * s:.2f}) scale({s:.4f})'>{ICONS[theme]}</g>")
    else:
        out.append(f"<text x='{cx}' y='{cy + 5}' font-size='13' text-anchor='middle' fill='#6b6b6b'>other</text>")
    # caption and the numbered list
    n_story = R.w[R.w.warning.isin(codes)][["imdb_id", "unit"]].drop_duplicates().shape[0]
    y = cy + r1 + 34
    out.append(f"<text x='{cx}' y='{y}' font-size='15' font-weight='600' text-anchor='middle' fill='#1a1a1a'>{theme}</text>")
    sub = f"{n_story} storylines ({n_story / len(R.s):.0%})" + (f" · as in {classic}" if classic else "")
    out.append(f"<text x='{cx}' y='{y + 17}' font-size='12' text-anchor='middle' fill='#4a4a4a'>{sub}</text>")
    y += 40
    x = cx - 150
    for j, c in enumerate(codes, 1):
        num = f"{j}  " if len(codes) > 1 else ""
        out.append(f"<text x='{x}' y='{y}' font-size='12' fill='#1a1a1a'><tspan font-weight='600' fill='#3d3d3d'>{num}</tspan>"
                   f"{R.SHORT[c]} <tspan fill='#6b6b6b'>{R.n_pairs.get(c, 0)}</tspan></text>")
        y += 14
        if c in R.example:
            out.append(f"<text x='{x + (14 if num else 0)}' y='{y}' font-size='11' font-style='italic' fill='#5c5c5c'>"
                       f"e.g. {R._title(R.example[c])}</text>")
            y += 15
        y += 3
    return out


ROWS = [  # each row: its fears, and the y of the circles' centres
    (["Science gone wrong", "A society ranked by genes", "Biological weapons"], 265),
    (["Altered human nature", "The creation turns against us", "Other warnings"], 920),
    (["Defying death", "Fear turned on science"], 1350),
]
CELL_W, TOP = 380, 100
order = list(R.THEMES)
parts = []
for themes, cy in ROWS:
    for col, theme in enumerate(themes):
        parts += draw_fear(theme, order.index(theme), 30 + CELL_W * col + CELL_W / 2, cy)
width, height = 30 * 2 + CELL_W * 3, 1540
head = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' viewBox='0 0 {width} {height}' {R.FONT}>",
        f"<rect width='{width}' height='{height}' fill='#ffffff'/>",
        "<text x='30' y='36' font-size='20' font-weight='600' fill='#1a1a1a'>What the storylines fear</text>",
        f"<text x='30' y='58' font-size='12' fill='#5c5c5c'>{len(R.s)} rated storylines. Each ring is a fear's warnings, its area "
        "proportional to the storylines carrying them (a storyline counts under every warning it has).</text>",
        "<text x='30' y='74' font-size='12' fill='#5c5c5c'>Examples: the best-known work (IMDb votes) with the warning central.</text>",
        "<text x='30' y='90' font-size='12' fill='#5c5c5c'>Not shown: hiding what genetics did (58 storylines), a cover-up of the "
        "problems shown.</text>"]
(OUT / "fear_circles.svg").write_text("\n".join([*head, *parts, "</svg>"]) + "\n", encoding="utf-8")
