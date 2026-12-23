"""Draws the 16 test works for from_facts.py: 8 that the first translation gives a plot, 8 that it gives none.
Run once, before the translation was improved: uv run runs/plots/sequences/pick_test.py works/codings"""
import csv, json, random, re
from from_facts_v1 import ROOT, events, HERE
from profiles import PROFILES, judge
from align import A
nine = set(re.findall(r"tt\d{7,}", (HERE / "examples.md").read_text(encoding="utf-8")))
one, none = [], []
for f in sorted(ROOT.glob("*/facts.json")):
    F = json.loads(f.read_text(encoding="utf-8")); i = f.parent.name
    if F["units"] or i in A or i in nine: continue
    if F["coding_basis"] != "complete": continue
    (one if any(judge(events(F), p)[0] == "fits" for p in PROFILES.values()) else none).append(i)
rng = random.Random(20261223); chosen = rng.sample(one, 8) + rng.sample(none, 8); rng.shuffle(chosen)
with (HERE / "test_works.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(["imdb_id", "folder"]); w.writerows([i, "t1" if k < 8 else "t2"] for k, i in enumerate(chosen))
print(len(one), len(none))
