"""How far the two coders agree so far; exits with 1 below the bar. Writes main/compare.csv. Run: uv run runs/activity/agree.py"""
import csv, json, sys
from collections import Counter
from pathlib import Path
RUN = Path(__file__).resolve().parent/"main"; KEYS = ("research", "application")
BAR = 0.75  # of the works, the same pair of values (accepted with the pilot plan, 2026-12-28)
def kappa(p):
    n = len(p); o = sum(a == b for a, b in p)/n; A = Counter(a for a, _ in p); B = Counter(b for _, b in p)
    e = sum(A[k]*B[k] for k in A)/n**2; return o, (o-e)/(1-e) if e < 1 else 1.0
rows = []
for b, ids in json.loads((RUN/"batches.json").read_text()).items():
    for i in ids:
        f = [RUN/f"coders/activity-{b}-c{c}/{i}.json" for c in "12"]
        if all(p.exists() for p in f):
            v = [json.loads(p.read_text(encoding="utf-8"))[k]["value"] for p in f for k in KEYS]
            rows.append((i, b, *v, "yes" if v[:2] == v[2:] else "no"))
with (RUN/"compare.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(("imdb_id","batch","research_1","application_1","research_2","application_2","same")); w.writerows(rows)
if not rows: sys.exit("no work has both coders")
o, k = kappa([(r[2:4], r[4:6]) for r in rows])
print(f"{len(rows)} works, same pair {o:.3f} (kappa {k:.2f}); research {kappa([(r[2], r[4]) for r in rows])[0]:.3f}, application {kappa([(r[3], r[5]) for r in rows])[0]:.3f}")
sys.exit(o < BAR)
