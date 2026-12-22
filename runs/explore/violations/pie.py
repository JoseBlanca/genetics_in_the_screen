"""Exploration figure: the goods the stories show violated, as a pie.
Violations: conflicts MV-<good>, a good harmed by someone (an agent with a will), condemned by the work.
NV (harm by a force with no will) left out (the curator, 2026-12-22). Violators not human (aliens, creatures)
kept: keeping only those with a human among the violators moves the angles by under 1 point and the
legend's shares by up to 2.5 (welfare 86% to 84%; human_check.py). Unit: storyline-good pair: a storyline counts once under each good harmed in it, so the
slices are pairs and a good's storylines are its slice. All storylines, rated for portrayal or not (as the
tensions, the curator 2026-12-22); central and secondary entries alike. The four smallest goods are one
slice. Settled codings (v1 inputs). Plain counts.
Run: uv run runs/explore/violations/pie.py"""
import math
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
V1 = ROOT / "results/why_they_fear_us/v1"
OUT = Path(__file__).parent
FONT = "font-family='system-ui, -apple-system, Segoe UI, sans-serif'"
# slice: (codes, label, what it means, colour, ink of the number in it); categorical slots in order
SLICES = [
    (("MV-welfare",), "Welfare", "life, health, happiness", "#257de0", "#ffffff"),
    (("MV-dignity",), "Dignity", "a person used as a thing", "#f47230", "#0b0b0b"),
    (("MV-freedom",), "Freedom", "one's choices overridden", "#00b894", "#0b0b0b"),
    (("MV-knowledge",), "Knowledge", "the truth hidden or the search stopped", "#f2a600", "#0b0b0b"),
    (("MV-belonging",), "Belonging", "bonds of love, kin or group broken", "#ee7fac", "#0b0b0b"),
    (("MV-received_order",), "The order of things", "nature's or tradition's order broken", "#008a17", "#ffffff"),
    (("MV-esteem", "MV-possession", "MV-security", "MV-integrity"), "Other goods",
     "esteem, possession, security, integrity", "#c9c8c4", "#0b0b0b"),
]

conflicts = pd.read_csv(V1 / "inputs/codings/conflicts.csv", dtype=str, keep_default_na=False)
storylines = pd.read_csv(V1 / "portrayal/storylines.csv", dtype=str, keep_default_na=False)
violations = conflicts[conflicts.code.str.startswith("MV-")]
slice_of = {code: label for codes, label, *_ in SLICES for code in codes}
assert set(violations.code) <= set(slice_of), set(violations.code) - set(slice_of)
violations = violations.merge(storylines, on=["imdb_id", "unit"], how="left", validate="many_to_one", indicator=True)
assert (violations._merge == "both").all()
violations["slice"] = violations.code.map(slice_of)
pairs = violations[["imdb_id", "unit", "slice"]].drop_duplicates()
n_with = len(pairs[["imdb_id", "unit"]].drop_duplicates())
counts = pairs.groupby("slice").size()
n_pairs = int(counts.sum())
by_code = violations[["imdb_id", "unit", "code"]].drop_duplicates().groupby("code").size()
print(counts.reindex([s[1] for s in SLICES]).to_string())
print(f"{n_with} of {len(storylines)} storylines; {n_pairs} storyline-slice pairs; {len(violations)} entries")
print("other goods:", by_code.reindex(list(SLICES[6][0])).to_dict())
pd.DataFrame([(label, int(counts[label]), f"{counts[label] / n_with:.3f}") for _, label, *_ in SLICES],
             columns=["good", "n_storylines", "share_of_storylines_with_a_violation"]).to_csv(OUT / "violations.csv", index=False)

W, H, CX, CY, R = 940, 520, 250, 290, 190
p = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>",
     f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
     "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>The goods the stories show violated</text>",
     f"<text x='20' y='54' font-size='12' fill='#5c5c5c'>{n_with} of {len(storylines)} storylines show a good harmed by "
     "someone and condemn it.</text>",
     "<text x='20' y='70' font-size='12' fill='#5c5c5c'>A storyline counts under every good harmed in it, so the slices "
     f"add up to {n_pairs}: the number in a slice is its storylines.</text>"]
angle = -math.pi / 2
for codes, label, meaning, colour, ink in SLICES:
    k = int(counts[label])
    sweep = k / n_pairs * 2 * math.pi
    a0, a1 = angle, angle + sweep
    x0, y0 = CX + R * math.cos(a0), CY + R * math.sin(a0)
    x1, y1 = CX + R * math.cos(a1), CY + R * math.sin(a1)
    large = 1 if sweep > math.pi else 0
    p.append(f"<g><title>{label} ({meaning}): {k} storylines, {k / n_with:.0%} of those with a violation</title>"
             f"<path d='M{CX},{CY} L{x0:.1f},{y0:.1f} A{R},{R} 0 {large} 1 {x1:.1f},{y1:.1f} Z' fill='{colour}' "
             "stroke='#ffffff' stroke-width='2'/></g>")
    mid = (a0 + a1) / 2
    p.append(f"<text x='{CX + 0.68 * R * math.cos(mid):.1f}' y='{CY + 0.68 * R * math.sin(mid) + 5:.1f}' font-size='13' "
             f"font-weight='600' text-anchor='middle' fill='{ink}'>{k}</text>")
    angle = a1
lx, ly = 500, 130
p.append(f"<text x='{lx + 300}' y='{ly - 22}' font-size='11' text-anchor='end' fill='#6b6b6b'>storylines</text>"
         f"<text x='{lx + 400}' y='{ly - 22}' font-size='11' text-anchor='end' fill='#6b6b6b'>% of {n_with}</text>")
for codes, label, meaning, colour, _ in SLICES:
    k = int(counts[label])
    p.append(f"<rect x='{lx}' y='{ly - 12}' width='14' height='14' rx='2' fill='{colour}'/>"
             f"<text x='{lx + 22}' y='{ly}' font-size='13' font-weight='600' fill='#1a1a1a'>{label}</text>"
             f"<text x='{lx + 22}' y='{ly + 16}' font-size='11' fill='#5c5c5c'>{meaning}</text>"
             f"<text x='{lx + 300}' y='{ly}' font-size='13' text-anchor='end' fill='#1a1a1a'>{k}</text>"
             f"<text x='{lx + 400}' y='{ly}' font-size='13' text-anchor='end' fill='#5c5c5c'>{k / n_with:.0%}</text>")
    ly += 42
p.append(f"<text x='20' y='{H - 14}' font-size='11' fill='#5c5c5c'>Storylines rated for portrayal or not; central and "
         "secondary violations. Plain counts. Codings settled 2026-12-22.</text>")
(OUT / "violations_pie.svg").write_text("\n".join([*p, "</svg>"]) + "\n", encoding="utf-8")
