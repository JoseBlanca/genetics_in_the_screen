"""Exploration: the fear themes (groups of warnings agreed with the curator, 2026-12-22), with the harms
they cause and the goods they violate, as a mirrored heatmap: harms | themes | goods.

Unit: the rated storyline (v1/portrayal/storylines.csv). A storyline is in a theme when it has a
warning entry of one of the theme's codes. Links go through the acts:
- harm: an outcome of valence `harm` (facts, any patient) of an act in the entry's `acts`;
- good: an MV conflict of the same storyline whose `acts` share an act with the entry.
A cell is the share of the theme's storylines with that link. Before the targeted revision.
Plain counts. Run: uv run runs/explore/warnings/fear_themes.py"""

import json
from collections import defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
V1 = ROOT / "results/why_they_fear_us/v1"
OUT = Path(__file__).parent

THEMES = {
    "Science gone wrong": ["A6", "A2", "A1", "B5", "B6", "B8", "A10"],
    "The creation turns against us": ["A5", "A7", "A9"],
    "Biological weapons": ["A3", "A4", "B3"],
    "A society ranked by genes": ["B1", "B2", "B4", "B9", "C3", "B10", "C1", "B7", "D1", "D2", "A8"],
    "Altered human nature": ["C2", "C4"],
    "Defying death": ["C5"],
    "Fear turned on science": ["D3"],
    "Other warnings": ["other"],
}
HARMS = {"life": "Life", "body": "Body", "liberty": "Liberty", "mind": "Mind", "standing": "Standing",
         "bonds": "Bonds", "wealth": "Wealth", "genome": "Genome", "reproduction": "Reproduction"}
GOODS = {"MV-welfare": "Welfare", "MV-dignity": "Dignity", "MV-freedom": "Freedom", "MV-knowledge": "Knowledge",
         "MV-belonging": "Belonging", "MV-received_order": "Received order", "MV-esteem": "Esteem",
         "MV-possession": "Possession", "MV-security": "Security", "MV-integrity": "Integrity"}

theme_of = {c: t for t, codes in THEMES.items() for c in codes}
s = pd.read_csv(V1 / "portrayal/storylines.csv", dtype=str, keep_default_na=False)
s = s[s.portrayal != "not_rated"]
keys = set(zip(s.imdb_id, s.unit, strict=True))
w = pd.read_csv(V1 / "inputs/codings/warnings.csv", dtype=str, keep_default_na=False)
w = w[[k in keys for k in zip(w.imdb_id, w.unit, strict=True)]]
missing = set(w.warning) - set(theme_of)
assert not missing, missing
c = pd.read_csv(V1 / "inputs/codings/conflicts.csv", dtype=str, keep_default_na=False)
mv = c[c.code.str.startswith("MV-").to_numpy() & pd.Series([k in keys for k in zip(c.imdb_id, c.unit, strict=True)]).to_numpy()]

harm_by_act = defaultdict(set)
for i in w.imdb_id.unique():
    for a in json.loads((ROOT / "works/codings" / i / "facts.json").read_text())["actions"]:
        for p in a.get("patients", []):
            for o in p.get("outcomes", []):
                if o["valence"] == "harm":
                    harm_by_act[(i, str(a["order"]))].add(o["domain"])
goods_by_story = defaultdict(list)
for r in mv.itertuples():
    goods_by_story[(r.imdb_id, r.unit)].append((r.code, set(filter(None, r.acts.split("|")))))

members = defaultdict(set)
links = defaultdict(set)  # (theme, harm or good) -> storylines
for r in w.itertuples():
    key, theme = (r.imdb_id, r.unit), theme_of[r.warning]
    acts = set(filter(None, r.acts.split("|")))
    members[theme].add(key)
    for a in acts:
        for d in harm_by_act[(r.imdb_id, a)]:
            links[(theme, d)].add(key)
    for code, gacts in goods_by_story[key]:
        if acts & gacts:
            links[(theme, code)].add(key)

rows = []
for t in THEMES:
    n = len(members[t])
    for col in [*HARMS, *GOODS]:
        k = len(links[(t, col)])
        rows.append({"theme": t, "side": "harm" if col in HARMS else "good", "value": col,
                     "n_theme": n, "n_storylines": k, "share": round(k / n, 3) if n else 0})
table = pd.DataFrame(rows)
table.to_csv(OUT / "fear_themes.csv", index=False)
print(f"{len(s)} rated storylines; with a warning: {w[['imdb_id', 'unit']].drop_duplicates().shape[0]}")
for t in THEMES:
    print(f"  {t}: {len(members[t])} ({len(members[t]) / len(s):.0%})")
pv = table.pivot(index="theme", columns="value", values="share").reindex(list(THEMES))
print((pv[[*HARMS, *GOODS]] * 100).round(0).astype(int).rename(columns={**HARMS, **GOODS}).to_string())
json.dump({t: sorted(map(list, members[t])) for t in THEMES}, (OUT / "fear_theme_members.json").open("w"), indent=1)


# ---- the figure: harms | themes | goods, a cell = share of the theme's storylines ----
def _mix(a: str, b: str, t: float) -> str:
    ca = [int(a[i : i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i : i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(ca, cb, strict=True))


RAMPS = {"harm": ("#eef5fd", "#0e3d7e"), "good": ("#fef0e7", "#8f3609")}  # blue, orange (dataviz palette)
CELL_W, CELL_H, GAP = 46, 34, 2
LABEL_W, TOP, LEFT = 250, 200, 20
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
shares = {(r.theme, r.value): (r.share, r.n_storylines) for r in table.itertuples()}
theme_x = LEFT + len(HARMS) * (CELL_W + GAP) + 10
goods_x = theme_x + LABEL_W + 10
width = goods_x + len(GOODS) * (CELL_W + GAP) + LEFT
height = TOP + len(THEMES) * (CELL_H + GAP) + 70
parts = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' viewBox='0 0 {width} {height}' {FONT}>",
         f"<rect width='{width}' height='{height}' fill='#ffffff'/>",
         f"<text x='{LEFT}' y='28' font-size='18' font-weight='600' fill='#1a1a1a'>What the storylines fear, what it costs, what it violates</text>",
         f"<text x='{LEFT}' y='48' font-size='12' fill='#5c5c5c'>{len(s)} rated storylines; a cell is the share of the theme's storylines in which the theme's"
         "</text>", f"<text x='{LEFT}' y='64' font-size='12' fill='#5c5c5c'>acts cause that harm (left) or violate that good (right)</text>",
         f"<text x='{LEFT + len(HARMS) * (CELL_W + GAP) / 2}' y='{TOP - 118}' font-size='13' font-weight='600' text-anchor='middle' fill='#1a1a1a'>Harms caused</text>",
         f"<text x='{goods_x + len(GOODS) * (CELL_W + GAP) / 2}' y='{TOP - 118}' font-size='13' font-weight='600' text-anchor='middle' fill='#1a1a1a'>Goods violated</text>",
         f"<text x='{theme_x + LABEL_W / 2}' y='{TOP - 118}' font-size='13' font-weight='600' text-anchor='middle' fill='#1a1a1a'>Fear (storylines)</text>"]
for side, cols, x0 in (("harm", HARMS, LEFT), ("good", GOODS, goods_x)):
    for j, (col, name) in enumerate(cols.items()):
        cx = x0 + j * (CELL_W + GAP) + CELL_W / 2
        parts.append(f"<text transform='translate({cx + 4},{TOP - 8}) rotate(-50)' font-size='12' fill='#3d3d3d'>{name}</text>")
        for i, theme in enumerate(THEMES):
            y = TOP + i * (CELL_H + GAP)
            share, k = shares[(theme, col)]
            fill = _mix(*RAMPS[side], min(share / 0.75, 1)) if k else "#f5f5f5"
            ink = "#ffffff" if share >= 0.45 else "#1a1a1a"
            label = f"{round(share * 100)}" if k else "·"
            parts.append(f"<g><title>{theme} / {name}: {k} of {len(members[theme])} storylines ({share:.0%})</title>"
                         f"<rect x='{x0 + j * (CELL_W + GAP)}' y='{y}' width='{CELL_W}' height='{CELL_H}' rx='3' fill='{fill}'/>"
                         f"<text x='{cx}' y='{y + CELL_H / 2 + 4}' font-size='11.5' text-anchor='middle' fill='{ink}'>{label}</text></g>")
for i, theme in enumerate(THEMES):
    y = TOP + i * (CELL_H + GAP) + CELL_H / 2 + 4
    n = len(members[theme])
    style = "font-style='italic' fill='#6b6b6b'" if n < 10 else "fill='#1a1a1a'"
    parts.append(f"<text x='{theme_x + LABEL_W / 2}' y='{y}' font-size='13' text-anchor='middle' {style}>{theme} ({n})</text>")
foot = TOP + len(THEMES) * (CELL_H + GAP) + 24
parts.append(f"<text x='{LEFT}' y='{foot}' font-size='11' fill='#5c5c5c'>Numbers are percentages; colour runs from 0 to 75% or more. "
             "Themes in grey italics have fewer than 10 storylines: read their percentages as counts.</text>")
parts.append(f"<text x='{LEFT}' y='{foot + 16}' font-size='11' fill='#5c5c5c'>A storyline counts in every theme it has. Plain counts, "
             "both batches, before the revision of 2026-12-22. Received order = playing God, desecration, mixing kinds.</text>")
parts.append("</svg>")
(OUT / "fear_themes.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
