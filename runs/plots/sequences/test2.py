"""The second test, on 24 unseen works. Run: uv run runs/plots/sequences/test2.py"""
import csv, random, statistics as st, json
from common import HERE, read
from from_facts import ROOT, compare, fits, translate
from profiles import fine
import from_facts_v1_run as v1
ref = read("u1", "u2", "u3"); ids = list(ref); compare(ref)
F = {i: json.loads((ROOT / i / "facts.json").read_text(encoding="utf-8")) for i in ids}
P = {i: fits(fine(ref[i])) for i in ids}; Q = {i: fits(translate(F[i])[0]) for i in ids}; rng = random.Random(1); r = []
for _ in range(2000):
    o = rng.sample(ids, len(ids)); r.append(sum(len(P[a] & Q[b]) for a, b in zip(ids, o)))
print("both", sum(len(P[i] & Q[i]) for i in ids), "by chance", round(st.mean(r), 1), "max of 2000", max(r))
V = {i: fits(v1.events(F[i])) for i in ids}; print("first version: script", sum(map(len, V.values())), "both", sum(len(P[i] & V[i]) for i in ids))
print("works where neither finds a plot", sum(not P[i] and not Q[i] for i in ids), "| exactly the same with a plot", sum(bool(P[i]) and P[i] == Q[i] for i in ids), "| works with a reference plot", sum(map(bool, P.values())), "| of them sharing at least one", sum(bool(P[i] & Q[i]) for i in ids))
