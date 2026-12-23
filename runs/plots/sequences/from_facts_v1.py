"""Can the settled facts codings stand in for the event coding? Derives events from facts.json, runs the nine
profiles on them, and compares with the profiles found in the event coding.
Run: uv run runs/plots/sequences/from_facts.py <folder holding tt.../facts.json>"""
import json, sys, statistics as st
from pathlib import Path
from align import A, T
from common import HERE
from profiles import PROFILES, fine, judge, ending
ROOT = Path(sys.argv[1])
def roles(F):
    P = {p["id"]: p for p in F["participants"]}; acts = F["actions"]; R = {}
    makers = {x for a in acts if a["act"] in ("create", "modify") and a["agency"] == "intentional" for x in a["agents"]}
    changed = {q["id"] for a in acts if a["act"] == "modify" for q in a["patients"] if q["role"] == "affected"}
    sources = {q["id"] for a in acts if a["act"] == "create" for q in a["patients"] if q["role"] == "source"}
    copied = {r["b"] for r in F["relations"] if r["relation"] == "continues"}
    kin = {x for r in F["relations"] if r["relation"] in ("genetic_parent_of", "rearing_parent_of", "genetic_sibling_of", "rearing_sibling_of", "partner_of") for x in (r["a"], r["b"])}
    for i, p in P.items():
        if "abstract" in p: R[i] = "WORK"; continue
        o = p["origin"]; nr = p["narrative_role"]; nr = nr if isinstance(nr, str) else nr[0]["value"]
        R[i] = ("GERM" if "microbe" in p["kind"] else "WORK" if p["kind"] == ["thing"] else "COPY" if o == "cloned" else "BRED" if o == "selected" else
                "ENGINEERED" if o in ("engineered", "assembled") else "CHANGED" if o == "altered" or i in changed else "SCIENTIST_MAKER" if i in makers else
                "ORIGINAL" if i in copied or i in sources else "BORN_DIFFERENT" if not {"none", "not_applicable"} & set(p["genetic_status"]) else
                "STATE_POWER" if p["collectivity"] == "organisation" else "PARENT" if i in kin else "RIVAL" if nr == "antagonist" else "HERO" if nr == "protagonist" else "PEOPLE")
    return R
def verb(a, q, R):
    act = a["act"]; O = {(o["domain"], o["valence"]) for o in q["outcomes"]}
    if act == "create": return "copies" if q["role"] == "source" and "cloning" in a["technique"] else "breeds" if "selection" in a["technique"] and q["role"] == "product" else "makes" if q["role"] == "product" else None
    if act == "damage": return "kills" if ("life", "harm") in O else "attacks"
    if act == "care": return "saves" if ("life", "benefit") in O and a["technique"] == ["not_applicable"] else "heals"
    if act == "argue": return "warns" if a["stance"] == "against" else None
    return {"modify": "alters", "prevent": "bars_birth", "discover": "learns_origin" if a["genetic"] else "learns_secret", "reveal": "reveals", "conceal": "hides_origin" if a["genetic"] else "hides_secret",
            "use": "experiments_on", "confine": "confines", "free": "frees", "accept": "loves", "raise": "loves", "reject": "abandons", "halt": "destroys", "rule": "condemns"}.get(act)
def in_order(F):
    """The story's order: an action added in a revision goes after the one it names."""
    out = [a for a in F["actions"] if "placed_after" not in a]
    for a in F["actions"]:
        if "placed_after" in a: out.insert(next((k + 1 for k, b in enumerate(out) if b["order"] == a["placed_after"]), 0), a)
    return out
def events(F):
    R = roles(F); acts = in_order(F); out = []
    lost = {r["b"] for r in F["relations"] if r["relation"] == "continues"}; made = {q["id"] for a in acts if a["act"] == "create" for q in a["patients"] if q["role"] == "product"}
    dies = {q["id"] for a in acts for q in a["patients"] for o in q["outcomes"] if (o["domain"], o["valence"]) == ("life", "harm")}
    out += [("ORIGINAL", "dies", "-") for i in sorted(lost - made - dies)]
    for a in acts:
        a["genetic"] = a["trait"] not in (["none"], ["not_applicable"]); ag = [x for x in a["agents"] if x in R] or [None]; got = []
        for q in a["patients"]:
            if q["role"] in ("addressee", "carrier") or q["id"] not in R: continue
            v = verb(a, q, R)
            if not v: continue
            for g in ag:
                r = R[g] if g else "CHANCE"; p = R[q["id"]]
                if a["act"] in ("create", "modify") and a["agency"] == "intentional" and g and not (r in ("COPY", "ENGINEERED", "BRED") or g == q["id"]): r = "SCIENTIST_MAKER"
                if v == "frees" and (g == q["id"] or g is None): e = (p, "escapes", "-")
                elif r == "GERM" and v in ("attacks", "kills", "alters"): e = (r, "infects", p)
                elif a["success"] in ("failed", "stopped") and v in ("kills", "copies", "makes", "alters"): continue
                else: e = (r, v, p)
                got.append(e)
                if v == "alters" and ("body", "harm") in {(o["domain"], o["valence"]) for o in q["outcomes"]}: got.append((p, "transforms", "-"))
            if any(o["domain"] == "life" and o["valence"] == "harm" for o in q["outcomes"]) and v not in ("kills",): got.append((R[q["id"]], "dies", "-"))
        for z in {"ban", "refusal"} & set(a["defies"]): got += [(R[g], "disobeys", "SCIENTIST_MAKER") for g in ag if g]
        out += [e for k, e in enumerate(got) if e not in got[:k]]
    return out
files = {i: ROOT / i / "facts.json" for i in A if (ROOT / i / "facts.json").exists()}
S = {i: json.loads(f.read_text(encoding="utf-8")) for i, f in files.items()}
E = {i: events(F) for i, F in S.items()}
print(len(E), "of", len(A), "pilot works; with units:", sum(bool(F["units"]) for F in S.values()), "; events per work: facts", st.mean(map(len, E.values())), "pilot", st.mean(len(fine(A[i])) for i in E))
both = a_ = b_ = 0
for n, p in PROFILES.items():
    x = {i for i in E if judge(fine(A[i]), p)[0] == "fits"}; y = {i for i in E if judge(E[i], p)[0] == "fits"}
    both += len(x & y); a_ += len(x); b_ += len(y)
    print(f"{n}: pilot {len(x)}, facts {len(y)}, both {len(x & y)} | lost:", [(T[i], judge(E[i], p)[2]) for i in x - y], "| new:", [T[i] for i in y - x])
print("total", a_, b_, "both", both)
end = {i: ending(fine(A[i]), {k for k, e in enumerate(A[i]["events"]) if e["tried"]}) for i in E}
cen = {i: [(p["name"], s["fate"]) for p in S[i]["participants"] if p.get("origin") in ("cloned", "engineered", "altered", "selected", "assembled") or "abstract" not in p and "microbe" in p["kind"] for s in p.get("story_end", [])] for i in E}
print("open in the pilot:", sum(v == "open" for v in end.values()), "of which the facts give a fate for a made being:", sum(end[i] == "open" and bool(cen[i]) for i in E))
