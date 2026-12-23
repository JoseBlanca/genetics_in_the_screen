"""Baselines for the test: how many plots would match if each story's facts were paired with another story's coding,
and what the first version of the translation gave. Run: uv run runs/plots/sequences/test_chance.py"""
import json, random, statistics as st
from common import HERE, read
from from_facts import ROOT, fits, translate
from profiles import fine
ref = read("t1", "t2"); ids = list(ref); F = {i: json.loads((ROOT / i / "facts.json").read_text(encoding="utf-8")) for i in ids}
P = {i: fits(fine(ref[i])) for i in ids}; Q = {i: fits(translate(F[i])[0]) for i in ids}
rng = random.Random(1); r = []
for _ in range(2000):
    o = rng.sample(ids, len(ids)); r.append(sum(len(P[a] & Q[b]) for a, b in zip(ids, o)))
print("both", sum(len(P[i] & Q[i]) for i in ids), "by chance", st.mean(r), "max", max(r)); print({ref[i]["title"]: (sorted(P[i]), sorted(Q[i])) for i in ids})
