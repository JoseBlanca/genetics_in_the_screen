"""The settled answers and the counts of the pilot. Writes settled.csv, cross_random.csv. Run: uv run runs/activity_pilot/settle.py"""
import csv, json
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
KEYS = ("research", "application"); V = ("negative", "mixed", "neutral", "positive", "not_shown", "cannot_tell")
batch = {i: b for b, ids in json.loads((HERE/"batches.json").read_text()).items() for i in ids}
with (ROOT/"results/why_they_fear_us/v1/inputs/codings/works.csv").open(encoding="utf-8") as h:
    whole = {r["imdb_id"]: r["overall_portrayal"] for r in csv.DictReader(h)}
rows = []
with (HERE/"compare.csv").open(encoding="utf-8") as h:
    for r in csv.DictReader(h):
        i = r["imdb_id"]; same = r["same"] == "yes"
        x = json.loads((HERE/(f"coders/{batch[i]}-c1/{i}.json" if same else f"coders/adj/{i}.json")).read_text(encoding="utf-8"))
        old = tuple(x[k]["value"] for k in KEYS)
        if (HERE/f"coders/v2-c1/{i}.json").exists():  # coded again with sheet_v2.md
            again = [json.loads((HERE/f"coders/v2-c{c}/{i}.json").read_text(encoding="utf-8")) for c in "12"]
            assert all(again[0][k]["value"] == again[1][k]["value"] for k in KEYS), i
            x = again[0]
            print("again:", r["title"], old, "->", tuple(x[k]["value"] for k in KEYS))
        res, app = (x[k]["value"] for k in KEYS)
        if not same: assert {old[0]} <= {r["research_1"], r["research_2"]} and {old[1]} <= {r["application_1"], r["application_2"]}
        rows.append((i, r["title"], r["why"], res, app, whole[i], "again, sheet_v2" if (HERE/f"coders/v2-c1/{i}.json").exists() else "agreed" if same else "adjudicated", len(x["acts_in_both"]), len(x["research"]["acts"])))
with (HERE/"settled.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n")
    w.writerow(("imdb_id","title","why","research","application","genetics_as_a_whole","how","acts_in_both","research_acts")); w.writerows(rows)
rnd = [r for r in rows if r[2] == "random"]; cross = Counter((r[3], r[4]) for r in rnd)
with (HERE/"cross_random.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(("research","application","works")); w.writerows((*k, n) for k, n in sorted(cross.items()))
print("random:", len(rnd), dict(cross))
for n, k in enumerate(KEYS): print(k, {v: sum(r[3+n] == v for r in rnd) for v in V})
shown = [r for r in rnd if "not_shown" not in r[3:5]]
d = [r for r in shown if r[3] != r[4]]
print("both shown", len(shown), "differ", len(d)); rank = {"negative": 0, "mixed": 1, "neutral": 1, "positive": 2}
for r in rows: 
    if r in d or r[2] != "random": print(r)
print("research better", sum(rank[r[3]] > rank[r[4]] for r in d), "application better", sum(rank[r[3]] < rank[r[4]] for r in d))
print("research value rests only on acts in both:", [r[1] for r in rows if r[8] and r[7] == r[8]])
