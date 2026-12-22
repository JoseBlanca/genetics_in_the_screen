"""Exploration figures: works per decade (film / TV), and selected tags over time (small panels).
Reads works_by_decade.csv and tags_by_period.csv from population.py. Run after it."""
from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
FILM, TV = "#257de0", "#f47230"

# ---- works per decade ----
c = pd.read_csv(OUT / "works_by_decade.csv", index_col=0)
W, H, L, T, PH = 820, 420, 70, 90, 260
bw = (W - L - 40) / len(c)
top = 450
p = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>",
     f"<rect width='{W}' height='{H}' fill='#fff'/>",
     "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Works about genetics, by decade</text>",
     f"<text x='20' y='54' font-size='12' fill='#5c5c5c'>{c.works_all.sum()} works in the database in scope (no documentaries); "
     "a series counts once, in the decade it started. The 2020s run to 2026.</text>"]
for g in (0, 100, 200, 300, 400):
    y = T + PH - g / top * PH
    p.append(f"<line x1='{L}' x2='{W - 30}' y1='{y:.1f}' y2='{y:.1f}' stroke='#e6e6e6'/>"
             f"<text x='{L - 8}' y='{y + 4:.1f}' font-size='11' text-anchor='end' fill='#6b6b6b'>{g}</text>")
for i, (dec, r) in enumerate(c.iterrows()):
    x = L + i * bw + 6
    hf, ht = r.works_film / top * PH, r.works_tv / top * PH
    yb = T + PH
    p.append(f"<g><title>{dec}: {r.works_film} films, {r.works_tv} TV works</title>"
             f"<rect x='{x:.1f}' y='{yb - hf:.1f}' width='{bw - 12:.1f}' height='{max(hf, 0):.1f}' fill='{FILM}'/>"
             f"<rect x='{x:.1f}' y='{yb - hf - ht - (2 if ht else 0):.1f}' width='{bw - 12:.1f}' height='{max(ht, 0):.1f}' fill='{TV}'/></g>")
    p.append(f"<text x='{x + (bw - 12) / 2:.1f}' y='{yb - hf - ht - 8:.1f}' font-size='11.5' text-anchor='middle' fill='#1a1a1a'>{r.works_all}</text>")
    p.append(f"<text x='{x + (bw - 12) / 2:.1f}' y='{yb + 18}' font-size='11' text-anchor='middle' fill='#4a4a4a'>{dec.replace('before ', 'pre-')}</text>")
for j, (lab, col) in enumerate((("Films", FILM), ("TV (series and episodes)", TV))):
    p.append(f"<rect x='{L + j * 120}' y='{H - 36}' width='12' height='12' rx='2' fill='{col}'/>"
             f"<text x='{L + j * 120 + 18}' y='{H - 26}' font-size='12' fill='#1a1a1a'>{lab}</text>")
(OUT / "works_by_decade.svg").write_text("\n".join([*p, "</svg>"]) + "\n", encoding="utf-8")

# ---- tags over time ----
t = pd.read_csv(OUT / "tags_by_period.csv", header=[0, 1], index_col=0)
periods = list(t["n"].columns)
n_works = {"before 1960": 18, "1960s": 17, "1970s": 47, "1980s": 74, "1990s": 190, "2000s": 316, "2010s": 422, "2020s": 231}
TAGS = [("eugenics", "Eugenics"), ("heredity", "Heredity"), ("genetic_engineering", "Genetic engineering"),
        ("cloning", "Cloning"), ("mutants", "Mutants"), ("bioweapon", "Bioweapons"),
        ("dna_identification", "DNA identification"), ("genetic_testing", "Genetic testing"), ("zombies", "Zombies")]
PW, PH2, GX, GY, L2, T2, YMAX, cols = 240, 140, 40, 72, 60, 110, 0.8, 3
W2 = L2 + cols * (PW + GX)
H2 = T2 + 3 * (PH2 + GY)
q = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W2}' height='{H2}' viewBox='0 0 {W2} {H2}' {FONT}>",
     f"<rect width='{W2}' height='{H2}' fill='#fff'/>",
     "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Themes over time</text>",
     "<text x='20' y='54' font-size='12' fill='#5c5c5c'>Share of each period's works with the theme (AI-assigned tags). "
     "Works per period: " + ", ".join(f"{k} {v}" for k, v in n_works.items()) + ".</text>",
     "<text x='20' y='70' font-size='12' fill='#5c5c5c'>The first two periods are small (18 and 17 works): read their "
     "points as a few works. A series counts once.</text>"]
for i, (tag, name) in enumerate(TAGS):
    x0, y0 = L2 + (i % cols) * (PW + GX), T2 + (i // cols) * (PH2 + GY)
    q.append(f"<text x='{x0}' y='{y0 - 12}' font-size='13.5' font-weight='600' fill='#1a1a1a'>{name}</text>")
    for g in (0, 0.25, 0.5, 0.75):
        y = y0 + PH2 - g / YMAX * PH2
        q.append(f"<line x1='{x0}' x2='{x0 + PW}' y1='{y:.1f}' y2='{y:.1f}' stroke='#e6e6e6'/>")
        if i % cols == 0:
            q.append(f"<text x='{x0 - 8}' y='{y + 4:.1f}' font-size='10.5' text-anchor='end' fill='#6b6b6b'>{g:.0%}</text>")
    xs = [x0 + 10 + j * (PW - 20) / (len(periods) - 1) for j in range(len(periods))]
    sh = [float(t[("share", pp)][tag]) for pp in periods]
    nn = [int(t[("n", pp)][tag]) for pp in periods]
    ys = [y0 + PH2 - min(v, YMAX) / YMAX * PH2 for v in sh]
    q.append(f"<polyline points='{' '.join(f'{x:.1f},{y:.1f}' for x, y in zip(xs, ys))}' fill='none' stroke='#257de0' "
             "stroke-width='2.3' stroke-linejoin='round'/>")
    for j, (x, y, v, k, pp) in enumerate(zip(xs, ys, sh, nn, periods)):
        faint = j < 2
        q.append(f"<g><title>{name}, {pp}: {k} of {n_works[pp]} works ({v:.0%})</title><circle cx='{x:.1f}' cy='{y:.1f}' r='4' "
                 f"fill='{'#ffffff' if faint else '#257de0'}' stroke='#257de0' stroke-width='2'/></g>")
    for x, pp in zip(xs[::2], periods[::2]):
        q.append(f"<text x='{x:.1f}' y='{y0 + PH2 + 16}' font-size='9.5' text-anchor='middle' fill='#6b6b6b'>"
                 f"{pp.replace('before ', 'pre-')}</text>")
q.append(f"<text x='20' y='{H2 - 14}' font-size='11' fill='#5c5c5c'>Hollow points: periods of fewer than 20 works.</text>")
(OUT / "tags_over_time.svg").write_text("\n".join([*q, "</svg>"]) + "\n", encoding="utf-8")
