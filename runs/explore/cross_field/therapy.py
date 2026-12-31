"""Genetic interventions by purpose, and those meant to treat somebody against clinical medicine. Uses therapy_labels.csv (one reading, not settled).
Two levels: the work (portrayal of the application where it was judged apart, else of genetics as a whole) and the act (whether the work presents the act as
right, and what comes of it). The act level is NOT a portrayal of an activity.
Writes therapy_works.csv, therapy_portrayal.csv, therapy_acts.csv, therapy_within.csv. Run after activities.py: uv run python runs/explore/cross_field/therapy.py"""
from common import *
from build_table import shared
from label_therapy import INTERVENE

LAB = {(r["imdb_id"], int(r["order"])): r["label"] for r in rows(HERE/"therapy_labels.csv")}
W560 = {r["imdb_id"]: r for r in rows(HERE/"works_560.csv")}
FW = rows(HERE/"field_works.csv")
JUDGED = collections.defaultdict(dict)
for r in rows(V1/"codings/judgements.csv"):
    if r["element"] == "action": JUDGED[r["imdb_id"]].setdefault(int(r["ref"]), r["value"])

def purpose(i, a):
    """The purpose of one intervention; acts with no aim (nature, a germ, an accident) have none."""
    k = (i, a["order"])
    if k in LAB and LAB[k] != "X": return {"T":"treat","P":"prevent","R":"reproductive_wanted","C":"reproductive_imposed","D":"develop_remedy","U":"undo","S":"parts"}[LAB[k]]
    pu = set(a["purpose"])
    if a["agency"] == "none" or pu & {"not_applicable"}: return "no_aim"
    for p in ("weapon","enhance","control","shape_heredity","replicate","reproduce","mastery","labour","food","material","spectacle"):
        if p in pu: return {"control":"control","shape_heredity":"shape_heredity","replicate":"copy_or_revive"}.get(p, p)
    return "other_or_not_stated"
def interventions(i): return [(a, purpose(i, a)) for a in facts(i)["actions"] if a["order"] in GENETIC[i] and a["act"] in INTERVENE]

info, out = {}, []
for i in RATED:
    ps = [p for _, p in interventions(i) if p != "no_aim"]; c = collections.Counter(ps)
    r = W560[i]; own = r["application"] in VALUES
    info[i] = (c, r["application"] if own else r["genetics_as_a_whole"])
    rest = sum(n for p, n in c.items() if p not in ("treat", "prevent", "develop_remedy", "undo"))
    kind = "no_treatment" if not c["treat"] + c["prevent"] else "only_treatment" if not rest else "with_other_purposes"
    out.append((i, r["title"], r["year"], kind, "own judgement" if own else "genetics as a whole", info[i][1], r["genetics_as_a_whole"], " ".join(f"{p}:{n}" for p, n in sorted(c.items()))))
write("therapy_works.csv", ("imdb_id","title","year","treatment","value_from","application","genetics_as_a_whole","interventions"), out)

port = []
def add(name, sel):
    c = collections.Counter(info[i][1] for i in sel); n = len(sel); own = sum(W560[i]["application"] in VALUES for i in sel)
    port.append((name, n, own, *(c[v] for v in VALUES), *(f"{c[v]/n:.2f}" if n else "-" for v in VALUES)))
has = lambda *p: [i for i in RATED if any(info[i][0][x] for x in p)]
K = {r[0]: r[3] for r in out}
add("treats or prevents a disease", has("treat","prevent")); add("  treats existing patients", has("treat")); add("  prevents a disease", has("prevent"))
add("  only such interventions (and remedies, undoing)", [i for i in RATED if K[i] == "only_treatment"]); add("  beside other purposes", [i for i in RATED if K[i] == "with_other_purposes"])
for p in ("reproductive_wanted","reproductive_imposed","develop_remedy","undo","parts","enhance","weapon","copy_or_revive","control","shape_heredity","reproduce","mastery"): add(p, has(p))
ORDINARY = {"tt1263287"}  # an operation chosen by a genetic test: not genetic therapy (the curator, 2026-12-29)
CARE = [i for i in has("treat","prevent","parts") if i not in ORDINARY]
add("genetic therapy as the curator defines it", CARE); add("no genetic therapy by that definition", [i for i in RATED if i not in set(CARE)])
add("neither treats nor prevents", [i for i in RATED if K[i] == "no_treatment"])
add("no purpose in any intervention, or no intervention", [i for i in RATED if not info[i][0]])
write("therapy_portrayal.csv", ("works_with","works","judged_apart",*VALUES,*(f"share_{v}" for v in VALUES)), port); [print(p) for p in port]
print([(r[0], r[1], r[5]) for r in out if r[3] == "only_treatment"])

# Acts: treating a patient by genetics, and in the works drawn for clinical medicine. One vote per work.
PEOPLE = {"human", "alien", "machine", "supernatural"}
def describe(a, kinds, judged):
    pats = [x for x in a["patients"] if x["role"] == "affected" and set(kinds.get(x["id"], ["human"])) & PEOPLE]
    o = [(y["domain"], y["valence"]) for x in pats for y in x["outcomes"]]
    good = any(v == "benefit" and d in ("life","body","mind") for d, v in o); bad = any(v == "harm" for d, v in o)
    return {"n": 1, "judged": judged is not None, **{v: judged == v for v in ("endorsed","contested","unmarked","condemned")},
            "achieved": a["success"] in ("achieved","partly"), "failed": a["success"] == "failed", "stopped": a["success"] == "stopped", "benefit": good, "harm": bad,
            "against": any(x["consent"] in ("overridden","deceived","unaware","coerced","proxy_deceived","no_one") for x in pats), "agreed": any(x["consent"] in ("agreed","proxy") for x in pats),
            "consent_not_stated": all(x["consent"] in ("not_stated","not_applicable") for x in pats), "experimental": a["experimental"] == "yes"}
def kinds_of(f): return {p["id"]: p.get("kind", ["human"]) for p in f["participants"]}
groups = collections.defaultdict(dict)
for i in RATED:
    f = None
    for a, p in interventions(i):
        f = f or facts(i); d = describe(a, kinds_of(f), JUDGED[i].get(a["order"]))
        if p in ("treat","prevent"):
            groups["genetics: treats or prevents"].setdefault(i, []).append(d)
            if K[i] == "only_treatment": groups["genetics: the same, in works with no other purpose"].setdefault(i, []).append(d)
        elif p == "undo": groups["genetics: undoes a change or its disease"].setdefault(i, []).append(d)
        elif p != "no_aim": groups["genetics: every other purpose"].setdefault(i, []).append(d)
for fld, name in (("medical","clinical medicine: treats"), ("medical_research","medical research: trials that also treat"), ("psychiatric","psychiatry: treats")):
    for r in FW:
        if r["field"] != fld or r["drawn"] != "yes": continue
        s = shared[r["imdb_id"]]; J = {x["ref"]: x["value"] for x in s["judgements"]["judgements"] if x["element"] == "action"}
        for a in s["facts"]["actions"]:
            if fld in a["field"] and a["act"] in INTERVENE and {"heal","relieve"} & set(a["purpose"]):
                groups[name].setdefault(r["imdb_id"], []).append(describe(a, kinds_of(s["facts"]), J.get(a["order"], J.get(str(a["order"])))))
cols = ("judged","endorsed","contested","unmarked","condemned","achieved","failed","stopped","benefit","harm","agreed","against","consent_not_stated","experimental")
acts = []
for g, w in groups.items():
    row = [g, len(w), sum(len(v) for v in w.values())]
    for c in cols:
        if c in ("endorsed","contested","unmarked","condemned"):
            x = [sum(d[c] for d in v)/sum(d["judged"] for d in v) for v in w.values() if any(d["judged"] for d in v)]
        else: x = [sum(d[c] for d in v)/len(v) for v in w.values()]
        row.append(f"{sum(x)/len(x):.2f}")
    acts.append(row)
write("therapy_acts.csv", ("acts","works","n_acts",*cols), acts); print(cols); [print(a) for a in acts]

# The same work: its treatments against its other interventions.
score = {"endorsed": 1, "contested": 0, "unmarked": 0, "condemned": -1}; within = []
for i in RATED:
    side = collections.defaultdict(list)
    for a, p in interventions(i):
        v = JUDGED[i].get(a["order"])
        if v and p != "no_aim": side["treat" if p in ("treat","prevent") else "other"].append(score[v])
    if side["treat"] and side["other"]:
        t, o = (sum(side[k])/len(side[k]) for k in ("treat","other")); within.append((i, WORKS[i]["title"], W560[i]["year"], len(side["treat"]), len(side["other"]), f"{t:.2f}", f"{o:.2f}", "treatment better" if t > o else "treatment worse" if t < o else "equal"))
write("therapy_within.csv", ("imdb_id","title","year","treatments_judged","others_judged","treatments_mean","others_mean","which"), within)
print(len(within), collections.Counter(w[-1] for w in within))

# Like with like: only acts that try something untested, and only acts that harm nobody they are done to.
strata = []
pool = {"genetics": groups["genetics: treats or prevents"], "clinical medicine": groups["clinical medicine: treats"], "medical research": groups["medical research: trials that also treat"], "psychiatry": groups["psychiatry: treats"]}
for label, keep in (("untested", lambda d: d["experimental"]), ("not marked untested", lambda d: not d["experimental"]), ("harms the patient", lambda d: d["harm"]), ("no harm to the patient", lambda d: not d["harm"])):
    for g, w in pool.items():
        v = {i: [d for d in ds if d["judged"] and keep(d)] for i, ds in w.items()}; v = {i: x for i, x in v.items() if x}
        m = lambda c: sum(sum(d[c] for d in x)/len(x) for x in v.values())/len(v) if v else float("nan")
        strata.append((label, g, len(v), sum(map(len, v.values())), f"{m('endorsed'):.2f}", f"{m('condemned'):.2f}"))
write("therapy_strata.csv", ("acts","field","works","n_acts_judged","endorsed","condemned"), strata); [print(s) for s in strata]
