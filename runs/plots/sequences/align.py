"""Local alignment (Smith-Waterman) of the plot sequences, and embeddings of the retellings and dossiers.
Scores: a shared term counts more the rarer it is among the 40 stories; "mixed" gives partial credit when only
the medium or coarse terms agree. Each pair's score is given in standard deviations above random stories of the
same two lengths, drawn from the pool of all events. Run: uv run runs/plots/sequences/align.py"""
import json, math, random, re, statistics as st, urllib.request
from collections import Counter
from common import HERE, LEVELS, TERMS, events, read

GAP, N_NULL = 1.0, 300  # guessed
rng = random.Random(20261223)
A = read("c1", "c2", "c3", "c4", "c5"); B = read("d1", "d2", "e1")
old = HERE / "round1"
A["tt4578118"] = read("c3", base=old)["tt4578118"]; B["tt4578118"] = read("d1", base=old)["tt4578118"]
T = {i: s["title"].replace("Star Trek: ", "ST ")[:30] for i, s in A.items()}

def make_term_scores(level):
    n = [Counter(), Counter()]
    for s in A.values():
        for a, v, p in events(s, level):
            n[0].update([a, p]); n[1][v] += 1
    out = []
    for c in n:
        tot = sum(c.values()); info = {t: -math.log2(k / tot) for t, k in c.items()}
        mean = sum(c[t] / tot * info[t] for t in c); out.append({t: x / mean for t, x in info.items()})
    return out  # information of each term, 1 on average

INFO = {l: make_term_scores(l) for l in LEVELS}
def term(x, y, kind, mode):
    if mode != "mixed": return INFO[mode][kind].get(x, 1.5) if x == y else -0.6
    if x == y: return INFO["medium"][kind].get(x if x == "-" else TERMS[x]["medium"], 1.5)
    if "-" in (x, y): return -0.6
    if TERMS[x]["medium"] == TERMS[y]["medium"]: return 0.8 * INFO["medium"][kind].get(TERMS[x]["medium"], 1.5)
    return 0.2 if TERMS[x]["coarse"] == TERMS[y]["coarse"] else -0.6
memo = {}
def pair(e, f, mode):
    k = (e, f, mode)
    if k not in memo:
        memo[k] = 1.0 * term(e[1], f[1], 1, mode) + 0.5 * term(e[0], f[0], 0, mode) + 0.5 * term(e[2], f[2], 0, mode) - 0.3
    return memo[k]
def sw(x, y, mode, path=False):
    h = [[0.0] * (len(y) + 1) for _ in range(len(x) + 1)]; best = (0.0, 0, 0)
    for i, a in enumerate(x, 1):
        for j, b in enumerate(y, 1):
            h[i][j] = max(0.0, h[i-1][j-1] + pair(a, b, mode), h[i-1][j] - GAP, h[i][j-1] - GAP); best = max(best, (h[i][j], i, j))
    if not path: return best[0]
    s, i, j = best; out = []
    while i and j and h[i][j] > 0:
        if math.isclose(h[i][j], h[i-1][j-1] + pair(x[i-1], y[j-1], mode)): out.append((i-1, j-1)); i -= 1; j -= 1
        elif math.isclose(h[i][j], h[i-1][j] - GAP): i -= 1
        else: j -= 1
    return s, out[::-1]
def seqs(S, mode): return {i: events(s, "fine" if mode == "mixed" else mode) for i, s in S.items()}
null = {}
def z(x, y, mode, pool):
    k = (mode, *sorted((len(x), len(y))))
    if k not in null:
        v = [sw([rng.choice(pool) for _ in range(k[1])], [rng.choice(pool) for _ in range(k[2])], mode) for _ in range(N_NULL)]
        null[k] = (st.mean(v), st.stdev(v))
    return (sw(x, y, mode) - null[k][0]) / null[k][1]
def embed(texts):
    req = urllib.request.Request("http://localhost:1234/v1/embeddings", json.dumps({"model": "text-embedding-nomic-embed-text-v1.5", "input": ["clustering: " + t for t in texts]}).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r: return [d["embedding"] for d in json.load(r)["data"]]
def cos(a, b): return sum(p * q for p, q in zip(a, b)) / math.sqrt(sum(p * p for p in a) * sum(q * q for q in b))

def score_all():
    R = {}
    for mode in (*LEVELS, "mixed"):
        a, b = seqs(A, mode), seqs(B, mode); pool = [e for s in a.values() for e in s]
        R[mode] = ({(i, j): z(a[i], a[j], mode, pool) for i in A for j in A if i != j}, {(i, j): z(b[i], a[j], mode, pool) for i in B for j in A})
    ia, ib = list(A), list(B)
    ea = dict(zip(ia, embed([A[i]["retelling"] for i in ia]))); eb = dict(zip(ib, embed([B[i]["retelling"] for i in ib])))
    R["emb. retelling"] = ({(i, j): cos(ea[i], ea[j]) for i in A for j in A if i != j}, {(i, j): cos(eb[i], ea[j]) for i in B for j in A})
    syn = {}
    for i in ia:
        t = (HERE.parents[2] / "works" / "dossiers" / f"{i}.md").read_text(encoding="utf-8")
        syn[i] = re.sub(r"\[[^\]]*\]", "", t.split("## ")[1])[:6000]
    ed = dict(zip(ia, embed([syn[i] for i in ia])))
    R["emb. dossier"] = ({(i, j): cos(ed[i], ed[j]) for i in A for j in A if i != j}, None)
    return R

def near(S, i, n): return [j for j in sorted((j for (x, j) in S if x == i and j != i), key=lambda j: -S[i, j])][:n]
if __name__ == "__main__":
    R = score_all()
    (HERE / "scores.json").write_text(json.dumps({m: {f"{i} {j}": round(v, 4) for (i, j), v in s[0].items() if i < j} for m, s in R.items()}, indent=1), encoding="utf-8")
    for m, (s, d) in R.items():
        line = f"{m:15}"
        if d:
            line += f" same story first: {sum(all(d[i, i] > d[i, j] for j in A if j != i) for i in B)}/{len(B)}; same nearest story: {sum(near(s, i, 1) == near(d, i, 1) for i in B)}/{len(B)}; shared top 3: {st.mean(len(set(near(s, i, 3)) & set(near(d, i, 3))) for i in B):.2f}/3"
        if m[:3] != "emb": line += f"; pairs above 2 sd {sum(v > 2 for (i, j), v in s.items() if i < j)}, 3 sd {sum(v > 3 for (i, j), v in s.items() if i < j)} of 780"
        print(line)
    for m in ("medium", "mixed", "coarse", "emb. retelling", "emb. dossier"):
        print("\n##", m); s = R[m][0]
        for i in A: print("  ", T[i], "->", "; ".join(f"{T[j]} {s[i, j]:.2f}" for j in near(s, i, 3)))
