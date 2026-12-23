"""Draws the 24 works of the second test: 16 that the first translation gives a plot, 8 that it gives none, none used before.
Run once: uv run runs/plots/sequences/pick_test2.py works/codings"""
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
done = {r["imdb_id"] for r in csv.DictReader((HERE / "test_works.csv").open(encoding="utf-8"))}; one = [i for i in one if i not in done]; none = [i for i in none if i not in done]
rng = random.Random(20261224); chosen = rng.sample(one, 16) + rng.sample(none, 8); rng.shuffle(chosen)
with (HERE / "test_works2.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(["imdb_id", "folder"]); w.writerows([i, f"u{k // 8 + 1}"] for k, i in enumerate(chosen))
print(len(one), len(none))
