"""Scratch: sample the readers' "yes" marks that the rule script misses, for the check of the coding."""

import csv
import json
import random
from collections import defaultdict
from pathlib import Path

PER_MOVE = 4
SEED = 20261220
SKIP = {"persecuted_for_genes"}  # added after the rule script; the script never looks for it
rules = {(r["imdb_id"], r["unit"], r["move"]) for r in csv.DictReader(open("results/plots/moves.csv"))}
missed = defaultdict(list)
for r in csv.DictReader(open("results/plots/story_moves.csv")):
    if r["mark"] == "yes" and r["move"] not in SKIP and (r["imdb_id"], r["story"], r["move"]) not in rules:
        missed[r["move"]].append(r)
rng = random.Random(SEED)
cases = []
for move in sorted(missed):
    for r in rng.sample(missed[move], min(PER_MOVE, len(missed[move]))):
        cases.append({"move": move, "imdb_id": r["imdb_id"], "title": r["title"], "story": r["story"],
                      "reader_file": r["source"]})
for i, case in enumerate(cases):
    case["group"] = f"c{i % 2 + 1}"
Path("runs/plots/coding_gaps/cases.json").write_text(json.dumps(cases, indent=1, ensure_ascii=False) + "\n")
print(len(cases), {m: len(v) for m, v in missed.items()})
