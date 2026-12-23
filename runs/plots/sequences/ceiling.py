"""How well two independent event codings agree on the plots (pilot, 18 works read twice): the measure to set the script against.
Run: uv run runs/plots/sequences/ceiling.py"""
from align import A, B
from from_facts import fits
from profiles import fine
P = {i: fits(fine(A[i])) for i in B}; Q = {i: fits(fine(B[i])) for i in B}
a, b, both = sum(map(len, P.values())), sum(map(len, Q.values())), sum(len(P[i] & Q[i]) for i in B)
print(len(B), "works; first reading", a, "second", b, "both", both, "| same plots in", sum(P[i] == Q[i] for i in B), "| shared of all found", round(both / (a + b - both), 2))
