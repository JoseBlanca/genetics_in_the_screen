"""The settled portrayal of genetic therapy, from the pilot, the second round and the full run, and its counts.
Per work: the third reader's answer where there was one, else the coders' common one (the first coder's text). The newest coding of a work prevails.
Writes in runs/explore/genetic_therapy/: settled.csv, counts.csv, paired.csv. Run: uv run runs/therapy/results.py"""
import csv, json
from collections import Counter
from math import sqrt
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; OUT = ROOT/"runs/explore/genetic_therapy"
V = ("negative", "mixed", "neutral", "positive"); RANK = dict(zip(V, (0, 1, 1, 2))); THERAPY = ("repair", "parts", "treat", "prevent")
def rows(p):
    with (ROOT/p).open(encoding="utf-8") as h: return list(csv.DictReader(h))
def save(name, header, data):
    with (OUT/name).open("w", encoding="utf-8", newline="") as h: w = csv.writer(h, lineterminator="\n"); w.writerow(header); w.writerows(data)
def wilson(k, n, z=1.959964):
    p = k/n; d = 1+z*z/n; m = p+z*z/(2*n); h = z*sqrt(p*(1-p)/n+z*z/(4*n*n)); return (m-h)/d, (m+h)/d
works = {r["imdb_id"]: r for r in rows("results/why_they_fear_us/v1/inputs/codings/works.csv")}
drawn = {r["imdb_id"] for r in rows("runs/explore/genetic_therapy/main_works.csv") if r["why"].startswith("drawn")}
x, how, waiting = {}, {}, []
for run in ("pilot", "round2", "main"):
    d = HERE/run; adj = {p.stem: p for p in d.glob("coders/therapy-adj*/tt*.json") if ".coder" not in p.name}
    for r in rows((d/"compare.csv").relative_to(ROOT)):
        i = r["imdb_id"]; third = r["differ"] != "none"
        if third and i not in adj: waiting.append((run, i)); x.pop(i, None); continue
        p = adj[i] if third else d/f"coders/therapy-{r['batch']}-c1/{i}.json"; x[i] = json.loads(p.read_text(encoding="utf-8")); how[i] = (run, "third reader" if third else "agreed")
print("settled", len(x), "waiting for the third reader", waiting)
def about(i):
    t = x[i]["therapy"]; k = {q for q in THERAPY if x[i]["health_acts"][q]}; acts = {a["order"]: a for a in json.loads((ROOT/f"works/codings/{i}/facts.json").read_text(encoding="utf-8"))["actions"]}
    e = [acts[n].get("experimental") == "yes" for n in t["acts"]]
    return k, "all" if e and all(e) else "some" if any(e) else "none"
info = {i: about(i) for i in x}
save("settled.csv", ("imdb_id","title","year","type","relevance","run","how","therapy","without_unblamed_harm","result","other","genetics_as_a_whole","kinds","untested","drawn_as_control","reason_therapy","reason_other"),
     [(i, works[i]["title"], works[i]["year"], works[i]["type"], works[i]["relevance"], *how[i], x[i]["therapy"]["value"], x[i]["therapy"]["without_unblamed_harm"], x[i]["therapy"]["result"], x[i]["other"]["value"], works[i]["overall_portrayal"],
       "|".join(q for q in THERAPY if q in info[i][0]) or "none", info[i][1], "yes" if i in drawn else "no", x[i]["therapy"]["reason"], x[i]["other"]["reason"]) for i in sorted(x)])
T = [i for i in x if x[i]["therapy"]["value"] in V and i not in drawn]; val = lambda i: x[i]["therapy"]["value"]
print("coded, not controls", len([i for i in x if i not in drawn]), "| with therapy", len(T), "| others", Counter(val(i) for i in x if i not in drawn and i not in T), "| controls", {works[i]["title"]: val(i) for i in x if i in drawn})
out = []
def add(name, sel, f=val):
    c = Counter(f(i) for i in sel); n = sum(c[v] for v in V)
    if not n: return
    lo, hi = wilson(c["negative"], n); pl, ph = wilson(c["positive"], n); out.append((name, n, *(c[v] for v in V), *(f"{q:.3f}" for q in (c["negative"]/n, lo, hi, c["positive"]/n, pl, ph))))
K = lambda i: info[i][0]
add("genetic therapy", T); add("  without the harm nobody is blamed for", T, lambda i: x[i]["therapy"]["without_unblamed_harm"])
add("  works with no parts", [i for i in T if "parts" not in K(i)]); add("  works with parts", [i for i in T if "parts" in K(i)]); add("  parts only", [i for i in T if K(i) == {"parts"}])
add("  works with no repair", [i for i in T if "repair" not in K(i)]); add("  repairs only", [i for i in T if K(i) == {"repair"}]); add("  treats or prevents, whatever else", [i for i in T if K(i) & {"treat", "prevent"}])
add("  treats or prevents only", [i for i in T if K(i) <= {"treat", "prevent"} and K(i)])
for u in ("all", "some", "none"): add(f"  acts marked untested: {u}", [i for i in T if info[i][1] == u])
for ty in ("film", "episode", "series"): add(f"  {ty}", [i for i in T if works[i]["type"] == ty])
add("  films and episodes", [i for i in T if works[i]["type"] != "series"])
for r in sorted({works[i]["relevance"] for i in T}): add(f"  relevance {r}", [i for i in T if works[i]["relevance"] == r])
for r in ("helps", "harms", "both", "no_effect", "not_told"): add(f"  result: {r}", [i for i in T if x[i]["therapy"]["result"] == r])
B = [i for i in T if x[i]["other"]["value"] in V]; add("both judged: therapy", B); add("both judged: other applications", B, lambda i: x[i]["other"]["value"])
add("only therapy shown", [i for i in T if x[i]["other"]["value"] == "not_shown"])
FW = [r for r in rows("runs/explore/cross_field/field_works.csv") if r["drawn"] == "yes"]
for f in ("medical", "medical_research"):
    s = {r["imdb_id"]: r["portrayal"] for r in FW if r["field"] == f}; add(f, list(s), s.get)
save("counts.csv", ("works", "n", *V, "negative_share", "negative_low", "negative_high", "positive_share", "positive_low", "positive_high"), out)
for o in out: print(o)
cross = Counter((val(i), x[i]["other"]["value"]) for i in B); save("paired.csv", ("therapy", "other_applications", "works"), [(a, b, cross[a, b]) for a in V for b in V])
d = Counter((RANK[val(i)] > RANK[x[i]["other"]["value"]]) - (RANK[val(i)] < RANK[x[i]["other"]["value"]]) for i in B); print("therapy better", d[1], "same level", d[0], "worse", d[-1], "|", {k: v for k, v in cross.items()})
