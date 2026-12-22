"""Exploration: the fears as one big circle (the curator, 2026-12-22): the pictograms inside, a ring of
the fears around them, a ring of their warnings outside, labels with leader lines.

Angles: storyline-warning pairs, as in fear_rectangles.py (imported). Each pictogram sits in its
fear's colour at its fear's angle, spread apart where small fears crowd. Pictograms from
fear_circles.py. Run: uv run runs/explore/warnings/fear_wheel.py"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import fear_circles as C  # noqa: E402
import fear_rectangles as R  # noqa: E402

OUT = Path(__file__).parent
CX, CY = 640, 470
R_DISC, R_FEAR0, R_FEAR1, R_WARN0, R_WARN1 = 212, 216, 250, 254, 284
R_BADGE, BADGE = 138, 42  # pictogram centres' radius, pictogram disc radius
MIN_SEP = 2 * BADGE / R_BADGE + 0.12  # radians between pictogram centres


def _pt(r: float, a: float) -> tuple[float, float]:
    return CX + r * math.sin(a), CY - r * math.cos(a)


BADGE_MAX, BADGE_MIN, RIM = 58, 17, 12  # badge radius for the largest fear, the floor, room to the disc's edge


def _badge_radius(n: int, n_max: int) -> float:
    """Area proportional to the fear's storylines, with a floor so a pictogram stays readable."""
    return max(BADGE_MAX * math.sqrt(n / n_max), BADGE_MIN)


def _place(targets: list[float], radii: list[float]) -> list[float]:
    """Angles near the targets (in circular order) so that neighbouring badges, each pushed out to
    the rim, do not touch: relaxation that pushes overlapping neighbours apart and pulls each back
    towards its target."""
    dist = [R_DISC - r - RIM for r in radii]
    order = sorted(range(len(targets)), key=lambda k: targets[k])
    ang = [targets[k] for k in order]
    rad = [radii[k] for k in order]
    dst = [dist[k] for k in order]
    n = len(ang)

    def need(a: int, b: int) -> float:
        return 2 * math.asin(min(1.0, (rad[a] + rad[b] + 10) / (2 * min(dst[a], dst[b]))))

    for _ in range(3000):
        for a in range(n):
            b = (a + 1) % n
            gap = (ang[b] - ang[a]) if b else (ang[b] + 2 * math.pi - ang[a])
            deficit = need(a, b) - gap
            if deficit > 0:
                ang[a] -= deficit / 2
                ang[b] += deficit / 2
        for a in range(n):
            ang[a] += 0.002 * math.remainder(targets[order[a]] - ang[a], 2 * math.pi)
    placed = [0.0] * n
    for pos, k in enumerate(order):
        placed[k] = ang[pos]
    return placed


themes = list(R.THEMES)
codes_of = {t: sorted(R.THEMES[t][0], key=lambda c: (-R.n_pairs.get(c, 0), c)) for t in themes}
total = sum(R.n_pairs.get(c, 0) for t in themes for c in codes_of[t])
parts, a = [], 0.0
fear_mid, warn_marks = {}, []
for k, t in enumerate(themes):
    col = R.COLOURS[k]
    t_n = sum(R.n_pairs.get(c, 0) for c in codes_of[t])
    t0, t1 = a, a + 2 * math.pi * t_n / total
    fear_mid[t] = (t0 + t1) / 2
    n_story = R.w[R.w.warning.isin(codes_of[t])][["imdb_id", "unit"]].drop_duplicates().shape[0]
    parts.append(f"<g><title>{t}: {n_story} storylines</title><path d='{C._arc(CX, CY, R_FEAR0, R_FEAR1, t0 + 0.004, t1 - 0.004)}' "
                 f"fill='{col}'/></g>")
    for j, c in enumerate(codes_of[t]):
        n = R.n_pairs.get(c, 0)
        w1 = a + 2 * math.pi * n / total
        shade = R._mix(col, 0.3 if j % 2 == 0 else 0.55)
        ex = f" · e.g. {R._title(R.example[c])}" if c in R.example else ""
        parts.append(f"<g><title>{R.SHORT[c]}: {n} storylines{ex}</title>"
                     f"<path d='{C._arc(CX, CY, R_WARN0, R_WARN1, a + 0.003, w1 - 0.003)}' fill='{shade}'/></g>")
        warn_marks.append((c, (a + w1) / 2, col))
        a = w1
parts.append(f"<circle cx='{CX}' cy='{CY}' r='{R_DISC}' fill='#fafafa'/>")

# the short names along the large fears' segments (the curator, 2026-12-22); the small ones are named
# in the legend and the detailed figures
RING_NAMES = {"Science gone wrong": "BAD SCIENCE", "A society ranked by genes": "OPPRESSION",
              "Biological weapons": "WEAPONS", "Altered human nature": "ALTERED NATURE",
              "The creation turns against us": "CREATION REBELS"}
r_text = (R_FEAR0 + R_FEAR1) / 2
for t, label in RING_NAMES.items():
    m = fear_mid[t]
    half = 0.9  # radians of arc the text may run along
    bottom = math.cos(m) < 0  # on the lower half the text runs anticlockwise, so it reads upright
    r = r_text + (5 if bottom else -5)
    (x0, y0), (x1, y1) = (_pt(r, m + half), _pt(r, m - half)) if bottom else (_pt(r, m - half), _pt(r, m + half))
    sweep = 0 if bottom else 1
    pid = "ring_" + label.replace(" ", "_").lower()
    parts.append(f"<path id='{pid}' d='M {x0:.2f} {y0:.2f} A {r:.2f} {r:.2f} 0 0 {sweep} {x1:.2f} {y1:.2f}' fill='none'/>")
    ink = "#1a1a1a" if R.COLOURS[themes.index(t)] == "#f2a600" else "#ffffff"  # white is too faint on the yellow
    parts.append(f"<text font-size='14' font-weight='700' letter-spacing='1.5' fill='{ink}'>"
                 f"<textPath href='#{pid}' startOffset='50%' text-anchor='middle'>{label}</textPath></text>")

# pictograms inside: area by storylines, at their fear's angle, near the rim, nudged apart
NO_BADGE = {"Defying death", "Fear turned on science"}  # too small to read (the curator, 2026-12-22)
pictured = [t for t in themes if t in C.ICONS and t not in NO_BADGE]
n_of = {t: R.w[R.w.warning.isin(codes_of[t])][["imdb_id", "unit"]].drop_duplicates().shape[0] for t in themes}
radii = [_badge_radius(n_of[t], max(n_of.values())) for t in pictured]
spots = _place([fear_mid[t] for t in pictured], radii)
for t, ang, br in zip(pictured, spots, radii, strict=True):
    col = R.COLOURS[themes.index(t)]
    bx, by = _pt(R_DISC - br - RIM, ang)
    parts.append(f"<circle cx='{bx:.1f}' cy='{by:.1f}' r='{br:.1f}' fill='{R._mix(col, 0.82)}' stroke='{col}' stroke-width='2.5'/>")
    s = 2 * br * 0.74 / 100
    parts.append(f"<g transform='translate({bx - 50 * s:.2f},{by - 50 * s:.2f}) scale({s:.4f})'>{C.ICONS[t]}</g>")
parts.append(f"<text x='{CX}' y='{CY - 6}' font-size='15' font-weight='600' text-anchor='middle' fill='#1a1a1a'>What the</text>")
parts.append(f"<text x='{CX}' y='{CY + 12}' font-size='15' font-weight='600' text-anchor='middle' fill='#1a1a1a'>stories fear</text>")

# fear names on the fear ring's outside edge would clash with the warnings: put them in a legend
# under the circle; warnings labelled outside, each side spread vertically
LINE = 30
label_bottom = []
for side in (1, -1):
    items = sorted(((CY - (R_WARN1 + 24) * math.cos(m), c, m, col) for c, m, col in warn_marks
                    if (math.sin(m) >= 0) == (side == 1)), key=lambda x: x[0])
    tops = R._spread([(y, LINE) for y, *_ in items], 40, 2 * CY + 60)
    label_bottom.append(tops[-1] + LINE)
    for (y, c, m, col), top in zip(items, tops, strict=True):
        x0, y0 = _pt(R_WARN1 + 2, m)
        x1, y1 = _pt(R_WARN1 + 16, m)
        lx = CX + side * (R_WARN1 + 70)
        ly = top + 12
        parts.append(f"<path d='M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f} L {lx - side * 6:.1f} {ly - 4:.1f}' "
                     f"fill='none' stroke='#a8a8a8' stroke-width='1'/>")
        anchor = "start" if side == 1 else "end"
        parts.append(f"<text x='{lx}' y='{ly:.1f}' text-anchor='{anchor}' font-size='12.5' fill='#1a1a1a'>"
                     f"{R.SHORT[c]} <tspan fill='#6b6b6b'>{R.n_pairs.get(c, 0)}</tspan></text>")
        if c in R.example:
            parts.append(f"<text x='{lx}' y='{ly + 14:.1f}' text-anchor='{anchor}' font-size='11' font-style='italic' "
                         f"fill='#5c5c5c'>{R._title(R.example[c])}</text>")

# legend of the fears
ly = max(CY + R_WARN1 + 50, *label_bottom) + 30
legend = []
for k, t in enumerate(themes):
    n_story = R.w[R.w.warning.isin(codes_of[t])][["imdb_id", "unit"]].drop_duplicates().shape[0]
    legend.append((t, n_story, R.COLOURS[k]))
cols = 4
for i, (t, n, col) in enumerate(legend):
    x = 120 + (i % cols) * 270
    y = ly + (i // cols) * 24
    parts.append(f"<rect x='{x}' y='{y - 11}' width='14' height='14' rx='3' fill='{col}'/>")
    parts.append(f"<text x='{x + 20}' y='{y}' font-size='12.5' fill='#1a1a1a'>{t} <tspan fill='#6b6b6b'>{n} ({n / len(R.s):.0%})</tspan></text>")
width, height = 1280, ly + 70
head = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height:.0f}' viewBox='0 0 {width} {height:.0f}' {R.FONT}>",
        f"<rect width='{width}' height='{height:.0f}' fill='#ffffff'/>"]
foot = [f"<text x='120' y='{height - 22:.0f}' font-size='11' fill='#5c5c5c'>{len(R.s)} rated storylines; angles: storylines "
        "carrying each warning (a storyline counts under every warning it has). Examples: best-known work (IMDb votes) with the "
        "warning central.</text>",
        f"<text x='120' y='{height - 8:.0f}' font-size='11' fill='#5c5c5c'>Not shown: hiding what genetics did (58 storylines), "
        "a cover-up of the problems shown. Both batches, before the revision of 2026-12-22.</text>", "</svg>"]
(OUT / "fear_wheel.svg").write_text("\n".join(head + parts + foot) + "\n", encoding="utf-8")
