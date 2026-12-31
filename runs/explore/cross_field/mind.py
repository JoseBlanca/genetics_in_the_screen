"""Psychiatry and psychology: status of the two lists, and what the settled coding of the psychiatrists' works can separate.
The coding has ONE portrayal of psychiatry per work; here works are only grouped by the acts they show. The groups use facts (who, what, consent), never the judgements.
Writes mind_status.csv, mind_groups.csv, mind_people.csv, mind_works.csv, traits.csv. Run after activities.py and therapy.py: uv run python runs/explore/cross_field/mind.py"""
from common import *
from build_table import shared, portrayals, lists, SWAP
from label_therapy import INTERVENE
from therapy import W560, JUDGED, purpose, groups
MIND = {"psychiatric","psychological","mind_not_stated"}
AGAINST = {"overridden","deceived","unaware","coerced","proxy_deceived"}
FW = [r for r in rows(HERE/"field_works.csv") if r["drawn"] == "yes"]
L = load("runs/mind/lists.json"); OWN = {"psychologist","psychoanalyst","counsellor","therapist_only"}; PSY = {"psychiatrist","psychiatric_staff"}
status = []
for w in L["psychologists"]:
    p = set(w["professions"]); who = "own_profession" if p & OWN else "psychiatrist" if p & PSY else "somebody_else"; i = w["imdb_id"]
    act = "experiment_and_care" if "experiments" in w["does"] and {"treats"} & set(w["does"]) else "experiment" if "experiments" in w["does"] else "care_or_assessment"
    status.append((i, w["title"], w["year"], w["period"], w["layer"], who, act, "|".join(w["professions"]), w["in_both"], "yes" if i in shared else "no", portrayals(i).get("psychological", "none") if i in shared else "not_coded", portrayals(i).get("psychiatric", "none") if i in shared else "not_coded"))
write("mind_status.csv", ("imdb_id","title","year","period","layer","who","what","professions","in_both","coded","psychological","psychiatric"), status)
print("psychologists' list", len(status), collections.Counter(s[5] for s in status)); print(collections.Counter((s[5], s[6]) for s in status)); print("in both", sum(s[8] == "yes" for s in status), "coded", collections.Counter((s[9], s[10] != "none", s[10]) for s in status if s[9] == "yes"))
print("who by layer/period", collections.Counter((s[5], s[4]) for s in status))

def content(i, flds):
    f = shared[i]["facts"]; acts = [a for a in f["actions"] if flds & set(a["field"])]
    did = [a for a in acts if a["success"] != "stopped"]
    pats = lambda a: [x["consent"] for x in a["patients"] if x["role"] in ("affected","source")]
    return {"care": any(a["act"] == "care" and {"heal","relieve","protect"} & set(a["purpose"]) for a in did),
            "experiment": any(a["experimental"] == "yes" or "experiment" in a["technique_mind"] for a in did),
            "without_consent": any(set(pats(a)) & AGAINST for a in did), "agreed": any("agreed" in pats(a) for a in did),
            "confines": any(a["act"] == "confine" or "confinement" in a["technique_mind"] for a in did),
            "invasive": any({"shock","brain_surgery"} & set(a["technique_mind"]) for a in did), "hypnosis": any("hypnosis" in a["technique_mind"] for a in did),
            "other_ends": any(a["act"] in INTERVENE | {"confine","damage"} and {"control","reform","punish","acquire","evade","weapon"} & set(a["purpose"]) for a in did)}
P = [r for r in FW if r["field"] == "psychiatric"]; C = {r["imdb_id"]: content(r["imdb_id"], MIND) for r in P}
write("mind_works.csv", ("imdb_id","title","year","portrayal",*next(iter(C.values()))), [(r["imdb_id"], r["title"], r["year"], r["portrayal"], *("yes" if v else "no" for v in C[r["imdb_id"]].values())) for r in P])
out = []
def add(field, name, ids, val):
    c = collections.Counter(val[i] for i in ids); n = len(ids); out.append((field, name, n, *(c[v] for v in VALUES), f"{c['negative']/n:.2f}" if n else "-", f"{c['positive']/n:.2f}" if n else "-"))
val = {r["imdb_id"]: r["portrayal"] for r in P}
bad = lambda c: c["experiment"] or c["without_consent"] or c["other_ends"]
add("psychiatry", "all", list(C), val)
for k in next(iter(C.values())): add("psychiatry", k, [i for i in C if C[i][k]], val); add("psychiatry", f"no {k}", [i for i in C if not C[i][k]], val)
add("psychiatry", "care, and no experiment, no act without consent, no other end", [i for i in C if C[i]["care"] and not bad(C[i])], val)
add("psychiatry", "the same, and nobody confined", [i for i in C if C[i]["care"] and not bad(C[i]) and not C[i]["confines"]], val)
add("psychiatry", "experiment, act without consent or other end", [i for i in C if bad(C[i])], val)
for fld, name in (("medical","clinical medicine"), ("medical_research","medical research")):
    M = [r for r in FW if r["field"] == fld]; D = {r["imdb_id"]: content(r["imdb_id"], {fld}) for r in M}; v = {r["imdb_id"]: r["portrayal"] for r in M}
    for k in ("experiment","without_consent","other_ends"): add(name, k, [i for i in D if D[i][k]], v); add(name, f"no {k}", [i for i in D if not D[i][k]], v)
    add(name, "care, and no experiment, no act without consent, no other end", [i for i in D if D[i]["care"] and not bad(D[i])], v); add(name, "experiment, act without consent or other end", [i for i in D if bad(D[i])], v)
# Genetics by the same facts, over the interventions somebody means.
def gen(i):
    did = [a for a in facts(i)["actions"] if a["order"] in GENETIC[i] and a["act"] in INTERVENE and a["agency"] != "none" and a["success"] != "stopped"]
    con = [x["consent"] for a in did for x in a["patients"] if x["role"] in ("affected","source")]
    tr = {t for a in did for t in a["trait"]}; pu = {p for a in did for p in a["purpose"]}
    return {"any": bool(did), "experiment": any(a.get("experimental") == "yes" for a in did), "without_consent": bool(set(con) & AGAINST), "other_ends": bool(pu & {"control","reform","punish","acquire","evade","weapon"}),
            "mind_or_self": bool(tr & {"behaviour","intelligence","identity","sexuality"}), "body_or_illness_only": bool(tr & {"disease","ability","appearance","lifespan","fertility"}) and not tr & {"behaviour","intelligence","identity","sexuality"}}
G = {i: gen(i) for i in RATED}; ga = {i: W560[i]["application"] if W560[i]["application"] in VALUES else W560[i]["genetics_as_a_whole"] for i in RATED}; G = {i: g for i, g in G.items() if g["any"]}
for k in ("experiment","without_consent","other_ends"): add("genetics, application or whole", k, [i for i in G if G[i][k]], ga); add("genetics, application or whole", f"no {k}", [i for i in G if not G[i][k]], ga)
add("genetics, application or whole", "no experiment, no act without consent, no other end", [i for i in G if not bad(G[i])], ga); add("genetics, application or whole", "experiment, act without consent or other end", [i for i in G if bad(G[i])], ga)
for k in ("mind_or_self","body_or_illness_only"):
    add("genetics, application or whole", k, [i for i in G if G[i][k]], ga)
    for w in (True, False): add("genetics, application or whole", f"{k}, {'some' if w else 'no'} act without consent", [i for i in G if G[i][k] and G[i]["without_consent"] == w], ga)
write("mind_groups.csv", ("field","works_with","works",*VALUES,"share_negative","share_positive"), out); [print(o) for o in out]

# What the intervention changes, act by act: one vote per work. Judged acts only.
T = collections.defaultdict(lambda: collections.defaultdict(list))
SELF, BODY = {"behaviour","intelligence","identity","sexuality"}, {"disease","ability","appearance","lifespan","fertility"}
for i in RATED:
    for a in facts(i)["actions"]:
        v = JUDGED[i].get(a["order"])
        if a["order"] not in GENETIC[i] or a["act"] not in ("modify","create") or a["agency"] == "none" or not v or purpose(i, a) == "undo": continue
        s, b = bool(SELF & set(a["trait"])), bool(BODY & set(a["trait"]))
        k = "self and body" if s and b else "self only" if s else "body only" if b else "neither"
        T[a["act"], k][i].append(v)
tr = [(a, k, len(w), sum(map(len, w.values())), *(f"{sum(x.count(v)/len(x) for x in w.values())/len(w):.2f}" for v in ("endorsed","condemned"))) for (a, k), w in sorted(T.items())]
write("traits.csv", ("act","changes","works","n_acts_judged","endorsed","condemned"), tr); [print(t) for t in tr]
# Who does the acts of the mind in every settled shared coding.
pe = collections.defaultdict(set)
for i, s in shared.items():
    prof = {p["id"]: set(p.get("profession", [])) for p in s["facts"]["participants"]}
    for a in s["facts"]["actions"]:
        for f in MIND & set(a["field"]):
            for g in a["agents"]:
                for q in prof.get(g, {"not_a_participant"}): pe[f, "experiment" if a["experimental"] == "yes" or "experiment" in a["technique_mind"] else a["act"] if a["act"] in ("care","confine","discover") else "other", q].add(i)
write("mind_people.csv", ("field","act","profession","works"), [(*k, len(v)) for k, v in sorted(pe.items())])
ps = [(i, shared[i]["facts"]["title"], portrayals(i)["psychological"]) for i in shared if "psychological" in portrayals(i)]; print("psychological judged anywhere", len(ps), collections.Counter(p[2] for p in ps))
