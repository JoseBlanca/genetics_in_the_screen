"""Side checks of the README: fates of the bearers of the endorsed side, the six-way agreement of the coders and of
the blind reading, the dilemma-opposition gap with its interval, purposes against losses, and MT-A2 for science in
the other stores (from R005's table). Reads entries.csv, reliability.csv, endings_check.csv. Prints only.
Run: uv run runs/explore/moral_resolutions/checks.py"""
import collections
import csv
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "entries.csv").open(encoding="utf-8")))
sided = [r for r in rows if r["answer"].startswith("pole")]


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    left, right = (collections.Counter(s) for s in zip(*pairs, strict=True))
    pe = sum(left[k] * right[k] for k in left) / n**2
    return round(po, 3), round((po - pe) / (1 - pe), 3)


rel = [(r["coder_1"], r["coder_2"]) for r in csv.DictReader((HERE / "reliability.csv").open(encoding="utf-8"))]
print("coders, answer and loss together", len(rel), kappa(rel))
end = [(r["coded"], r["read_blind"]) for r in csv.DictReader((HERE / "endings_check.csv").open(encoding="utf-8"))]
print("blind reading of endings", len(end), kappa(end))

BAD, GOOD = {"death", "loss", "captivity"}, {"gain", "freedom"}
fates = collections.Counter()
for r in sided:
    i, n = r["entry"].split("#")
    e = json.loads((ROOT / f"works/codings/{i}/conflicts.json").read_text(encoding="utf-8"))["entries"][int(n)]
    f = json.loads((ROOT / f"works/codings/{i}/facts.json").read_text(encoding="utf-8"))
    ends = {p["id"]: {s["fate"] for s in p["story_end"]} for p in f["participants"] if "story_end" in p}
    k = 0 if r["answer"] == "pole_1" else 1
    own, other = (set(e["poles"][j]["bearers"]) for j in (k, 1 - k))
    seen = set().union(*(ends.get(b, set()) for b in own - other)) if own - other else set()
    lost = set().union(*(ends.get(b, set()) for b in other - own)) if other - own else set()
    state = lambda s: "both" if s & BAD and s & GOOD else "bad" if s & BAD else "good" if s & GOOD else "not told"
    fates[r["mode"], r["remainder"], state(seen), state(lost)] += 1
print("sided entries by (own fate)", collections.Counter({}) or {m: dict(collections.Counter({k[2]: 0 for k in fates}) + sum((collections.Counter({k[2]: v}) for k, v in fates.items() if k[0] == m), collections.Counter())) for m in ("dilemma", "opposition", "implicit")})
opp = collections.Counter()
for (m, rem, own, oth), v in fates.items():
    if m == "opposition":
        opp[own, oth] += v
print("opposition (endorsed side's fate, other side's fate)", dict(opp))
print("opposition, loss recorded, by endorsed side's fate", {(rem, own): sum(v for k, v in fates.items() if k[0] == "opposition" and k[1] == rem and k[2] == own) for rem in ("yes", "no") for own in ("bad", "both", "good", "not told")})


def gap(rs):
    num = den = 0
    for code in {r["code"] for r in rs}:
        d, o = ([r["remainder"] == "yes" for r in rs if r["code"] == code and r["mode"] == m] for m in ("dilemma", "opposition"))
        if d and o:
            w = len(d) * len(o) / (len(d) + len(o))
            num, den = num + w * (sum(d) / len(d) - sum(o) / len(o)), den + w
    return num / den if den else None


by = collections.defaultdict(list)
for r in sided:
    by[r["imdb_id"]].append(r)
ids, rng = sorted(by), random.Random(20261230)
g = sorted(x for x in (gap([r for i in rng.choices(ids, k=len(ids)) for r in by[i]]) for _ in range(2000)) if x is not None)
print("gap", round(gap(sided), 3), round(g[50], 3), round(g[1949], 3))
a1 = [r for r in rows if r["code"] == "MT-A1"]
for name, test in (("love or grief", lambda r: r["ground"] == "child_or_love"), ("other purposes", lambda r: r["ground"] != "child_or_love")):
    s = [r for r in a1 if test(r) and r["answer"] == "pole_1"]
    print("MT-A1", name, "order endorsed", len(s), "of", sum(map(test, a1)), "with loss", sum(r["remainder"] == "yes" for r in s))
for rule in ("voiced", "limit", "shown"):
    s = [r for r in a1 if r["contested"] == rule]
    print("A1", rule, len(s), collections.Counter(r["answer"] for r in s))
a2 = [r for r in rows if r["code"] == "MT-A2"]
print("A2 inquiry", [(r["title"], r["conflict"], r["resolution"], r["mode"]) for r in a2 if r["subtype"] == "inquiry"])
both = {r["imdb_id"] for r in a1} & {r["imdb_id"] for r in a2}
print("works with A1 and A2", len(both), collections.Counter((x["answer"], y["answer"]) for x in a1 for y in a2 if x["imdb_id"] == y["imdb_id"]))
old = list(csv.DictReader((ROOT / "runs/explore/knowledge_itself/veiled_knowledge.csv").open(encoding="utf-8")))
v1 = {r["imdb_id"] for r in rows}
print("R005 table", collections.Counter((r["store"], r["knowledge_for"], r["answer"]) for r in old))
mine = {(r["imdb_id"], r["conflict"]): r for r in a2}
hit = [(r["knowledge_for"], mine[r["imdb_id"], r["conflict"]]["subtype"]) for r in old if (r["imdb_id"], r["conflict"]) in mine]
print("same entries in R005", len(hit), collections.Counter(hit))
