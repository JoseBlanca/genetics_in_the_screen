"""Exploration figure: the moral tensions the storylines stage and which side the work takes.
One row per tension, its length the rated storylines that stage it; the segments are the work's answer:
pole 1 (the good that limits or is owed, blue) at the left, pole 2 (orange) at the right, the answers
that rank neither in grey between. Unit: storyline-tension pair; a storyline staging a tension in several
scenes with different answers counts once, as "differs by scene". All entries, central and secondary.
Settled codings (v1 inputs). Plain counts.
Run: uv run runs/explore/tensions/figure.py"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
V1 = ROOT / "results/why_they_fear_us/v1"
OUT = Path(__file__).parent
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
# code: (title, pole 1, pole 2), from the conflicts sheet's table of tensions
TENSIONS = {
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
# left to right: (answer, label, colour, text ink)
STACK = [
    ("pole_1", "Sides with pole 1", "#257de0", "#ffffff"),
    ("compromise", "Keeps both (compromise)", "#a9a8a4", "#1a1a1a"),
    ("tragic", "Both lose (tragic)", "#8a8985", "#ffffff"),
    ("open", "Will not rank them (open)", "#d6d5d1", "#1a1a1a"),
    ("differs", "Differs by scene", "#ecebe7", "#1a1a1a"),
    ("pole_2", "Sides with pole 2", "#c8511a", "#ffffff"),
]

conflicts = pd.read_csv(V1 / "inputs/codings/conflicts.csv", dtype=str, keep_default_na=False)
s = pd.read_csv(V1 / "portrayal/storylines.csv", dtype=str, keep_default_na=False)
rated = s[s.portrayal != "not_rated"]
t = conflicts[conflicts.code.isin(TENSIONS)]
t = t.merge(s, on=["imdb_id", "unit"], how="left", validate="many_to_one")
assert t.portrayal.notna().all()
n_unrated = int((t.portrayal == "not_rated").sum())
t = t[t.portrayal != "not_rated"]
assert set(t.answer) <= {a for a, *_ in STACK}, set(t.answer)
pairs = t.groupby(["imdb_id", "unit", "code"]).answer.agg(lambda a: a.iloc[0] if a.nunique() == 1 else "differs").reset_index()
counts = pd.crosstab(pairs.code, pairs.answer).reindex(columns=[a for a, *_ in STACK], fill_value=0)
counts["storylines"] = counts.sum(axis=1)
counts = counts.sort_values("storylines", ascending=False)
counts.to_csv(OUT / "tension_answers.csv")
n_staging = pairs[["imdb_id", "unit"]].drop_duplicates().shape[0]
total = counts[[a for a, *_ in STACK]].sum()
print(counts.to_string()); print("all:", total.to_dict())
print(f"storylines staging a tension: {n_staging} of {len(rated)} rated; entries of unrated storylines left out: {n_unrated}")
central = t[t.centrality == "central"].groupby(["imdb_id", "unit", "code"]).answer.agg(
    lambda a: a.iloc[0] if a.nunique() == 1 else "differs").value_counts()
print("central entries only:", central.to_dict())

W, L, T, ROW, BAR = 940, 250, 160, 44, 20
MAXW = 360
scale = MAXW / counts.storylines.max()
H = T + ROW * len(counts) + 70
p = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>",
     f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
     "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>The tensions the stories stage, and the side they take</text>",
     f"<text x='20' y='54' font-size='12' fill='#5c5c5c'>Storylines that weigh two goods against each other and grant both: "
     f"{n_staging} of {len(rated)} rated. A storyline counts once under each tension it stages.</text>",
     "<text x='20' y='70' font-size='12' fill='#5c5c5c'>Bar length: storylines. Segments: the side the work endorses (not who wins). "
     "Pole 1, written left of the bar, is the good that limits or is owed.</text>"]
for j, (a, label, colour, _) in enumerate(STACK):
    lx, ly = 20 + (j % 3) * 250, T - 62 + (j // 3) * 22
    p.append(f"<rect x='{lx}' y='{ly - 11}' width='14' height='14' rx='2' fill='{colour}'/>"
             f"<text x='{lx + 20}' y='{ly}' font-size='12' fill='#1a1a1a'>{label} ({int(total[a])})</text>")
for i, (code, row) in enumerate(counts.iterrows()):
    title, pole1, pole2 = TENSIONS[code]
    y = T + i * ROW
    p.append(f"<text x='{L - 12}' y='{y + 6}' font-size='13' font-weight='600' text-anchor='end' fill='#1a1a1a'>{title}</text>"
             f"<text x='{L - 12}' y='{y + 22}' font-size='11.5' text-anchor='end' fill='#5c5c5c'>{pole1}</text>")
    x = L
    for a, label, colour, ink in STACK:
        k = int(row[a])
        if not k:
            continue
        w = k * scale
        p.append(f"<g><title>{title}: {label.lower()}, {k} of {row.storylines} storylines</title>"
                 f"<rect x='{x + 1:.1f}' y='{y + 3}' width='{max(w - 2, 1):.1f}' height='{BAR}' fill='{colour}'/></g>")
        if w >= 18:
            p.append(f"<text x='{x + w / 2:.1f}' y='{y + 17}' font-size='11' text-anchor='middle' fill='{ink}'>{k}</text>")
        x += w
    p.append(f"<text x='{x + 8:.1f}' y='{y + 18}' font-size='11.5' fill='#5c5c5c'>{pole2}"
             f"<tspan fill='#1a1a1a' font-weight='600' dx='10'>{row.storylines}</tspan></text>")
p.append(f"<text x='20' y='{H - 30}' font-size='11' fill='#5c5c5c'>Grey: the work does not rank the goods. "
         "Differs by scene: the storyline stages the tension more than once and answers it both ways.</text>")
p.append(f"<text x='20' y='{H - 14}' font-size='11' fill='#5c5c5c'>Central and secondary tensions. Plain counts, both batches. "
         "Codings settled 2026-12-22.</text>")
(OUT / "tensions.svg").write_text("\n".join([*p, "</svg>"]) + "\n", encoding="utf-8")
