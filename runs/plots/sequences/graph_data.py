"""The nine profiles as one graph: the parts they share are the nodes, and an edge joins two parts that follow
each other in a story. Prints the graph and returns it for the figure. Run: uv run runs/plots/sequences/graph_data.py"""
from collections import defaultdict
from align import A, T
from common import TERMS
from profiles import PROFILES, ending, fine, is_made, judge

# steps of the profiles that are the same part; those that depend on the event are in part()
SAME = {"loose": "loose", "attacks people": "attacks", "attacks": "attacks", "turns on its makers": "turns", "rebels": "turns",
        "turns against the parent": "turns", "germ made": "germ", "infects": "infects", "spreads": "infects", "the truth about it": "found",
        "found out": "found", "cure": "cure", "raised as one's own": "loved", "loved as the lost one": "loved", "taken in": "loved",
        "origin hidden": "hidden", "learns what it is": "learns", "learns the truth": "learns", "a death": "death", "transforms": "transforms",
        "used or held": "used", "rejected or hunted": "rejected", "condemned": "rejected", "proves itself": "proves", "the plan": "plan",
        "love": "love", "defied or given up": "defied", "the blood under suspicion": "suspect", "kills": "bkills",
        "strikes again": "bkills2", "stopped": "bstopped"}
def part(profile, step, e, story):
    if step in ("made", "copied", "altered"):
        if e is None: roles = [x for v in story for x in (v[0], v[2]) if is_made(x)]; return "altered" if roles[0] == "CHANGED" else "copied" if roles[0] == "COPY" else "made"
        return "copied" if TERMS[e[1]]["medium"] == "copies" else "altered" if e[2] == "CHANGED" else "made"
    if step == "hidden or found out": return "hidden" if TERMS[e[1]]["medium"] == "hides" else "found"
    if profile == "The killer with bad blood" and step == "found out": return "bfound"
    return SAME[step]
def paths():
    out = []
    for name, stages in PROFILES.items():
        for i, s in A.items():
            x = fine(s); v, found, _ = judge(x, stages)
            if v != "fits": continue
            steps = [st[0] for g in stages for st in g]
            p = [part(name, n, None, x) for n in ("made", "altered") if n in steps and n not in found]
            for k, n in sorted((k, n) for n, k in found.items()):
                q = part(name, n, x[k], x)
                if q not in p: p.append(q)
            out.append((name, i, p, "end_" + ending(x, {k for k, e in enumerate(s["events"]) if e["tried"]})))
    return out
if __name__ == "__main__":
    P = paths(); E = defaultdict(set); N = defaultdict(set)
    for n, i, p, end in P:
        print(n, "|", T[i], "|", " > ".join([*p, end]))
        for a, b in zip([*p], [*p[1:], end]): E[a, b].add(i)
        for a in [*p, end]: N[a].add(i)
    print(len({i for _, i, _, _ in P}), "stories")
    print({k: len(v) for k, v in N.items()})
    print(sorted(((len(v), *k) for k, v in E.items()), reverse=True))
