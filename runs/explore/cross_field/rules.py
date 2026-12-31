"""How far the differences between the rules of the sheets could explain the contrast: judgements moved as far as another field's rule could move them.
Bounds, not new codings: nobody judged these works again. Writes rules_sensitivity.csv, rules_works.csv and outcome_by_field.csv.
Run: uv run python runs/explore/cross_field/rules.py"""
from common import *
from build_table import shared
FW = [r for r in rows(HERE/"field_works.csv") if r["drawn"] == "yes"]
AGAINST = {"overridden","deceived","unaware","coerced","proxy_deceived","no_one"}
NOT_PEOPLE = {"animal","plant","microbe","environment","thing"}
res, moved = [], []
def shares(v): c = collections.Counter(v); return [c[x] for x in VALUES] + [f"{c[x]/len(v):.3f}" for x in VALUES]
def study(field, use_v1=False):
    W = []
    for r in FW:
        if r["field"] != field: continue
        i = r["imdb_id"]
        if use_v1:
            f = facts(i); mine = [a for a in f["actions"] if a["order"] in GENETIC[i]]
            J = {int(x["ref"]): x["value"] for x in G_J[i]}
        else:
            f = shared[i]["facts"]; mine = [a for a in f["actions"] if field in a["field"]]
            J = {int(x["ref"]): x["value"] for x in shared[i]["judgements"]["judgements"] if x["element"] == "action"}
        kind = {p["id"]: set(p.get("kind", ["human"])) for p in f["participants"]}
        done = [a for a in mine if a["success"] != "stopped"]
        harm = [y for a in done for x in a["patients"] if not kind.get(x["id"], set()) <= NOT_PEOPLE or not kind.get(x["id"]) for y in x["outcomes"] if y["valence"] == "harm"]
        W.append({"id": i, "title": r["title"], "p": r["portrayal"], "harm": bool(harm), "unmeant": bool(harm) and all(y["foresight"] in ("unforeseen","not_applicable") for y in harm),
                  "against": any(x["consent"] in AGAINST for a in done for x in a["patients"]), "animal": any(a.get("cost_to_animal") == "injury_or_death" for a in mine) or any(
                      y["valence"] == "harm" for a in done for x in a["patients"] if kind.get(x["id"]) and kind[x["id"]] <= {"animal","environment","plant"} for y in x["outcomes"]),
                  "endorsed": any(J.get(a["order"]) == "endorsed" for a in mine), "condemned": any(J.get(a["order"]) == "condemned" for a in mine)})
    return W
G_J = collections.defaultdict(list)
for x in rows(V1/"codings/judgements.csv"):
    if x["element"] == "action": G_J[x["imdb_id"]].append(x)
def scenario(field, name, W, test, to):
    v = [to(w["p"]) if test(w) else w["p"] for w in W]
    hit = [w for w in W if test(w) and to(w["p"]) != w["p"]]
    res.append((field, name, len(W), len(hit), *shares(v)))
    moved.extend((field, name, w["id"], w["title"], w["p"], to(w["p"])) for w in hit)
one = {"positive": "mixed", "neutral": "mixed", "mixed": "mixed", "negative": "negative"}
low = lambda p: one[p]; worst = lambda p: "negative"; neu = lambda p: "neutral" if p == "positive" else p; up = lambda p: "mixed" if p == "negative" else p
for f in ("medical","nature_study","nature_practice","psychiatric","medical_research"):
    W = study(f); scenario(f, "as coded", W, lambda w: False, low)
    scenario(f, "any harm to people counts: one step (at best mixed)", W, lambda w: w["harm"], low)
    scenario(f, "any harm to people counts: negative", W, lambda w: w["harm"], worst)
    scenario(f, "acts without consent: at best mixed", W, lambda w: w["against"], low)
    scenario(f, "good work nobody endorses: neutral", W, lambda w: not w["endorsed"], neu)
    if f.startswith("nature"): scenario(f, "harm to animals or places counts: at best mixed", W, lambda w: w["animal"], low); scenario(f, "harm to animals or places counts: negative", W, lambda w: w["animal"], worst)
    scenario(f, "all together, at best mixed", W, lambda w: w["harm"] or w["against"] or w["animal"] and f.startswith("nature"), low)
    scenario(f, "all together: negative", W, lambda w: w["harm"] or w["against"] or w["animal"] and f.startswith("nature"), worst)
G = study("genetics", True); scenario("genetics", "as coded", G, lambda w: False, low)
scenario("genetics", "negative only where an act of genetics is condemned (else mixed)", G, lambda w: not w["condemned"], up)
scenario("genetics", "the same, and harm all unmeant is never negative", G, lambda w: not w["condemned"] or w["unmeant"], up)
write("rules_sensitivity.csv", ("field","scenario","works","works_moved",*VALUES,*(f"share_{v}" for v in VALUES)), res)
write("rules_works.csv", ("field","scenario","imdb_id","title","as_coded","moved_to"), moved)
[print(r[0], "|", r[1], "|", r[2], r[3], r[8:]) for r in res]
o = []
for f in ("nature_study","nature_practice","medical","medical_research","psychiatric"):
    v = []
    for r in FW:
        if r["field"] == f: v += [b["intervention_outcome"] for b in shared[r["imdb_id"]]["derived"]["by_field"] if b["field"] == f]
    c = collections.Counter(v); o.append((f, len(v), *(c[x] for x in VALUES), len(v)-sum(c[x] for x in VALUES)))
c = collections.Counter(WORKS[i]["intervention_outcome"] for i in RATED); o.append(("genetics", 560, *(c[x] for x in VALUES), 560-sum(c[x] for x in VALUES)))
write("outcome_by_field.csv", ("field","works",*VALUES,"not_applicable"), o); [print(x) for x in o]

# The same evidence, judged by each field's rule: share negative among works alike in coded harm to people and in having an act of the field the work condemns.
cells, S = [], {f: study(f) for f in ("nature_study","nature_practice","medical","medical_research","psychiatric")} | {"genetics": G}
key = lambda w: (w["harm"], w["condemned"])
for k in ((False, False), (False, True), (True, False), (True, True)):
    for f, W in S.items():
        x = [w for w in W if key(w) == k]; n = sum(w["p"] == "negative" for w in x); p = sum(w["p"] == "positive" for w in x)
        cells.append(("yes" if k[0] else "no", "yes" if k[1] else "no", f, len(x), n, p, f"{n/len(x):.2f}" if x else "-"))
write("rules_same_evidence.csv", ("harm_to_people","an_act_condemned","field","works","negative","positive","share_negative"), cells); [print(c) for c in cells]
std = []
for f, W in S.items():
    for ruler in ("medical_research", "genetics"):
        r = {k: [w["p"] == "negative" for w in S[ruler] if key(w) == k] for k in {key(w) for w in W}}
        std.append((f, ruler, len(W), f"{sum(w['p']=='negative' for w in W)/len(W):.2f}", f"{sum(sum(r[key(w)])/len(r[key(w)]) for w in W)/len(W):.2f}"))
write("rules_standardised.csv", ("field","judged_as","works","negative_as_coded","negative_if_judged_as"), std); [print(s) for s in std]
