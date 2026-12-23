"""The works still without an event coding, in batches of 8 (remaining_works.csv). Works in units wait for a rule.
Run: uv run runs/plots/sequences/make_batches.py"""
import csv, json, random, re
from common import HERE
ROOT = HERE.parents[2]; done = {f.stem for d in HERE.glob("[ctu][0-9]") for f in d.glob("tt*.json")} | set(re.findall(r"tt\d{7,}", (HERE / "examples.md").read_text(encoding="utf-8")))
single, units = [], []
for f in sorted((ROOT / "works" / "codings").glob("*/facts.json")):
    if f.parent.name not in done: (units if json.loads(f.read_text(encoding="utf-8"))["units"] else single).append(f.parent.name)
missing = [i for i in single + units if not (ROOT / "works" / "dossiers" / f"{i}.md").exists()]
random.Random(20261225).shuffle(single)
with (HERE / "remaining_works.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(["imdb_id", "folder"])
    w.writerows([i, f"r{k // 8 + 1:02}"] for k, i in enumerate(single)); w.writerows([i, "waiting_units"] for i in units)
print(len(single), "single,", len(units), "in units, without dossier:", missing)
