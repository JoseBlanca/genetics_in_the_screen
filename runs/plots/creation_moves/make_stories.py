"""Scratch: list the stories whose creation moves are read again, with their current marks and order."""

import csv
import json
from pathlib import Path

RUNS = Path("runs/plots")
MOVES = ("warning_ignored", "creation_loose", "creation_harms", "turns_on_maker", "creation_used",
         "creation_rejected", "maker_falls", "creation_dies", "creation_free")
EXTRA = {("tt0088083", "not_applicable"), }  # Sexmission
recheck = {(s["imdb_id"], s["story"]): s for s in json.loads((RUNS / "recheck/stories.json").read_text())}
keys = []
for layer in ("accidental", "inherited"):
    keys += [(s["imdb_id"], s["story"]) for s in json.loads((RUNS / layer / "marks.json").read_text())]
addams = [k for k, s in recheck.items() if s["title"] == "The Addams Family 2"]
keys += sorted(EXTRA) + addams
marks = {}
for row in csv.DictReader(open("results/plots/story_moves.csv")):
    marks.setdefault((row["imdb_id"], row["story"]), {})[row["move"]] = row["mark"]
orders = {}
for row in csv.DictReader(open("results/plots/story_order.csv")):
    orders.setdefault((row["imdb_id"], row["story"]), []).append((int(row["rank"]), row["move"]))
groups = ("h1", "h2", "h3")
out = []
for i, key in enumerate(keys):
    s = recheck[key]
    out.append({
        "group": groups[i % 3], "imdb_id": key[0], "title": s["title"], "story": key[1],
        "first_marks": s["earlier_marks"],
        "accidental_or_inherited_layer": next((f"runs/plots/{n}/marks.json" for n in ("accidental", "inherited")
            if key in {(x["imdb_id"], x["story"]) for x in json.loads((RUNS / n / "marks.json").read_text())}), "none"),
        "current_marks": {m: marks[key][m] for m in MOVES},
        "current_order": [m for _, m in sorted(orders[key])],
    })
Path(RUNS / "creation_moves/stories.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(len(out), len(set(keys)))
