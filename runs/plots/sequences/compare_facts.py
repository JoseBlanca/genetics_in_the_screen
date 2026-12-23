"""Pilot events beside the events derived from the facts, for the works where the plots found differ.
Run: uv run runs/plots/sequences/compare_facts.py works/codings"""
from from_facts import E, S
from align import A
from profiles import PROFILES, fine, judge
show = lambda x: " | ".join(" ".join(e) for e in x)
for i in A:
    p = {n for n, q in PROFILES.items() if judge(fine(A[i]), q)[0] == "fits"}; f = {n for n, q in PROFILES.items() if judge(E[i], q)[0] == "fits"}
    if p != f: print(f"\n## {A[i]['title']} | lost {sorted(p-f)} | new {sorted(f-p)}\n PILOT {show(fine(A[i]))}\n FACTS {show(E[i])}")
