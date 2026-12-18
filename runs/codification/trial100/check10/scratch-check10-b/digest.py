import json, sys
facts, conf, judg, der, tags = sys.argv[1:6]
sect = sys.argv[6] if len(sys.argv) > 6 else "all"
f = json.load(open(facts)); c = json.load(open(conf)); j = json.load(open(judg))
d = json.load(open(der)); t = json.load(open(tags))
names = {p["id"]: p["name"] for p in f["participants"]}
def nm(x): return f"{x}={names.get(x, x)}" if isinstance(x, str) else str(x)
acts = {a["order"]: a for a in f["actions"]}
def short(s, n=160): s = str(s); return s if len(s) <= n else s[:n] + "…"
if sect in ("all", "facts"):
    print("UNITS", f.get("units"))
    print("CENTRAL", f.get("central_conflict"))
    for p in f["participants"]:
        print("P", p["id"], p["name"], p.get("narrative_role"), p.get("expertise"), p.get("kind"), p.get("origin"), p.get("units"))
    for a in f["actions"]:
        pats = [(x["id"], x.get("role")) for x in a["patients"]]
        print("A", a["order"], a.get("unit"), a["act"], a["agents"], pats, a.get("technique"), "|", short(a["evidence"], 200))
if sect in ("all", "conf"):
    for e in c["entries"]:
        print("E", e["code"], "|", e["conflict"], "|", e.get("unit"), e["centrality"], "| ans", e["answer"], "| borne", e["borne_out"], "| viol", e["violator"], "| vict", e["victims"], "| out", e["other"].get("outcome"), e["other"].get("outcomes"))
        for p in e["poles"]: print("   pole", p["value"], "|", p["at_stake"], "|", p["bearers"])
    print("CDOUBTS"); [print(" -", short(x, 400)) for x in c.get("doubts", [])]
    for k in ("adjudication", "revision", "recheck"):
        if k in c: print(k.upper(), short(json.dumps(c[k]), 3000))
if sect in ("all", "judg"):
    for x in j["judgements"]:
        r = x["ref"]; lab = nm(r) if x["element"] == "participant" else (f"act{r}:{acts[r]['act']}" if isinstance(r, int) and r in acts else r)
        print("J", x.get("unit"), x["element"], lab, x["value"], x["source"], "clash" if x["clash"] == "yes" else "", "|", short(x["reason"], 250))
    for x in j["directions"]:
        r = x["ref"]; print("D", x.get("unit"), nm(r) if isinstance(r, str) else r, x["direction"], "|", short(x["reason"], 150))
    for x in j["fates"]: print("F", x.get("unit"), nm(x["participant"]), x["ending_action"], x["fate_earned"], x["fate_just"])
    for x in j["changes"]: print("C", json.dumps(x)[:300])
    for x in j["scientists"]:
        print("S", x.get("unit"), nm(x["participant"]), x["expertise"], x["weighs_people_first"], x["turn_after"], "|", x["description"])
    print("IO", j["intervention_outcome"])
    for x in j["portrayal"]: print("PORT", x)
    print("JDOUBTS"); [print(" -", x) for x in j["doubts"]]
    print("ADJ"); [print(" -", short(json.dumps(x), 600)) for x in j.get("adjudication", [])]
if sect in ("all", "der"):
    print("DERIVED", json.dumps(d, indent=0)[:8000])
if sect in ("all", "tags"):
    for k, v in t.items():
        if k == "tags":
            print("TAGS_YES", [tg for tg, val in v.items() if val == "yes"])
        else: print("T", k, short(json.dumps(v), 2500))
