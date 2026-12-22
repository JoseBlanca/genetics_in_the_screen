"""Exploration figure: which good each tension's stories side with, as a dot on a line between the two goods.
Dot: share of the storylines that take a side (pole_1 or pole_2) that side with pole 2 (right); whisker: 95%
Wilson interval. Storylines that rank neither good (compromise, open, tragic, differs by scene) do not move
the dot; their count is written. Tensions with fewer than MIN_SIDED sided storylines are drawn faded.
Reads tension_answers.csv written by figure.py (storyline-tension pairs, rated storylines).
Run: uv run runs/explore/tensions/figure.py && uv run runs/explore/tensions/dots.py"""
import math
import sys
from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent
sys.path.insert(0, str(OUT))
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
MIN_SIDED = 5
TITLES = {  # code: (title, pole 1, pole 2)
    "MT-A1": ("The natural order against the creation", "the order of things", "what the making brings"),
    "MT-A2": ("The veiled against the known", "leaving it unknown", "knowing"),
    "MT-B1": ("My own against others", "outsiders", "my family or people"),
    "MT-B2": ("One against another", "one person", "another"),
    "MT-B3": ("The one against the many", "the one", "the many"),
    "MT-C1": ("Dignity against use", "the being's dignity", "its use"),
    "MT-D1": ("Others against me", "others", "me"),
    "MT-D2": ("Protection against freedom", "being kept safe", "being free"),
    "MT-D3": ("My family against me", "my family", "me"),
    "MT-D4": ("Tradition against freedom", "tradition", "living otherwise"),
    "MT-E3": ("Punishment against mercy", "punishment", "mercy"),
    "WK": ("Two ways of knowing", "the established way", "the challenger's"),
}


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    centre = (k + z * z / 2) / (n + z * z)
    half = z * math.sqrt(k * (n - k) / n + z * z / 4) / (n + z * z)
    return centre - half, centre + half


c = pd.read_csv(OUT / "tension_answers.csv", index_col="code")
c["sided"] = c.pole_1 + c.pole_2
c["unranked"] = c.storylines - c.sided
c["share"] = c.pole_2 / c.sided
c = c.sort_values(["sided", "storylines"], ascending=False)
print(c[["pole_1", "pole_2", "unranked", "share"]].round(2).to_string())

W, T, ROW = 980, 130, 52
X0, X1 = 330, 700  # the line from pole 1 (0%) to pole 2 (100%)
H = T + ROW * len(c) + 60
BLUE, ORANGE, INK, MUTED = "#257de0", "#c8511a", "#1a1a1a", "#5c5c5c"
p = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>",
     f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
     "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Which good the stories side with</text>",
     f"<text x='20' y='54' font-size='12' fill='{MUTED}'>Each line runs between a tension's two goods; the dot is the share of the storylines "
     "that take a side which take the right-hand good.</text>",
     f"<text x='20' y='70' font-size='12' fill='{MUTED}'>Whisker: 95% interval (wide when few storylines). Left: the good that limits "
     "or is owed. Faded: fewer than 5 storylines take a side.</text>"]
for g in (0, 0.5, 1):
    x = X0 + g * (X1 - X0)
    p.append(f"<line x1='{x}' x2='{x}' y1='{T - 22}' y2='{H - 50}' stroke='{'#c9c8c4' if g == 0.5 else '#ececec'}' "
             f"{'stroke-dasharray=\"3 3\"' if g == 0.5 else ''}/>"
             f"<text x='{x}' y='{T - 28}' font-size='11' text-anchor='middle' fill='#6b6b6b'>{g:.0%}</text>")
p.append(f"<text x='{X1 + 140}' y='{T - 42}' font-size='11' fill='#6b6b6b'>storylines</text>"
         f"<text x='{X1 + 140}' y='{T - 28}' font-size='11' fill='#6b6b6b'>sided · not ranked</text>")
for i, (code, r) in enumerate(c.iterrows()):
    title, pole1, pole2 = TITLES[code]
    y = T + i * ROW
    faded = r.sided < MIN_SIDED
    op = " opacity='0.4'" if faded else ""
    lo, hi = wilson(int(r.pole_2), int(r.sided))
    s = r.share
    colour = BLUE if s < 0.5 else ORANGE if s > 0.5 else "#8a8985"
    p.append(f"<text x='20' y='{y + 4}' font-size='13' font-weight='600' fill='{INK}'{op}>{title}</text>"
             f"<text x='{X0 - 10}' y='{y + 22}' font-size='11.5' text-anchor='end' fill='{MUTED}'{op}>{pole1}</text>"
             f"<text x='{X1 + 10}' y='{y + 22}' font-size='11.5' fill='{MUTED}'{op}>{pole2}</text>"
             f"<g{op}><line x1='{X0}' x2='{X1}' y1='{y + 18}' y2='{y + 18}' stroke='#d6d5d1' stroke-width='2'/>"
             f"<line x1='{X0 + lo * (X1 - X0):.1f}' x2='{X0 + hi * (X1 - X0):.1f}' y1='{y + 18}' y2='{y + 18}' "
             f"stroke='{colour}' stroke-width='4' stroke-linecap='round' opacity='0.35'/>"
             f"<title>{title}: {int(r.pole_1)} side with {pole1}, {int(r.pole_2)} with {pole2}, "
             f"{int(r.unranked)} rank neither ({s:.0%} with {pole2}; 95% interval {lo:.0%}-{hi:.0%})</title>"
             f"<circle cx='{X0 + s * (X1 - X0):.1f}' cy='{y + 18}' r='7' fill='{colour}' stroke='#ffffff' stroke-width='2'/></g>"
             f"<text x='{X1 + 140}' y='{y + 22}' font-size='12' fill='{INK}'{op}><tspan font-weight='600'>{int(r.sided)}</tspan>"
             f"<tspan fill='{MUTED}'> · {int(r.unranked)}</tspan></text>")
p.append(f"<text x='20' y='{H - 26}' font-size='11' fill='{MUTED}'>Not ranked: compromise, left open, tragic, or answered both ways "
         "in different scenes. A storyline counts once under each tension it stages.</text>")
p.append(f"<text x='20' y='{H - 10}' font-size='11' fill='{MUTED}'>99 of 234 rated storylines stage a tension. Central and "
         "secondary tensions. Plain counts, both batches. Codings settled 2026-12-22.</text>")
(OUT / "tension_sides.svg").write_text("\n".join([*p, "</svg>"]) + "\n", encoding="utf-8")
