"""Audit of the works judged for both clinical medicine and genetics, existing data only. Writes results/audit63.csv and prints the tables.
Run: uv run runs/portrayals/private/audit63.py"""
import csv, json
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; RANK = {"negative": 0, "neutral": 1, "mixed": 1, "positive": 2}
V = ("negative","mixed","neutral","positive")
def table(p):
    with (ROOT/p).open(encoding="utf-8") as h: return list(csv.DictReader(h))
trial = {w["imdb_id"] for r in "abgjo" for w in json.loads((ROOT/f"runs/shared/run_{r}/works.json").read_text(encoding="utf-8"))["works"]}
trial |= {r["imdb_id"] for r in table("results/why_they_fear_us/v1/inputs/codings/works.csv") if "trial" in r["run"]}
lists = json.loads((ROOT/"runs/medical/research/lists.json").read_text(encoding="utf-8")); on = {k: {w["imdb_id"] for w in lists[k]} for k in ("practitioners","scientists")}
W = []
for r in table("runs/portrayals/private/baseline/within_pairs.csv"):
    if r["pair"] != "medical / genetic": continue
    i = r["imdb_id"]; f = json.loads((ROOT/f"runs/shared/codings/{i}/facts.json").read_text(encoding="utf-8")); rel = {}
    for x in sorted(f["fields"], key=lambda x: ("mention","relevant","central").index(x["relevance"])): rel[x["field"]] = x["relevance"]
    source = "genetics batch 7" if r["run"].endswith("run_l") else "practitioners' list" if i in on["practitioners"] else "scientists' list" if i in on["scientists"] else r["drawn_for"]
    W.append({"imdb_id": i, "title": r["title"], "source": source, "label_in_table": r["drawn_for"], "in_a_trial": "yes" if i in trial else "no", "medicine": r["first"], "genetics": r["second"], "prominence_medicine": rel["medical"],
        "prominence_genetics": rel["genetic"], "acts_medicine": r["acts_first"], "acts_genetics": r["acts_second"], "acts_shared": r["acts_shared"]})
with (HERE/"results/audit63.csv").open("w", encoding="utf-8", newline="") as h: w = csv.DictWriter(h, list(W[0]), lineterminator="\n"); w.writeheader(); w.writerows(W)
def show(name, X):
    up = sum(RANK[x["medicine"]] > RANK[x["genetics"]] for x in X); down = sum(RANK[x["medicine"]] < RANK[x["genetics"]] for x in X); c = Counter((x["medicine"], x["genetics"]) for x in X)
    print(f"{name}: {len(X)} works; medicine better {up}, same level {len(X)-up-down}, genetics better {down}; positive/negative {c['positive','negative']}, negative/positive {c['negative','positive']}")
show("all", W); show("not in any trial", [x for x in W if x["in_a_trial"] == "no"])
for k in ("source","in_a_trial"):
    for v in sorted({x[k] for x in W}): show(f"{k} = {v}", [x for x in W if x[k] == v])
show("no shared acts", [x for x in W if x["acts_shared"] == "0"]); show("shared acts", [x for x in W if x["acts_shared"] != "0"])
for a in ("central","relevant"):
    for b in ("central","relevant"): show(f"medicine {a}, genetics {b}", [x for x in W if (x["prominence_medicine"], x["prominence_genetics"]) == (a, b)])
c = Counter((x["medicine"], x["genetics"]) for x in W); print("medicine (row) by genetics", V); [print(f"{a:9}", [c[a, b] for b in V]) for a in V]
