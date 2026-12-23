"""Longest shared outline: events matched in order, cheap gaps, no rarity weights, variants allowed.
Run: uv run runs/plots/sequences/outline.py"""
import itertools, json, statistics as st
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial.distance import squareform
from align import A, B, T, near, rng, seqs
from common import HERE, TERMS

GAP = 0.05  # guessed, for each event skipped between two matched ones
# Outcomes and treatments taken as variants of one another (guessed; the curator asked for accepted ~ rejected)
VARIANTS = [{"accepts", "rejects"}, {"confines", "hunts", "uses"}, {"kills", "harms", "defeats"}, {"makes", "copies", "alters", "breeds"},
            {"learns_origin", "learns_secret", "reveals"}, {"saves", "frees", "helps"}, {"dies", "transforms", "kills"}]
def role(x, y):
    if x == y: return 1.0
    if "-" in (x, y): return 0.0
    a, b = TERMS[x], TERMS[y]
    return 0.9 if a["medium"] == b["medium"] else 0.4 if a["coarse"] == b["coarse"] else 0.0
def verb(x, y):
    a, b = TERMS[x]["medium"], TERMS[y]["medium"]
    return 1.0 if a == b else 0.6 if any(a in v and b in v for v in VARIANTS) else 0.0
memo = {}
def match(e, f):
    if (e, f) not in memo:
        v = verb(e[1], f[1]); r = (role(e[0], f[0]) + role(e[2], f[2])) / 2
        memo[e, f] = v * r if v and r >= 0.65 else 0.0  # the act and most of both roles must agree
    return memo[e, f]
def outline(x, y):
    best = {}; top = (0.0, None)
    for i, e in enumerate(x):
        for j, f in enumerate(y):
            m = match(e, f)
            if not m: continue
            prev = max(((s - GAP * (i - a - 1 + j - b - 1), (a, b)) for (a, b), (s, _) in best.items() if a < i and b < j), default=(0, None))
            best[i, j] = (m + prev[0], prev[1]) if prev[0] > 0 else (m, None)
            top = max(top, (best[i, j][0], (i, j)), key=lambda t: t[0])
    path, k = [], top[1]
    while k: path.append(k); k = best[k][1]
    return top[0], path[::-1]
s, d = seqs(A, "fine"), seqs(B, "fine"); pool = [e for x in s.values() for e in x]; null = {}
def z(x, y):
    k = tuple(sorted((len(x), len(y))))
    if k not in null:
        v = [outline([rng.choice(pool) for _ in range(k[0])], [rng.choice(pool) for _ in range(k[1])])[0] for _ in range(300)]; null[k] = (st.mean(v), st.stdev(v))
    return (outline(x, y)[0] - null[k][0]) / null[k][1]
pairs = list(itertools.combinations(A, 2)); Z = {p: z(s[p[0]], s[p[1]]) for p in pairs}; n = {p: len(outline(s[p[0]], s[p[1]])[1]) for p in pairs}
def sim(shuffle):
    out = []
    for _ in range(30):
        if shuffle == "events": r = {i: [rng.choice(pool) for _ in x] for i, x in s.items()}
        else: r = {i: rng.sample(x, len(x)) for i, x in s.items()}
        v = [z(r[a], r[b]) for a, b in pairs]; m = [len(outline(r[a], r[b])[1]) for a, b in pairs]
        out.append([sum(x > c for x in v) for c in (2, 3, 4)] + [sum(x >= c for x in m) for c in (4, 5)])
    return [(round(st.mean(c), 1), max(c)) for c in zip(*out)]
print("pairs above 2, 3, 4 sd; sharing 4, 5 or more events:", [sum(x > c for x in Z.values()) for c in (2, 3, 4)], [sum(x >= c for x in n.values()) for c in (4, 5)])
print("random events:", sim("events")); print("same stories, order shuffled:", sim("order"))
S1 = {(a, b): Z.get((a, b), Z.get((b, a))) for a in A for b in A if a != b}; S2 = {(a, b): z(d[a], s[b]) for a in B for b in A}
print("same story first", sum(all(S2[i, i] > S2[i, j] for j in A if j != i) for i in B), "same nearest", sum(near(S1, i, 1) == near(S2, i, 1) for i in B), "top 3", round(st.mean(len(set(near(S1, i, 3)) & set(near(S2, i, 3))) for i in B), 2), "of", len(B))
for p, v in sorted(Z.items(), key=lambda t: -t[1])[:22]:
    print(f"{v:.1f} {T[p[0]]} ~ {T[p[1]]}"); print("      ", "; ".join(" ".join(s[p[0]][i]) + (" = " if s[p[0]][i] == s[p[1]][j] else " ~ ") + " ".join(s[p[1]][j]) for i, j in outline(s[p[0]], s[p[1]])[1]))
ids = list(A); m = np.zeros((40, 40))
for (a, b), v in Z.items(): m[ids.index(a), ids.index(b)] = m[ids.index(b), ids.index(a)] = 1 / (1 + np.exp(v - 1.5))
for k_n in (8, 12, 16):
    lab = fcluster(linkage(squareform(m), "average"), k_n, "maxclust"); print("\ngroups", k_n)
    for k in sorted(set(lab), key=lambda k: -sum(lab == k)): print("  ", sum(lab == k), "; ".join(T[ids[i]] for i in range(40) if lab[i] == k))
