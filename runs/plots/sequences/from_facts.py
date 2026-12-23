"""The settled facts codings (facts.json) translated into plot events, and the nine profiles run on them.
Second version, adjusted on the 40 pilot works only; test_works.csv holds the works kept for the test.
Run: uv run runs/plots/sequences/from_facts.py [pilot|test]     (test only after the script is frozen)

Rules of the translation
 roles   one per participant from its part in the making: made beings by origin; makers are those who create or alter a
         being or germ on purpose, whoever set them to it, and the spokesmen of a maker company. Someone altered
         during the story is CHANGED only from then on, and a maker who is altered stays the maker.
 knowing the facts name a piece of knowledge as the topic; it is written about the being it concerns: the source if
         listed, else the made or born being who learns, tells or hides it, else the central being.
 bonds   two people who bond are written once, one towards the other. An agent who only gains by its act is no patient.
 germs   harm done with a biological agent is written as the germ infecting.
 ending  the fate the facts give the central being; without one, the last events, as for the pilot codings."""
import csv, json, sys, statistics as st
from collections import Counter
from common import HERE, TERMS
from profiles import PROFILES, ending, fine, judge

ROOT = HERE.parents[2] / "works" / "codings"
BEINGS = {"COPY", "BRED", "ENGINEERED", "CHANGED", "BORN_DIFFERENT"}
MADE = BEINGS - {"BORN_DIFFERENT"}
FATE = {"death": "destroyed", "captivity": "captive", "freedom": "free", "gain": "accepted", "loss": "rejected", "transformation": "transformed"}

def in_order(F):
    out = [a for a in F["actions"] if "placed_after" not in a]
    for a in F["actions"]:
        if "placed_after" in a: out.insert(next((k + 1 for k, b in enumerate(out) if b["order"] == a["placed_after"]), 0), a)
    return out
def is_breeding(a):
    T_ = set(a["technique"])
    return a["act"] == "create" and T_ <= {"selection", "natural_reproduction", "assisted_reproduction"} and ("shape_heredity" in a["purpose"] or T_ <= {"selection", "natural_reproduction"} and "selection" in T_)
def is_ordinary_birth(a):
    return a["act"] == "transmit" or a["act"] == "create" and set(a["technique"]) == {"natural_reproduction"} and not is_breeding(a)
def has(q, domain, valence): return any((o["domain"], o["valence"]) == (domain, valence) for o in q["outcomes"])
def is_turned(a, q, p):
    """Turned into something else, not merely altered: the change harms body and mind, or body and genome, or it
    changes the kind of being during the story."""
    return has(q, "body", "harm") and (has(q, "mind", "harm") or has(q, "genome", "harm")) or a["backstory"] == "no" and any(c["trait"] == "kind" and c["after"] == a["order"] for c in p["changes"])
def is_being(p): return "abstract" not in p and "thing" not in p["kind"]

def make_roles(F, acts):
    P = {p["id"]: p for p in F["participants"]}; R = {}
    bred = {q["id"] for a in acts if is_breeding(a) for q in a["patients"] if q["role"] == "product"}
    stands = {r["b"] for r in F["relations"] if r["relation"] == "continues" and r["b"] in P and P[r["b"]].get("origin") != "cloned"}
    self_changed = {x for a in acts if a["act"] == "modify" for x in a["agents"] if x in {q["id"] for q in a["patients"]} and x in P and P[x].get("origin") == "natural"}
    for i, p in P.items():
        if not is_being(p): R[i] = "WORK"; continue
        o = p["origin"]
        if "microbe" in p["kind"]: R[i] = "GERM"
        elif i in stands: R[i] = "ORIGINAL"
        elif o == "cloned" or "clone" in p["genetic_status"] and o != "natural": R[i] = "COPY"
        elif o == "selected" or i in bred: R[i] = "BRED"
        elif o in ("engineered", "assembled"): R[i] = "ENGINEERED"
        elif o == "altered" or i in self_changed: R[i] = "CHANGED"
    makers = set(); turned = set()
    for a in acts:
        if a["act"] in ("create", "modify") and a["agency"] == "intentional" and not is_ordinary_birth(a) and any(is_being(P[q["id"]]) and q["id"] not in a["agents"] for q in a["patients"] if q["id"] in P):
            makers |= {x for x in [*a["agents"], *a["instigator"]] if x in P and x not in R and x not in turned and P[x]["collectivity"] != "population"}
        if a["act"] == "modify": turned |= {q["id"] for q in a["patients"] if q["role"] == "affected"} - makers
    makers |= {r["a"] for r in F["relations"] if r["relation"] == "member_of" and r["b"] in makers and P[r["b"]]["collectivity"] == "organisation" and r["a"] in P and r["a"] not in R and nr(P[r["a"]]) == "antagonist"}
    for i in makers: R[i] = "STATE_MAKER" if P[i]["collectivity"] == "organisation" else "SCIENTIST_MAKER" if {"scientist", "clinician"} & set(P[i]["expertise"]) else "FAMILY_MAKER"
    originals = {r["b"] for r in F["relations"] if r["relation"] == "continues"} | {q["id"] for a in acts if a["act"] == "create" and "cloning" in a["technique"] for q in a["patients"] if q["role"] == "source"}
    for i in originals: R.setdefault(i, "ORIGINAL")
    born = {q["id"] for a in acts if a["act"] == "transmit" for q in a["patients"] if q["role"] == "product"}
    for i, p in P.items():
        if i not in R and is_being(p) and (i in born or not {"none", "not_applicable", "not_stated"} & set(p["genetic_status"])): R[i] = "BORN_DIFFERENT"
    for r in F["relations"]:
        a, b = r["a"], r["b"]
        if r["relation"] == "partner_of":
            for x, y in ((a, b), (b, a)):
                if x in P and R.get(y) in BEINGS | {"SCIENTIST_MAKER", "FAMILY_MAKER"}: R.setdefault(x, "LOVER")
        elif r["relation"] in ("genetic_parent_of", "rearing_parent_of") and a in P and R.get(b) in BEINGS: R.setdefault(a, "PARENT")
        elif r["relation"] in ("genetic_sibling_of", "rearing_sibling_of"):
            for x, y in ((a, b), (b, a)):
                if x in P and R.get(y) in BEINGS: R.setdefault(x, "OTHER_KIN")
    for i, p in P.items():
        if i not in R: R[i] = ("STATE_POWER" if p["collectivity"] == "organisation" else "RIVAL" if nr(p) == "antagonist" else "HERO" if nr(p) == "protagonist" else "PEOPLE")
    return P, R
def nr(p):
    v = p.get("narrative_role", "none"); return v if isinstance(v, str) else v[0]["value"]
def find_central(P, R, acts):
    """The made or born being with most part in the actions; protagonists and antagonists first."""
    n = Counter(x for a in acts for x in {*a["agents"], *(q["id"] for q in a["patients"])})
    c = [i for i in P if R[i] in BEINGS]
    return max(c, key=lambda i: (nr(P[i]) in ("protagonist", "antagonist"), n[i], i), default=None)

def translate(F, central=None):
    acts = in_order(F); P, R = make_roles(F, acts); C = central if central in P and is_being(P[central]) else find_central(P, R, acts); out = []; now = dict(R)
    changed_self = {x for a in acts if a["act"] == "modify" for x in a["agents"] if R.get(x) == "CHANGED"}; makers = [i for i in P if R[i].endswith("MAKER")]
    bad = next((i for i in P if nr(P[i]) == "antagonist" and is_being(P[i])), None) if P else None
    dying = {q["id"] for a in acts for q in a["patients"] if has(q, "life", "harm")}
    active = {x for a in acts for x in a["agents"]} | {q["id"] for a in acts for q in a["patients"] if q["role"] != "source" and not (a["act"] == "create" and q["role"] == "product")}
    out += [("ORIGINAL", "dies", "-", None) for i in sorted(R) if R[i] == "ORIGINAL" and i not in dying | active and any(r["relation"] == "continues" and r["b"] == i for r in F["relations"])]
    for a in acts:
        act, S = a["act"], a["success"]; ids = [x for x in a["agents"] if x in P]
        lead = min(ids, key=lambda x: (now[x] == "PEOPLE", ids.index(x)), default=None)
        who = now[lead] if lead else "SCIENTIST_MAKER" if act in ("create", "modify") and a["agents"] == ["not_stated"] and a["agency"] != "none" else "CHANCE"
        failed = S in ("failed", "stopped"); got = []
        things = [q for q in a["patients"] if q["id"] in P and is_being(P[q["id"]])]; to = [q["id"] for q in things if q["role"] == "addressee"]
        body = [q for q in things if q["role"] not in ("addressee", "carrier", "topic", "prevented") and not (q["id"] in ids and (len(things) > 1 or act == "care"))]
        gen = a["trait"] not in (["none"], ["not_applicable"])
        if act in ("discover", "reveal", "conceal"):
            topic = [q["id"] for q in a["patients"] if q["role"] == "topic" and q["id"] in P]
            if any(P[t].get("abstract") == "idea" for t in topic) or act == "discover" and failed: continue
            src = [q["id"] for q in things if q["role"] == "source"] + [t for t in topic if is_being(P[t]) ]
            near = [x for x in [*(ids if act == "discover" else to), *ids] if now[x] in BEINGS]
            about = src[0] if src else near[0] if near else C if gen else (bad if bad and bad not in ids or act == "conceal" else C) or C
            if about is None: continue
            k = "origin" if gen else "secret"; T_ = now[about]
            if act == "conceal": got.append((who, "hides_" + k, T_))
            elif act == "discover": got.append((who, "learns_" + k, T_))
            else:
                hearers = [x for x in to if x != about] if about not in to else []
                got += [(now[x], "learns_" + k, T_) for x in hearers[:1]] or [(who, "reveals", T_)]
        elif act == "argue":
            if a["stance"] == "against" and to and lead: got.append((who, "warns", now[to[0]]))
        elif act == "halt":
            got.append((who, "renounces" if who.endswith("MAKER") else "destroys", "WORK"))
        elif act == "create":
            if failed: continue
            prod = [] if is_ordinary_birth(a) else [q["id"] for q in body if q["role"] == "product"]; src = [q["id"] for q in things if q["role"] == "source" and now[q["id"]] == "ORIGINAL"]
            if src and prod and now[prod[0]] == "COPY": got.append((who, "copies", "ORIGINAL"))
            elif prod: got.append((who, "breeds" if is_breeding(a) else "makes", now[prod[0]]))
        elif act == "modify":
            for q in [q for q in things if q["role"] == "affected"]:
                i = q["id"]
                if failed or i in ids and i not in changed_self: continue
                if i in ids: now[i] = "CHANGED"; got += [("SCIENTIST_MAKER", "alters", "CHANGED")] + ([("CHANGED", "transforms", "-")] if is_turned(a, q, P[i]) else []); continue
                if has(q, "life", "harm") and who != "GERM": got.append((who, "kills", now[i])); continue
                if not now[i].endswith("MAKER") and now[i] not in MADE: now[i] = "CHANGED"
                if who == "GERM": got += [("GERM", "infects", now[i])] + ([("CHANGED", "transforms", "-")] if now[i] == "CHANGED" and is_turned(a, q, P[i]) else [])
                elif now[i] == "CHANGED": got += [(who, "alters", "CHANGED")] + ([("CHANGED", "transforms", "-")] if is_turned(a, q, P[i]) else [])
        elif act == "free":
            freed = [q for q in body if has(q, "liberty", "benefit")] or [q for q in body if not has(q, "life", "harm") and not has(q, "body", "harm")]
            if lead and [q["id"] for q in things if q["id"] in ids and has(q, "liberty", "benefit")] and not freed or len(ids) == 1 and not freed and who in BEINGS: got.append((who, "escapes", "-"))
            for q in freed: got.append((now[q["id"]], "escapes", "-") if q["id"] in ids or not lead else (who, "frees", now[q["id"]]))
            if "biologic" in a["technique"]: got += [("GERM", "infects", now[q["id"]]) for q in body if has(q, "life", "harm") or has(q, "body", "harm")]
        elif act == "accept":
            pair = [x for x in dict.fromkeys([*ids, *(q["id"] for q in things)])]
            pair.sort(key=lambda x: now[x] in BEINGS)
            if len(pair) > 1 and not failed: got.append((now[pair[0]], "loves", now[pair[1]]))
        else:
            for q in body:
                i = q["id"]; p = now[i]; dead = has(q, "life", "harm"); e = None
                if act == "damage":
                    if "biologic" in a["technique"] and not failed: e = ("GERM", "infects", p)
                    elif failed: e = (who, "hunts", p)
                    else: e = (who, "infects" if who == "GERM" else "kills" if dead else "attacks", p)
                elif act == "care" and not failed: e = (who, "heals" if gen or has(q, "body", "benefit") else "saves", p)
                elif act == "prevent" and not failed: e = (who, "bars_birth", p)
                elif act == "use": e = (who, "commands" if {"labour", "weapon", "serve"} & set(a["purpose"]) else "experiments_on", p) if not failed else None
                elif act == "confine": e = (who, "confines", p) if not failed else (who, "hunts", p)
                elif act == "raise" and not failed: got.append((who, "loves", p)); e = (who, "commands", p) if has(q, "liberty", "harm") else None
                elif act == "reject" and not failed: e = (who, "abandons", p)
                elif act == "rule" and not failed: e = (who, "condemns" if any(o["valence"] == "harm" for o in q["outcomes"]) else "recognises", p)
                elif act == "substitute" and not failed: e = (who, "betrays", p)
                if e: got.append(e)
                if dead and act != "damage" and not failed: got.append((p, "dies", "-"))
        if "ban" in a["defies"] and act in ("transmit", "create", "accept") and lead and who in MADE | {"PARENT", "LOVER", "OTHER_KIN", "BORN_DIFFERENT"} and makers: got.append((who, "disobeys", now[makers[0]]))
        out += [(*e, a["order"]) for e in dict.fromkeys(got) if e[1] in TERMS]
    clean = [e for k, e in enumerate(out) if k == 0 or e[:3] != out[k - 1][:3]]
    fates = [s["fate"] for s in P[C].get("story_end", [])] if C else []
    x = [e[:3] for e in clean]
    return x, FATE[fates[-1]] if fates else ending(x), P[C]["name"] if C else "none", [e[3] for e in clean]

def fits(x): return {n for n, p in PROFILES.items() if judge(x, p)[0] == "fits"}
def compare(ref):
    G = {i: translate(json.loads((ROOT / i / "facts.json").read_text(encoding="utf-8"))) for i in ref}
    show = lambda x: " | ".join(" ".join(e) for e in x); a = b = both = same = 0; per = Counter()
    for i, s in ref.items():
        p, f = fits(fine(s)), fits(G[i][0]); a += len(p); b += len(f); both += len(p & f); same += p == f
        for n in p | f: per[n, "both" if n in p & f else "lost" if n in p else "new"] += 1
        if p != f: print(f"\n## {i} {s['title']} | both {sorted(p & f)} | LOST {[(n, judge(G[i][0], PROFILES[n])[2]) for n in sorted(p - f)]} | NEW {sorted(f - p)}\n PILOT {show(fine(s))}\n FACTS {show(G[i][0])}")
    print("\nevents per work", st.mean(len(g[0]) for g in G.values()))
    for n in PROFILES: print(f"{n}: both {per[n, 'both']}, lost {per[n, 'lost']}, new {per[n, 'new']}")
    print(f"TOTAL reference {a}, facts {b}, both {both}; works with exactly the same plots {same} of {len(ref)}")
    E = [(ending(fine(s), {k for k, e in enumerate(s["events"]) if e["tried"]}), G[i][1]) for i, s in ref.items()]
    print("endings same", sum(p == q for p, q in E), "| reference open", sum(p == "open" for p, _ in E), "| facts open", sum(q == "open" for _, q in E))

if __name__ == "__main__":
    from common import read
    pilot = read("c1", "c2", "c3", "c4", "c5")
    pilot["tt4578118"] = json.loads((HERE / "round1" / "c3" / "tt4578118.json").read_text(encoding="utf-8"))  # as align.py: its first coding
    compare(read("t1", "t2") if sys.argv[1:] == ["test"] else pilot)
