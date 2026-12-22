"""Exploration figure: five themes over time on one chart (the curator, 2026-12-22): eugenics or
nature-nurture (combined), genetic engineering, cloning, mutants, DNA identification. Share of each
period's works (whole database in scope, a series once). Reads tags_by_period.csv. Run after
population.py."""
from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
t = pd.read_csv(OUT / "tags_by_period.csv", header=[0, 1], index_col=0)
periods = list(t["n"].columns)
n_works = pd.read_csv(OUT / "works_by_decade.csv", index_col=0)  # for the note only
N = {"before 1960": 18, "1960s": 17, "1970s": 47, "1980s": 74, "1990s": 190, "2000s": 316, "2010s": 422, "2020s": 231}
THEMES = [  # dataviz palette, categorical slots 1-5 in order
    ("eugenics_or_nature_nurture", "Eugenics or nature vs nurture", "#257de0"),
    ("genetic_engineering", "Genetic engineering", "#f47230"),
    ("cloning", "Cloning", "#00b894"),
    ("mutants", "Mutants", "#f2a600"),
    ("dna_identification", "DNA identification", "#ee7fac"),
]
W, H, L, T, PW, PH, YMAX = 980, 560, 70, 100, 640, 360, 0.8
xs = [L + 20 + j * (PW - 40) / (len(periods) - 1) for j in range(len(periods))]
p = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>",
     f"<rect width='{W}' height='{H}' fill='#fff'/>",
     "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Themes of genetics fiction over time</text>",
     "<text x='20' y='54' font-size='12' fill='#5c5c5c'>Share of each period's works with the theme. 1,315 works in the "
     "database (no documentaries; a series counts once, in the decade it started).</text>",
     "<text x='20' y='70' font-size='12' fill='#5c5c5c'>Themes are AI-assigned tags. Hollow points: the two early periods, "
     "18 and 17 works.</text>"]
for g in (0, 0.2, 0.4, 0.6, 0.8):
    y = T + PH - g / YMAX * PH
    p.append(f"<line x1='{L}' x2='{L + PW}' y1='{y:.1f}' y2='{y:.1f}' stroke='#e6e6e6'/>"
             f"<text x='{L - 8}' y='{y + 4:.1f}' font-size='11' text-anchor='end' fill='#6b6b6b'>{g:.0%}</text>")
for x, pp in zip(xs, periods):
    p.append(f"<text x='{x:.1f}' y='{T + PH + 20}' font-size='11.5' text-anchor='middle' fill='#4a4a4a'>"
             f"{pp.replace('before ', 'pre-')}</text>"
             f"<text x='{x:.1f}' y='{T + PH + 35}' font-size='10' text-anchor='middle' fill='#8a8a8a'>{N[pp]}</text>")
p.append(f"<text x='{L - 8}' y='{T + PH + 35}' font-size='10' text-anchor='end' fill='#8a8a8a'>works</text>")
ends = []
for key, name, col in THEMES:
    sh = [float(t[("share", pp)][key]) for pp in periods]
    nn = [int(t[("n", pp)][key]) for pp in periods]
    ys = [T + PH - min(v, YMAX) / YMAX * PH for v in sh]
    p.append(f"<polyline points='{' '.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))}' fill='none' stroke='{col}' "
             "stroke-width='2.5' stroke-linejoin='round'/>")
    for j, (x, y, v, k, pp) in enumerate(zip(xs, ys, sh, nn, periods)):
        p.append(f"<g><title>{name}, {pp}: {k} of {N[pp]} works ({v:.0%})</title><circle cx='{x:.1f}' cy='{y:.1f}' r='4.5' "
                 f"fill='{'#ffffff' if j < 2 else col}' stroke='{col if j < 2 else '#ffffff'}' stroke-width='2'/></g>")
    ends.append((ys[-1], name, col, sh[-1]))
# direct labels at the right end, spread so they do not overlap
ends.sort()
prev = -1e9
for y, name, col, v in ends:
    ly = max(y + 4, prev + 16)
    prev = ly
    p.append(f"<path d='M {xs[-1] + 8:.1f} {y:.1f} L {xs[-1] + 22:.1f} {ly - 4:.1f}' stroke='{col}' stroke-width='1.2' fill='none'/>"
             f"<text x='{xs[-1] + 26:.1f}' y='{ly:.1f}' font-size='12.5' fill='#1a1a1a'>{name} <tspan fill='#6b6b6b'>{v:.0%}</tspan></text>")
(OUT / "themes_lines.svg").write_text("\n".join([*p, "</svg>"]) + "\n", encoding="utf-8")
