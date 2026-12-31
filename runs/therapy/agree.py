"""How far the two coders agree. Writes pilot/compare.csv; a work goes to a third reader when any answer or the sorting of an act differs.
Run: uv run runs/therapy/agree.py"""
import csv, json, os, sys
from collections import Counter
from pathlib import Path
BAR = 0.75  # of the works, the same value for the therapy (the pilot: 10 of 13); below it the run stops
RUN = Path(__file__).resolve().parent/os.environ.get("THERAPY_RUN", "pilot"); KEYS = ("therapy", "without_unblamed_harm", "result", "other")
def answers(x): return x["therapy"]["value"], x["therapy"]["without_unblamed_harm"], x["therapy"]["result"], x["other"]["value"]
def kinds(x): return {n: k for k, v in x["health_acts"].items() for n in v}
def kappa(p):
    n = len(p); o = sum(a == b for a, b in p)/n; A = Counter(a for a, _ in p); B = Counter(b for _, b in p); e = sum(A[k]*B[k] for k in A)/n**2
    return (o-e)/(1-e) if e < 1 else 1.0
rows, pairs, acts = [], [], []
for b, ids in json.loads((RUN/"batches.json").read_text(encoding="utf-8")).items():
    for i in ids:
        f = [RUN/f"coders/therapy-{b}-c{c}/{i}.json" for c in "12"]
        if not all(p.exists() for p in f): continue
        x = [json.loads(p.read_text(encoding="utf-8")) for p in f]; v = [answers(y) for y in x]; k = [kinds(y) for y in x]
        both = [(k[0].get(n, "none"), k[1].get(n, "none")) for n in sorted(set(k[0]) | set(k[1]))]; differ = [q for q, c, d in zip(KEYS, *v) if c != d] + (["kinds"] if any(c != d for c, d in both) else [])
        pairs.append(v); acts += both; rows.append((i, b, *v[0], *v[1], "|".join(differ) or "none"))
with (RUN/"compare.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(("imdb_id","batch",*(f"{q}_{c}" for c in "12" for q in KEYS),"differ")); w.writerows(rows)
if not rows: sys.exit("no work has both coders")
print(len(rows), "works with both coders")
for n, q in enumerate(KEYS): p = [(a[n], b[n]) for a, b in pairs]; print(f"  {q}: same in {sum(a == b for a, b in p)} (kappa {kappa(p):.2f})")
p = [tuple(a[0] != "not_shown" for a in v) for v in pairs]; print(f"  is there a therapy: same in {sum(a == b for a, b in p)}")
print(f"  kind of act: same in {sum(a == b for a, b in acts)} of {len(acts)} acts that either coder sorted")
if len(pairs) >= 10 and sum(a[0] == b[0] for a, b in pairs)/len(pairs) < BAR: sys.exit("below the bar")
