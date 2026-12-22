"""Exploration figure: for each tension, how much the storylines favour one good or stay undecided.
A bar centred on the undecided middle (the curator, 2026-12-22): the share siding with pole 1 to the left,
the undecided share (compromise, open, tragic, answered both ways) across the centre, the share siding with
pole 2 to the right. The dot: the mean position on a scale pole 1 = 0, undecided = 50, pole 2 = 100, drawn
on the same axis (it falls at the share for pole 2 minus the share for pole 1); the whisker its 95% credible
interval, from a uniform Dirichlet(1, 1, 1) prior on the three shares (the dot is the posterior mean, so a
thin row is pulled toward the middle). Reads v1/tensions/tension_counts.csv. Plain counts.
Run: uv run runs/explore/tensions/centred.py"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "code/analysis"))
from tension_sides import TENSIONS  # noqa: E402

SEED, DRAWS, PRIOR = 20261222, 100_000, 1.0
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
BLUE, GREY, ORANGE, INK, MUTED, FAINT = "#257de0", "#c9c8c4", "#c8511a", "#1a1a1a", "#5c5c5c", "#6b6b6b"

c = pd.read_csv(ROOT / "results/why_they_fear_us/v1/tensions/tension_counts.csv")
rng = np.random.default_rng(SEED)
rows = []
for r in c.itertuples(index=False):
    counts = np.array([r.n_pole_1, r.n_unranked, r.n_pole_2])
    draws = rng.dirichlet(counts + PRIOR, DRAWS)
    position = 50 * draws[:, 1] + 100 * draws[:, 2]  # pole 1 = 0, undecided = 50, pole 2 = 100
    rows.append({"code": r.code, "n_pole_1": r.n_pole_1, "n_undecided": r.n_unranked, "n_pole_2": r.n_pole_2,
                 "n_storylines": r.n_storylines, "observed_mean": round((50 * r.n_unranked + 100 * r.n_pole_2) / r.n_storylines, 1),
                 "posterior_mean": round(float(position.mean()), 1), "low": round(float(np.quantile(position, 0.025)), 1),
                 "high": round(float(np.quantile(position, 0.975)), 1)})
t = pd.DataFrame(rows).sort_values(["n_storylines", "code"], ascending=[False, True], ignore_index=True)
t.to_csv(OUT / "centred.csv", index=False)
print(t.to_string())

W, T, ROW = 1000, 150, 56
CX, HALF = 520, 190  # the centre of the axis and the length of 100% of a row's storylines
H = T + ROW * len(t) + 70


def x_of_share(share: float) -> float:  # share from -1 (all pole 1) to +1 (all pole 2)
    return CX + share * HALF


def x_of_position(position: float) -> float:  # 0..100, 50 undecided
    return x_of_share((position - 50) / 50)


n_all = int(t.n_storylines.sum())
p = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>",
     f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
     f"<text x='20' y='32' font-size='19' font-weight='600' fill='{INK}'>How much the stories favour one good, or stay undecided</text>",
     f"<text x='20' y='54' font-size='12' fill='{MUTED}'>Bar: the storylines of each tension, those siding with the left-hand good to the left, "
     "the undecided across the centre, those siding with the right-hand good to the right.</text>",
     f"<text x='20' y='70' font-size='12' fill='{MUTED}'>Dot: the mean position, from 0 (all for the left good) through 50 (undecided) to 100 "
     "(all for the right good); whisker: its 95% credible interval.</text>"]
legend = [(BLUE, "sides with the left-hand good"), (GREY, "undecided: compromise, open, tragic, or both ways"), (ORANGE, "sides with the right-hand good")]
lx = 20
for colour, label in legend:
    p.append(f"<rect x='{lx}' y='{T - 62}' width='14' height='14' rx='2' fill='{colour}'/>"
             f"<text x='{lx + 20}' y='{T - 51}' font-size='12' fill='{INK}'>{label}</text>")
    lx += 20 + 6.6 * len(label) + 26
for position, label in ((0, "0: all for the left good"), (50, "50: undecided"), (100, "100: all for the right good")):
    x = x_of_position(position)
    p.append(f"<line x1='{x}' x2='{x}' y1='{T - 22}' y2='{H - 58}' stroke='{'#c9c8c4' if position == 50 else '#ececec'}' "
             f"{'stroke-dasharray=\"3 3\"' if position == 50 else ''}/>"
             f"<text x='{x}' y='{T - 28}' font-size='11' text-anchor='middle' fill='{FAINT}'>{label}</text>")
p.append(f"<text x='{W - 30}' y='{T - 42}' font-size='11' text-anchor='end' fill='{FAINT}'>storylines</text>"
         f"<text x='{W - 30}' y='{T - 28}' font-size='11' text-anchor='end' fill='{FAINT}'>left · undecided · right</text>")
for i, r in enumerate(t.itertuples(index=False)):
    title, pole1, pole2 = TENSIONS[r.code].title, TENSIONS[r.code].pole_1, TENSIONS[r.code].pole_2
    y = T + i * ROW
    n = r.n_storylines
    left, mid, right = r.n_pole_1 / n, r.n_undecided / n, r.n_pole_2 / n
    yb = y + 10
    p.append(f"<text x='20' y='{y + 4}' font-size='13' font-weight='600' fill='{INK}'>{title}</text>"
             f"<text x='{x_of_share(-1) - 10}' y='{y + 26}' font-size='11.5' text-anchor='end' fill='{MUTED}'>{pole1}</text>"
             f"<text x='{x_of_share(1) + 10}' y='{y + 26}' font-size='11.5' fill='{MUTED}'>{pole2}</text>"
             f"<line x1='{x_of_share(-1)}' x2='{x_of_share(1)}' y1='{yb + 11}' y2='{yb + 11}' stroke='#ececec' stroke-width='2'/>")
    segments = [(-(mid / 2) - left, left, BLUE, "side with " + pole1, r.n_pole_1),
                (-(mid / 2), mid, GREY, "undecided", r.n_undecided),
                (mid / 2, right, ORANGE, "side with " + pole2, r.n_pole_2)]
    for start, width, colour, what, k in segments:
        if not k:
            continue
        p.append(f"<g><title>{title}: {k} of {n} storylines {what} ({width:.0%})</title>"
                 f"<rect x='{x_of_share(start) + 1:.1f}' y='{yb}' width='{max(width * HALF - 2, 1):.1f}' height='22' fill='{colour}'/></g>")
    xm = x_of_position(r.posterior_mean)
    p.append(f"<g><title>{title}: mean position {r.posterior_mean:.0f} (95% credible interval {r.low:.0f}-{r.high:.0f}; "
             f"observed {r.observed_mean:.0f})</title>"
             f"<line x1='{x_of_position(r.low):.1f}' x2='{x_of_position(r.high):.1f}' y1='{yb + 11}' y2='{yb + 11}' stroke='{INK}' stroke-width='2'/>"
             f"<line x1='{x_of_position(r.low):.1f}' x2='{x_of_position(r.low):.1f}' y1='{yb + 6}' y2='{yb + 16}' stroke='{INK}' stroke-width='2'/>"
             f"<line x1='{x_of_position(r.high):.1f}' x2='{x_of_position(r.high):.1f}' y1='{yb + 6}' y2='{yb + 16}' stroke='{INK}' stroke-width='2'/>"
             f"<circle cx='{xm:.1f}' cy='{yb + 11}' r='6.5' fill='{INK}' stroke='#ffffff' stroke-width='2'/></g>")
    p.append(f"<text x='{W - 30}' y='{y + 26}' font-size='12' text-anchor='end' fill='{INK}'>{r.n_pole_1} · {r.n_undecided} · {r.n_pole_2}"
             f"<tspan fill='{MUTED}'>  ({n})</tspan></text>")
p.append(f"<text x='20' y='{H - 30}' font-size='11' fill='{MUTED}'>The dot is the posterior mean under a uniform prior on the three shares, so "
         "a tension with few storylines is pulled toward the middle and its interval is wide.</text>")
p.append(f"<text x='20' y='{H - 14}' font-size='11' fill='{MUTED}'>{n_all} storyline-tension pairs; storylines rated for portrayal or not; "
         "central and secondary tensions. Plain counts.</text>")
(OUT / "centred.svg").write_text("\n".join([*p, "</svg>"]) + "\n", encoding="utf-8")
