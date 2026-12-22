"""Exploration figure: what the storylines bear out about what makes us, by period, as 100% stacked bars:
nature (blue) at the bottom, heredity defeated (orange tones: by will, by nurture, unnamed) at the top,
together and open in grey between. Rated storylines that stage the question (what_makes_us not none),
settled codings (v1 inputs). A storyline's year is its work's. Plain counts.
Run: uv run runs/explore/nature_time/bars.py"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
V1 = ROOT / "results/why_they_fear_us/v1"
OUT = Path(__file__).parent
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
PERIODS = [("before 1990", 0, 1990), ("1990-2009", 1990, 2010), ("2010 on", 2010, 3000)]
# stack from the bottom: (value, label, colour, text ink)
STACK = [
    ("nature", "Nature", "#257de0", "#ffffff"),
    ("together", "Nature and nurture together", "#c9c8c4", "#1a1a1a"),
    ("open", "Left open", "#e4e3df", "#1a1a1a"),
    ("not_nature", "Heredity defeated, force unnamed", "#f9c5a6", "#1a1a1a"),
    ("nurture", "Heredity defeated by nurture", "#f4955c", "#1a1a1a"),
    ("will", "Heredity defeated by will", "#c8511a", "#ffffff"),
]

works = pd.read_csv(V1 / "inputs/codings/works.csv", dtype=str, keep_default_na=False)
units = pd.read_csv(V1 / "inputs/codings/units.csv", dtype=str, keep_default_na=False)
s = pd.read_csv(V1 / "portrayal/storylines.csv", dtype=str, keep_default_na=False)
s = s[s.portrayal != "not_rated"]
value = dict(zip(zip(units.imdb_id, units.unit, strict=True), units.what_makes_us, strict=True))
value |= {(i, "not_applicable"): v for i, v in zip(works.imdb_id, works.what_makes_us, strict=True)}
s["answer"] = [value[k] for k in zip(s.imdb_id, s.unit, strict=True)]
s = s.merge(works[["imdb_id", "year"]], on="imdb_id", validate="many_to_one")
s["period"] = [next(p for p, a, b in PERIODS if a <= int(y) < b) for y in s.year]
staged = s[~s.answer.isin(["none", "not_applicable"])]
assert set(staged.answer) <= {v for v, *_ in STACK}, set(staged.answer)
counts = pd.crosstab(staged.answer, staged.period).reindex([v for v, *_ in STACK], fill_value=0)[[p for p, *_ in PERIODS]]
n_staged = counts.sum()
n_all = s.groupby("period").size()
counts.to_csv(OUT / "answers_by_period.csv")
print(counts.to_string()); print("staged:", n_staged.to_dict(), "of rated:", n_all.to_dict())

W, H, L, T, PH, BW = 940, 560, 80, 110, 360, 120
gap = (520 - L - 3 * BW) / 2
p = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>",
     f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
     "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Nature or not: what the stories bear out</text>",
     f"<text x='20' y='54' font-size='12' fill='#5c5c5c'>Storylines that deal with what made a character who they are and take a stance: "
     f"{n_staged.sum()} of {len(s)} rated.</text>",
     "<text x='20' y='70' font-size='12' fill='#5c5c5c'>Share of each period's storylines; the number in a segment is its storylines. "
     "Plain counts, both batches.</text>"]
for g in (0, 0.25, 0.5, 0.75, 1):
    y = T + PH - g * PH
    p.append(f"<line x1='{L - 6}' x2='{L + 3 * BW + 2 * gap + 6}' y1='{y:.1f}' y2='{y:.1f}' stroke='#ececec'/>"
             f"<text x='{L - 12}' y='{y + 4:.1f}' font-size='11' text-anchor='end' fill='#6b6b6b'>{g:.0%}</text>")
for j, (period, *_) in enumerate(PERIODS):
    x = L + j * (BW + gap)
    y = T + PH
    total = n_staged[period]
    for v, label, colour, ink in STACK:
        k = int(counts.loc[v, period])
        if not k:
            continue
        h = k / total * PH
        y -= h
        p.append(f"<g><title>{period}: {label}, {k} of {total} storylines ({k / total:.0%})</title>"
                 f"<rect x='{x}' y='{y + 1:.1f}' width='{BW}' height='{max(h - 2, 1):.1f}' fill='{colour}'/></g>")
        if h >= 16:
            p.append(f"<text x='{x + BW / 2}' y='{y + h / 2 + 4:.1f}' font-size='11.5' text-anchor='middle' fill='{ink}'>"
                     f"{k} ({k / total:.0%})</text>")
    p.append(f"<text x='{x + BW / 2}' y='{T + PH + 20}' font-size='12.5' text-anchor='middle' fill='#1a1a1a'>{period}</text>"
             f"<text x='{x + BW / 2}' y='{T + PH + 36}' font-size='11' text-anchor='middle' fill='#6b6b6b'>{total} storylines</text>")
# legend, top to bottom as the stack reads
lx, ly = 560, T + 10
for v, label, colour, _ in reversed(STACK):
    p.append(f"<rect x='{lx}' y='{ly - 11}' width='14' height='14' rx='2' fill='{colour}'/>"
             f"<text x='{lx + 22}' y='{ly}' font-size='12.5' fill='#1a1a1a'>{label}</text>")
    ly += 26
p.append(f"<text x='{lx}' y='{ly + 10}' font-size='11' fill='#5c5c5c'>Orange: heredity defeated. Blue: nature.</text>")
p.append(f"<text x='20' y='{H - 14}' font-size='11' fill='#5c5c5c'>A storyline's year is its work's (a series' storylines take "
         "its first year). Codings settled 2026-12-22.</text>")
(OUT / "nature_by_period.svg").write_text("\n".join([*p, "</svg>"]) + "\n", encoding="utf-8")
