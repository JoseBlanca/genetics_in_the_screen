"""Exploration figure: the themes over time, one panel per theme stacked on a shared time axis, with a
grey panel of the number of works on top (the curator, 2026-12-22). Theme panels share one scale
(0-80%) so their heights compare. Reads tags_by_period.csv. Run after population.py."""
from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
t = pd.read_csv(OUT / "tags_by_period.csv", header=[0, 1], index_col=0)
periods = list(t["n"].columns)
N = {"before 1960": 18, "1960s": 17, "1970s": 47, "1980s": 74, "1990s": 190, "2000s": 316, "2010s": 422, "2020s": 231}
THEMES = [  # in the order of their peaks (the curator, 2026-12-22)
    ("eugenics_or_nature_nurture", "Eugenics or nature vs nurture", "#257de0"),
    ("mutants", "Mutants", "#f2a600"),
    ("cloning", "Cloning", "#00b894"),
    ("genetic_engineering", "Genetic engineering", "#f47230"),
]
# Events marked with an arrow (the curator's choice, 2026-12-22): (theme, year, label)
EVENTS = {
    "eugenics_or_nature_nurture": (1946.5, "1946-47 Nuremberg Doctors' Trial"),
    "mutants": (1952, "1952 first H-bomb test"),
    "cloning": (1978, "1978 first test-tube baby"),
    "genetic_engineering": (1975, "1975 Asilomar: recombinant DNA reaches the news"),
}
# An event sits on the point of the period that contains it (the curator, 2026-12-22): a point is its
# whole period. Period starts, in order:
STARTS = [0, 1960, 1970, 1980, 1990, 2000, 2010, 2020]
GREY = "#8a8984"
W, L, R, T, PH, GAP, YMAX = 790, 260, 60, 100, 96, 40, 0.8
xs = [L + 18 + j * (W - L - R - 36) / (len(periods) - 1) for j in range(len(periods))]
p: list[str] = []


def year_x(year: float) -> float:
    """x of the point of the period that contains the year."""
    return xs[max(k for k, start in enumerate(STARTS) if year >= start)]


def event(y0: float, ys: list[float], year: float, label: str) -> None:
    """A downward arrow to the curve at the event's year, its label at the top of the panel."""
    x = year_x(year)
    j = max(0, min(len(xs) - 2, next((i for i in range(len(xs) - 1) if x < xs[i + 1]), len(xs) - 2)))
    f = (x - xs[j]) / (xs[j + 1] - xs[j])
    y_curve = ys[j] + f * (ys[j + 1] - ys[j])
    top = y0 - 6
    if y_curve - top < 50:  # the curve is near the top: point up at it from the bottom of the panel
        bottom = y0 + PH
        p.append(f"<path d='M {x:.1f} {bottom:.1f} L {x:.1f} {y_curve + 18:.1f}' stroke='#3d3d3d' stroke-width='1.3' "
                 "stroke-dasharray='3 2'/>")
        p.append(f"<path d='M {x - 4:.1f} {y_curve + 22:.1f} L {x:.1f} {y_curve + 15:.1f} L {x + 4:.1f} {y_curve + 22:.1f}' "
                 "fill='none' stroke='#3d3d3d' stroke-width='1.5'/>")
        p.append(f"<text x='{x + 6:.1f}' y='{bottom - 6:.1f}' font-size='11' font-style='italic' fill='#3d3d3d'>{label}</text>")
        return
    p.append(f"<path d='M {x:.1f} {top + 6:.1f} L {x:.1f} {y_curve - 20:.1f}' stroke='#3d3d3d' stroke-width='1.3' "
             "stroke-dasharray='3 2'/>")
    p.append(f"<path d='M {x - 4:.1f} {y_curve - 24:.1f} L {x:.1f} {y_curve - 17:.1f} L {x + 4:.1f} {y_curve - 24:.1f}' "
             "fill='none' stroke='#3d3d3d' stroke-width='1.5'/>")
    p.append(f"<text x='{x + 6:.1f}' y='{top + 4:.1f}' font-size='11' font-style='italic' fill='#3d3d3d'>{label}</text>")


def panel(y0: float, title: str, sub: str, col: str, values: list[float], ymax: float, labels: list[str],
          tips: list[str], ticks: list[tuple[float, str]], mark: tuple[float, str] | None = None) -> None:
    p.append(f"<text x='{L - 44}' y='{y0 + PH / 2 - 2}' font-size='13.5' font-weight='600' text-anchor='end' fill='#1a1a1a'>{title}</text>")
    p.append(f"<text x='{L - 44}' y='{y0 + PH / 2 + 14}' font-size='11' text-anchor='end' fill='#6b6b6b'>{sub}</text>")
    for v, lab in ticks:
        y = y0 + PH - v / ymax * PH
        p.append(f"<line x1='{L}' x2='{W - R}' y1='{y:.1f}' y2='{y:.1f}' stroke='#ececec'/>"
                 f"<text x='{L - 6}' y='{y + 3.5:.1f}' font-size='9.5' text-anchor='end' fill='#9a9a9a'>{lab}</text>")
    ys = [y0 + PH - min(v, ymax) / ymax * PH for v in values]
    area = f"M {xs[0]:.1f} {y0 + PH:.1f} " + " ".join(f"L {x:.1f} {y:.1f}" for x, y in zip(xs, ys)) + f" L {xs[-1]:.1f} {y0 + PH:.1f} Z"
    p.append(f"<path d='{area}' fill='{col}' fill-opacity='0.12'/>")
    p.append(f"<polyline points='{' '.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))}' fill='none' stroke='{col}' "
             "stroke-width='2.4' stroke-linejoin='round'/>")
    for j, (x, y, lab, tip) in enumerate(zip(xs, ys, labels, tips)):
        hollow = j < 2 and col != GREY
        p.append(f"<g><title>{tip}</title><circle cx='{x:.1f}' cy='{y:.1f}' r='4' fill='{'#ffffff' if hollow else col}' "
                 f"stroke='{col if hollow else '#ffffff'}' stroke-width='1.8'/></g>")
        p.append(f"<text x='{x:.1f}' y='{y - 8:.1f}' font-size='10' text-anchor='middle' fill='#4a4a4a'>{lab}</text>")
    if mark:
        event(y0, ys, *mark)


y0 = T
counts = [N[pp] for pp in periods]
panel(y0, "Works", "per period", GREY, counts, 450, [str(c) for c in counts],
      [f"{pp}: {N[pp]} works" for pp in periods], [(0, "0"), (200, "200"), (400, "400")])
for key, name, col in THEMES:
    y0 += PH + GAP
    sh = [float(t[("share", pp)][key]) for pp in periods]
    nn = [int(t[("n", pp)][key]) for pp in periods]
    panel(y0, name, "share of the period's works", col, sh, YMAX, [f"{v:.0%}" for v in sh],
          [f"{name}, {pp}: {k} of {N[pp]} works ({v:.0%})" for pp, k, v in zip(periods, nn, sh)],
          [(0, "0%"), (0.4, "40%"), (0.8, "80%")], EVENTS[key])
y_axis = y0 + PH + 20
for x, pp in zip(xs, periods):
    p.append(f"<text x='{x:.1f}' y='{y_axis}' font-size='11.5' text-anchor='middle' fill='#4a4a4a'>{pp.replace('before ', 'pre-')}</text>")
H = y_axis + 40
head = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H:.0f}' viewBox='0 0 {W} {H:.0f}' {FONT}>",
        f"<rect width='{W}' height='{H:.0f}' fill='#fff'/>",
        "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Themes of genetics fiction over time</text>",
        "<text x='20' y='54' font-size='12' fill='#5c5c5c'>1,315 works in the database (no documentaries; a series counts "
        "once, in the decade it started). Themes are AI-assigned tags.</text>",
        "<text x='20' y='70' font-size='12' fill='#5c5c5c'>The theme panels share one scale. Hollow points: the two early "
        "periods, 18 and 17 works. Arrows: events, at the point of their period.</text>"]
foot = [f"<text x='20' y='{H - 12:.0f}' font-size='11' fill='#5c5c5c'>The 2020s run to 2026. Eugenics or nature vs nurture: "
        "works with either tag.</text>"]
(OUT / "themes_stacked.svg").write_text("\n".join([*head, *p, *foot, "</svg>"]) + "\n", encoding="utf-8")
