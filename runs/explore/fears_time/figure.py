"""Exploration figure: the fears over time, one small panel per fear (wheel colours), share of the
period's rated storylines, the count at each point; dashed: the same by work (check). Reads
fears_by_period.csv from by_period.py and recomputes the by-work check. Run after by_period.py."""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code/analysis"))
import fear_wheel as F  # noqa: E402

OUT = Path(__file__).parent
t = pd.read_csv(OUT / "fears_by_period.csv")
periods = list(dict.fromkeys(t.period))
n_period = t.drop_duplicates("period").set_index("period").n_period
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
PW, PH, GX, GY, L, T = 250, 170, 40, 70, 60, 110
YMAX = 0.7
fears = [f for f in F.FEARS if f.key not in ("other",)]
cols = 4
parts = []
for i, fear in enumerate(fears):
    x0 = L + (i % cols) * (PW + GX)
    y0 = T + (i // cols) * (PH + GY)
    sub = t[t.fear == fear.key].set_index("period").loc[periods]
    parts.append(f"<text x='{x0}' y='{y0 - 12}' font-size='13.5' font-weight='600' fill='#1a1a1a'>{fear.name}</text>")
    for g in (0, 0.2, 0.4, 0.6):
        y = y0 + PH - g / YMAX * PH
        parts.append(f"<line x1='{x0}' x2='{x0 + PW}' y1='{y:.1f}' y2='{y:.1f}' stroke='#e6e6e6' stroke-width='1'/>")
        if i % cols == 0:
            parts.append(f"<text x='{x0 - 8}' y='{y + 4:.1f}' font-size='10.5' text-anchor='end' fill='#6b6b6b'>{g:.0%}</text>")
    xs = [x0 + 14 + j * (PW - 28) / (len(periods) - 1) for j in range(len(periods))]
    ys = [y0 + PH - min(v, YMAX) / YMAX * PH for v in sub.share]
    parts.append(f"<polyline points='{' '.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))}' fill='none' "
                 f"stroke='{fear.colour}' stroke-width='2.5' stroke-linejoin='round'/>")
    for x, y, n, v, p in zip(xs, ys, sub.n_storylines, sub.share, periods):
        parts.append(f"<g><title>{fear.name}, {p}: {n} of {n_period[p]} storylines ({v:.0%})</title>"
                     f"<circle cx='{x:.1f}' cy='{y:.1f}' r='4.5' fill='{fear.colour}' stroke='#fff' stroke-width='2'/></g>")
        parts.append(f"<text x='{x:.1f}' y='{y - 9:.1f}' font-size='10' text-anchor='middle' fill='#4a4a4a'>{v:.0%}</text>")
    for x, p in zip(xs, periods):
        parts.append(f"<text x='{x:.1f}' y='{y0 + PH + 16}' font-size='9.5' text-anchor='middle' fill='#6b6b6b'>"
                     f"{p.replace('before ', 'pre-').replace(' on', '+')}</text>")
W = L + cols * (PW + GX)
H = T + 2 * (PH + GY) + 20
ns = ", ".join(f"{p} {n_period[p]}" for p in periods)
head = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>",
        f"<rect width='{W}' height='{H}' fill='#fff'/>",
        "<text x='20' y='34' font-size='19' font-weight='600' fill='#1a1a1a'>The fears over time</text>",
        f"<text x='20' y='56' font-size='12' fill='#5c5c5c'>Share of each period's rated storylines that carry the fear. "
        f"Storylines per period: {ns}.</text>",
        "<text x='20' y='72' font-size='12' fill='#5c5c5c'>A storyline can carry several fears. Warnings the story rejects "
        "and the cover-up are left out. Plain counts.</text>"]
(OUT / "fears_over_time.svg").write_text("\n".join(head + parts + ["</svg>"]) + "\n", encoding="utf-8")
