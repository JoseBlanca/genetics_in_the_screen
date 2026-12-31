"""The two coders side by side. Writes compare.csv. Run: uv run runs/activity_pilot/compare.py"""
import csv, json
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
KEYS = ("research", "application")
info = {r["imdb_id"]: r for r in csv.DictReader((ROOT/"runs/explore/research_vs_application/pilot_works.csv").open(encoding="utf-8"))}
def kappa(p):
    n = len(p); o = sum(a == b for a, b in p)/n; A = Counter(a for a, _ in p); B = Counter(b for _, b in p)
    e = sum(A[k]*B[k] for k in A)/n**2; return f"{sum(a==b for a,b in p)} of {n}, kappa {(o-e)/(1-e):.2f}"
got = {}
for b, ids in json.loads((HERE/"batches.json").read_text()).items():
    for i in ids: got[i] = [json.loads((HERE/f"coders/{b}-{c}/{i}.json").read_text(encoding="utf-8")) for c in ("c1", "c2")]
rows = []
for i, r in info.items():
    v = [x[k]["value"] for x in got[i] for k in KEYS]
    rows.append((i, r["title"], r["why"], *v, "yes" if v[:2] == v[2:] else "no"))
with (HERE/"compare.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(("imdb_id","title","why","research_1","application_1","research_2","application_2","same")); w.writerows(rows)
for name, some in (("all", rows), ("random", [r for r in rows if r[2] == "random"]), ("chosen", [r for r in rows if r[2] != "random"])):
    print(name, "| pair", kappa([(r[3:5], r[5:7]) for r in some]), "| research", kappa([(r[3], r[5]) for r in some]), "| application", kappa([(r[4], r[6]) for r in some]))
if __name__ == "__main__":
    for r in rows: print(*r, sep=" | ")
