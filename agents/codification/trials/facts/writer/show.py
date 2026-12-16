import json, sys
d = json.load(open(sys.argv[1]))
L = lambda x: ",".join(map(str, x)) if isinstance(x, list) else str(x)
for p in d["participants"]:
    if "abstract" in p:
        print("P", p["id"], p.get("name"), p["abstract"], p.get("claim",""), p.get("polarity",""), p.get("borne_out",""))
    else:
        print("P", p["id"], p.get("name"), L(p.get("kind")), p.get("collectivity"), "origin", p.get("origin"), "gs", L(p.get("genetic_status")), p.get("variant_origin"), "exp", L(p.get("expertise")), p.get("narrative_role"), "ch", [ (c.get("trait"), c.get("value"), c.get("after")) for c in p.get("changes", [])])
for a in d["actions"]:
    pts = "; ".join(f'{x["id"]}({x["role"]},{x.get("consent")};' + " ".join(f'{o["domain"]}:{o["valence"]}' for o in x.get("outcomes", [])) + ")" for x in a["patients"])
    print(a["order"], a.get("unit",""), L(a["agents"]), a.get("agency"), a["act"], "{"+L(a.get("technique"))+"; "+L(a.get("trait"))+"}", "byH", a.get("by_heredity"), "->", pts, "|", L(a.get("purpose")), "|", L(a.get("motive")), "|", a.get("success"), "| inst", L(a.get("instigator")), "| cb", L(a.get("caused_by")), "| bs", a.get("backstory"))
    print("     ev:", str(a.get("evidence"))[:220])
print("REL", [(r["a"], r["relation"], r["b"]) for r in d["relations"]])
print("CTX", json.dumps(d["context"]))
print("CB", d.get("coding_basis"), "DOUBTS", json.dumps(d.get("doubts"))[:1500])
