"""Scratch: apply the revisers' verdicts (rev-*/verdicts.json) to copies of the input codings, in
merged/<id>/ (only works with a verdict other than keep), with merged/<id>/revision.json listing every
change; then validate: facts validator, warnings checker, and the derivation (judgements against
conflicts). Nothing in works/codings changes here.
Run: uv run runs/codification/revision_1222/apply.py [--overrides FILE]
--overrides: a JSON list of verdict items (same shape) that replace the revisers' for the same place
(the session's or the consistency reviser's rulings)."""
import argparse, copy, json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; R = H.parents[2]
sys.path.insert(0, str(R/"code")); sys.path.insert(0, str(R/"code/codification"))
import validate_coding as vc, warning_coding as WC
import derive_common as C, derive_portrayal as D
ap = argparse.ArgumentParser(); ap.add_argument("--overrides", type=Path); a = ap.parse_args()
PLACES = json.load(open(H/"places.json")); PLAN = json.load(open(H/"plan.json"))
V = {}
for folder in sorted(H.glob("rev-*")):
    for v in json.load(open(folder/"verdicts.json")):
        V[(v["imdb_id"], v["rule"], v["where"])] = v | {"by": folder.name}
if a.overrides:
    for v in json.load(open(a.overrides)):
        k = (v["imdb_id"], v["rule"], v["where"]); assert k in V, k
        V[k] = v | {"by": v.get("by", "session")}
missing = [(i, p["rule"], p["where"]) for i in PLACES for p in PLACES[i] if (i, p["rule"], p["where"]) not in V]
if missing: print(len(missing), "places without a verdict (their batches not in yet?)")
def load(i, s):
    f = H/"input"/i/f"{s}.json"
    return json.load(open(f)) if f.exists() else None
changed = sorted({k[0] for k, v in V.items() if v["verdict"] != "keep"})
errors = 0; summary = {}
for i in changed:
    files = {s: load(i, s) for s in ("facts", "conflicts", "judgements", "warnings")}
    new = copy.deepcopy(files); log = []
    mine = [v for k, v in V.items() if k[0] == i and v["verdict"] != "keep"]
    drop = {"conflicts": set(), "warnings": set(), "judgements": set()}
    for v in mine:
        r, (kind, ref), d = v["rule"], v["where"].split(" ", 1), v["verdict"]
        rec = {"rule": r, "where": v["where"], "verdict": d, "by": v["by"], "reason": v["reason"]}
        if r == "AC":
            e = files["conflicts"]["entries"][int(ref)]; drop["conflicts"].add(int(ref)); rec["before"] = f"{e['code']} {e['conflict']!r}"
        elif r == "WRN":
            e = files["warnings"]["entries"][int(ref)]; drop["warnings"].add(int(ref)); rec["before"] = f"{e['warning']} {e['sentence']!r}"
        elif r == "POR":
            [p] = [p for p in new["judgements"]["portrayal"] if p["unit"] == ref]
            rec["before"] = {"value": p["value"], "reason": p["reason"]}; p["value"], p["reason"] = v["to"], v["new_reason"]
            rec["after"] = {"value": p["value"], "reason": p["reason"]}
        elif r == "CAR":
            k = int(ref); j = new["judgements"]["judgements"][k]; rec["before"] = copy.deepcopy(j)
            if d == "drop":
                assert j["minimum_set"] == "no", (i, k); drop["judgements"].add(k)
            else:
                j.update(value=v["to"], source="judged", entries=[], carried_value="not_applicable", clash="no",
                         reason=v["reason"], evidence={"actions": v["evidence_actions"], "relations": [], "dossier": []})
                rec["after"] = copy.deepcopy(j)
        elif r == "ORI":
            [act] = [x for x in new["facts"]["actions"] if x["order"] == int(ref)]
            rec["before"], act["trait"] = act["trait"], v["to"]; rec["after"] = act["trait"]
        log.append(rec)
    new["conflicts"]["entries"] = [e for k, e in enumerate(new["conflicts"]["entries"]) if k not in drop["conflicts"]]
    new["judgements"]["judgements"] = [e for k, e in enumerate(new["judgements"]["judgements"]) if k not in drop["judgements"]]
    if new["warnings"] is not None:
        new["warnings"]["entries"] = [e for k, e in enumerate(new["warnings"]["entries"]) if k not in drop["warnings"]]
        if not new["warnings"]["entries"] and files["warnings"]["entries"]:
            new["warnings"]["none_reason"] = "The only genetic harms are ones the work presents as a rescue (W6b): " + "; ".join(v["reason"] for v in mine if v["rule"] == "WRN")
            log.append({"rule": "WRN", "where": "none_reason", "after": new["warnings"]["none_reason"], "by": "apply.py"})
    out = H/"merged"/i; out.mkdir(parents=True, exist_ok=True)
    for s, data in new.items():
        if data is not None and data != files[s]: (out/f"{s}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    (out/"revision.json").write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n")
    errs = []
    rep = vc.Report(out/"facts.json"); vc.validate_facts(new["facts"], rep, i); errs += rep.errors
    if new["warnings"] is not None:
        errs += list(WC.check_coding(new["warnings"], WC.read_facts(H/"input"/i/"facts.json")))
    if new["judgements"] is not None:
        _, rep = D.derive(new["judgements"], i, C.Facts(new["facts"]), C.Conflicts(new["conflicts"])); errs += rep.as_dict()["errors"]
    for e in errs: print(i, "ERROR", e.splitlines()[0])
    errors += len(errs)
    for rec in log: summary[(rec["rule"], rec.get("verdict", "none_reason"))] = summary.get((rec["rule"], rec.get("verdict", "none_reason")), 0) + 1
print(len(changed), "works changed;", errors, "errors; changes", dict(sorted(summary.items())))
sys.exit(1 if errors else 0)
