"""Chance check, aligned stretches and groups. Run: uv run runs/plots/sequences/groups.py"""
import itertools, statistics as st
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial.distance import squareform
import align
from align import A, B, T, rng, seqs, sw, z

pairs = list(itertools.combinations(A, 2)); Z = {}
for mode in ("fine", "medium", "coarse", "mixed"):
    s = seqs(A, mode); pool = [e for x in s.values() for e in x]
    Z[mode] = {p: z(s[p[0]], s[p[1]], mode, pool) for p in pairs}
    sims = []
    for _ in range(40):
        r = {i: [rng.choice(pool) for _ in x] for i, x in s.items()}
        v = [z(r[a], r[b], mode, pool) for a, b in pairs]; sims.append([sum(x > c for x in v) for c in (2, 3, 4)])
    print(mode, "pairs above 2, 3, 4 sd:", [sum(x > c for x in Z[mode].values()) for c in (2, 3, 4)], "| random sets, mean and highest:", [(round(st.mean(c), 1), max(c)) for c in zip(*sims)])
s = seqs(A, "mixed")
print("\nBest pairs, mixed")
for p, v in sorted(Z["mixed"].items(), key=lambda t: -t[1])[:26]:
    x, y = s[p[0]], s[p[1]]; _, path = sw(x, y, "mixed", path=True)
    print(f"{v:.1f} {T[p[0]]} ~ {T[p[1]]} ({len(path)} events)"); [print("      ", " ".join(x[i]), " = " if x[i] == y[j] else " ~ ", " ".join(y[j])) for i, j in path]
ids = list(A)
def tree(mode, n):
    m = np.zeros((40, 40))
    for (a, b), v in Z[mode].items(): m[ids.index(a), ids.index(b)] = m[ids.index(b), ids.index(a)] = 1 / (1 + np.exp(v - 1.5))
    return fcluster(linkage(squareform(m), "average"), n, "maxclust")
for mode in ("medium", "mixed", "coarse"):
    for n in (16,):
        lab = tree(mode, n); print(f"\nGroups, {mode}, {n}")
        for k in sorted(set(lab), key=lambda k: -sum(lab == k)): print("  ", sum(lab == k), "; ".join(T[ids[i]] for i in range(40) if lab[i] == k))
