"""Exploration: the fears as nested rectangles. Left column: the general fears (groups of warnings agreed
with the curator, 2026-12-22); right column: the specific warnings inside each, with an example.

Height: storyline-warning pairs (a rated storyline counts once under each warning it carries), so a
fear's rectangle is the sum of its warnings'. Labels give the fear's real number of storylines.
Example of a warning: among works whose genetics is the plot's theme (draw `prominence` plot_theme)
with a central, endorsed entry of it, the most IMDb votes (source_data/success/imdb_ratings.tsv);
each work used once, warnings with fewest candidates first. Before the revision of 2026-12-22.
Run: uv run runs/explore/warnings/fear_rectangles.py"""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
V1 = ROOT / "results/why_they_fear_us/v1"
OUT = Path(__file__).parent

THEMES = {  # name: (codes, classic story given by the curator)
    "Science gone wrong": (["A6", "A2", "B5", "B6", "B4", "A10"], "The Island of Dr. Moreau"),
    "A society ranked by genes": (["B1", "B2", "B9", "C3", "B10", "C1", "B7", "D1", "D2", "A8"], "Brave New World"),
    "Biological weapons": (["A3", "A4", "B3"], ""),
    "Altered human nature": (["A5", "C2", "C4"], ""),
    "The creation turns against us": (["A1", "A7", "A9"], "Frankenstein"),
    "Defying death": (["C5"], ""),
    "Fear turned on science": (["D3"], ""),
    "Other warnings": (["other"], ""),
}
SHORT = {
    "A1": "Created creatures escape and kill", "A2": "Made germs escape and spread",
    "A3": "Germs made into weapons", "A4": "Weapons that pick victims by their genes",
    "A5": "People turned into monsters", "A6": "Made beings are flawed, sicken or die young",
    "A7": "Creations turn on their makers", "A8": "A superior kind rules or replaces us",
    "A9": "Powers too dangerous for others", "A10": "Altered food with hidden harm",
    "B1": "People bred to serve the powerful", "B2": "Some decide who is fit to be born or live",
    "B3": "People made into weapons and soldiers", "B4": "People made as property or spare parts",
    "B5": "Experiments without consent", "B6": "Genes and bodies taken and used",
    "B7": "Genetic data used to sort and track", "B8": "Hiding what genetics did",
    "B9": "Women made to bear children for a plan", "B10": "Made 'normal' by removing who they are",
    "C1": "Labelled born bad", "C2": "Copies with no self of their own",
    "C3": "Children made into products", "C4": "Family ties confused or broken",
    "C5": "Death abolished, the dead brought back", "D1": "Hating the made or different",
    "D2": "Families reject a member", "D3": "People turn on science", "other": "Warnings outside the list",
}
COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#8a8984"]  # dataviz slots 1-7, gray

s = pd.read_csv(V1 / "portrayal/storylines.csv", dtype=str, keep_default_na=False)
s = s[s.portrayal != "not_rated"]
w = pd.read_csv(V1 / "inputs/codings/warnings.csv", dtype=str, keep_default_na=False)
w = w.merge(s, on=["imdb_id", "unit"], how="inner", validate="many_to_one")
works = pd.read_csv(V1 / "inputs/codings/works.csv", dtype=str, keep_default_na=False).set_index("imdb_id")
votes = pd.read_csv(ROOT / "source_data/success/imdb_ratings.tsv", sep="\t", dtype=str, keep_default_na=False)
votes = pd.to_numeric(votes.set_index("imdb_id").num_votes, errors="coerce").fillna(0)
theme_draw = {}
for name in ("trial", "batch2"):
    for d in json.loads((V1 / f"inputs/draws/{name}.json").read_text())["works"]:
        theme_draw[d["imdb_id"]] = d["prominence"]

COVER_UP = "B8"  # hiding what genetics did: left out, it hides the problems shown (curator, 2026-12-22)
hidden_keys = set(zip(w[w.warning == COVER_UP].imdb_id, w[w.warning == COVER_UP].unit, strict=True))
n_cover = len(hidden_keys)
w = w[w.warning != COVER_UP]
alone = hidden_keys - set(zip(w.imdb_id, w.unit, strict=True))
pairs = w.drop_duplicates(["imdb_id", "unit", "warning"])
n_pairs = pairs.groupby("warning").size()
strong = w[(w.weight == "central") & (w.stance == "endorsed") & (w.imdb_id.map(theme_draw) == "plot_theme")]
candidates = {c: sorted(set(g.imdb_id), key=lambda i: (-votes.get(i, 0), i)) for c, g in strong.groupby("warning")}
example, used = {}, set()
for code in sorted((c for c in candidates if c != "other"), key=lambda c: (len(candidates[c]), c)):
    free = [i for i in candidates[code] if i not in used]
    if free:
        example[code] = free[0]
        used.add(free[0])


def _title(i: str) -> str:
    return f"{works.title[i]} ({works.year[i]})".replace("&", "&amp;")


# ---- layout ----
PX = 2.0  # pixels per storyline-warning pair
TOP, GAP_THEME, GAP_CODE = 110, 12, 1.5
X_FEAR, W_FEAR, X_CODE, W_CODE = 300, 46, 350, 26
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
blocks, y = [], TOP
for k, (theme, (codes, classic)) in enumerate(THEMES.items()):
    codes = sorted(codes, key=lambda c: (-n_pairs.get(c, 0), c))
    y0, rows = y, []
    for c in codes:
        h = n_pairs.get(c, 0) * PX
        rows.append((c, y, h))
        y += h + GAP_CODE
    y -= GAP_CODE
    n_story = w[w.warning.isin(codes)][["imdb_id", "unit"]].drop_duplicates().shape[0]
    blocks.append((theme, classic, COLOURS[k], y0, y, rows, n_story))
    y += GAP_THEME
bottom = y


def _spread(items: list[tuple[float, float]], lo: float, hi: float) -> list[float]:
    """Tops for labels of (wanted centre, height), in order, no overlap, within [lo, hi]."""
    tops, prev = [], lo
    for centre, h in items:
        top = max(centre - h / 2, prev)
        tops.append(top)
        prev = top + h
    over = prev - hi
    for i in range(len(tops) - 1, -1, -1):
        if over <= 0:
            break
        room = tops[i] - (tops[i - 1] + items[i - 1][1] if i else lo)
        shift = min(over, max(room, 0)) if i else over
        for j in range(i, len(tops)):
            tops[j] -= shift
        over -= shift
    return tops


def _mix(a: str, t: float) -> str:
    """Towards white for t > 0, towards black for t < 0."""
    c = [int(a[i : i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (255 - x) * t if t > 0 else x * (1 + t)):02x}" for x in c)


parts = []
# fears, left labels
fear_items = [((b[3] + b[4]) / 2, 50 if b[1] else 36) for b in blocks]
fear_tops = _spread(fear_items, TOP - 10, bottom + 10)
for (theme, classic, col, y0, y1, rows, n_story), top, (_, h) in zip(blocks, fear_tops, fear_items, strict=True):
    parts.append(f"<rect x='{X_FEAR}' y='{y0:.1f}' width='{W_FEAR}' height='{max(y1 - y0, 1):.1f}' rx='3' fill='{col}'/>")
    ly = top + 15
    parts.append(f"<path d='M {X_FEAR - 6} {(y0 + y1) / 2:.1f} L {X_FEAR - 14} {(y0 + y1) / 2:.1f} L {X_FEAR - 22} {ly - 4:.1f}' "
                 f"fill='none' stroke='#9a9a9a' stroke-width='1'/>")
    parts.append(f"<text x='{X_FEAR - 26}' y='{ly:.1f}' text-anchor='end' font-size='14' font-weight='600' fill='#1a1a1a'>{theme}</text>")
    parts.append(f"<text x='{X_FEAR - 26}' y='{ly + 16:.1f}' text-anchor='end' font-size='12' fill='#4a4a4a'>"
                 f"{n_story} storylines ({n_story / len(s):.0%})</text>")
    if classic:
        parts.append(f"<text x='{X_FEAR - 26}' y='{ly + 31:.1f}' text-anchor='end' font-size='12' font-style='italic' fill='#4a4a4a'>"
                     f"as in {classic}</text>")
# warnings, right labels
code_items, code_meta = [], []
for theme, classic, col, y0, y1, rows, n_story in blocks:
    for c, yc, h in rows:
        code_items.append((yc + h / 2, 30 if c in example else 17))
        code_meta.append((c, yc, h, col))
code_tops = _spread(code_items, TOP - 10, bottom + 30)
for (c, yc, h, col), top, (_, lh) in zip(code_meta, code_tops, code_items, strict=True):
    parts.append(f"<rect x='{X_CODE}' y='{yc:.1f}' width='{W_CODE}' height='{max(h, 1):.1f}' rx='2' fill='{_mix(col, 0.45)}'/>")
    lx, ly = X_CODE + W_CODE + 30, top + 12
    parts.append(f"<path d='M {X_CODE + W_CODE + 3} {yc + h / 2:.1f} L {X_CODE + W_CODE + 14} {yc + h / 2:.1f} L {lx - 4} {ly - 4:.1f}' "
                 f"fill='none' stroke='#9a9a9a' stroke-width='1'/>")
    parts.append(f"<text x='{lx}' y='{ly:.1f}' font-size='12.5' fill='#1a1a1a'>{SHORT[c]} "
                 f"<tspan fill='#6b6b6b'>{n_pairs.get(c, 0)}</tspan></text>")
    if c in example:
        parts.append(f"<text x='{lx}' y='{ly + 14:.1f}' font-size='11.5' font-style='italic' fill='#5c5c5c'>e.g. {_title(example[c])}</text>")
height = max(bottom, code_tops[-1] + code_items[-1][1], fear_tops[-1] + fear_items[-1][1]) + 50
width = 820
head = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height:.0f}' viewBox='0 0 {width} {height:.0f}' {FONT}>",
        f"<rect width='{width}' height='{height:.0f}' fill='#ffffff'/>",
        "<text x='20' y='30' font-size='18' font-weight='600' fill='#1a1a1a'>What the storylines fear</text>",
        f"<text x='20' y='50' font-size='12' fill='#5c5c5c'>{len(s)} rated storylines. Height: storylines carrying each warning "
        f"({len(pairs)} storyline-warning pairs); a storyline</text>",
        "<text x='20' y='66' font-size='12' fill='#5c5c5c'>counts under every warning it has. Examples: the best-known work "
        "(IMDb votes) with the warning central.</text>",
        f"<text x='{X_FEAR + W_FEAR / 2}' y='{TOP - 14}' text-anchor='middle' font-size='12' font-weight='600' fill='#3d3d3d'>Fear</text>",
        f"<text x='{X_CODE + W_CODE + 30}' y='{TOP - 14}' font-size='12' font-weight='600' fill='#3d3d3d'>Warning, storylines, example</text>"]
height += 30
foot = [f"<text x='20' y='{height - 48:.0f}' font-size='11' fill='#5c5c5c'>Not shown: hiding what genetics did ({n_cover} storylines), "
        f"a cover-up of problems shown here; in {len(alone)} of them the hidden problem is not itself a warning.</text>",
        f"<text x='20' y='{height - 32:.0f}' font-size='11' fill='#5c5c5c'>Plain counts, both batches, before the revision of 2026-12-22.</text>",
        "</svg>"]
(OUT / "fear_rectangles.svg").write_text("\n".join(head + parts + foot) + "\n", encoding="utf-8")
pd.DataFrame([{"warning": c, "short": SHORT[c], "n_storylines": int(n_pairs.get(c, 0)),
               "example": example.get(c, ""), "example_title": works.title.get(example.get(c, ""), "")} for c in SHORT]
             ).to_csv(OUT / "fear_rectangles.csv", index=False)
print({c: works.title[i] for c, i in sorted(example.items())})
print("no example:", sorted(set(SHORT) - set(example)))
