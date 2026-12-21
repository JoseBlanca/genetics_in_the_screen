"""Scratch: curator, 2026-12-20: only altered genetics counts as `altered`; implants, surgery and changes of
size or speed of growth do not. Puts six participants' origin back, in works/codings."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R/"code/codification")); H = Path(__file__).parent
import derive_common as C, derive_portrayal as D
CASES = {"tt0204993": ["RD"], "tt6045840": ["KH"], "tt0088083": ["BO"], "tt0059914": ["VI"], "tt1307824": ["QE", "AM"], "tt0517642": ["LY"]}
for i, ids in CASES.items():
    d = R/"works/codings"/i; p = d/"facts.json"; raw = p.read_text(); f = json.loads(raw); old = json.load(open(H/"input"/f"{i}.facts.json"))
    ind = len(re.match(r"\{\n( *)", raw)[1]); asc = raw.isascii()
    for x in f["participants"]:
        if x["id"] not in ids: continue
        o = next(q for q in old["participants"] if q["id"] == x["id"])
        print(i, x["id"], x["name"][:50], x["origin"], [c for c in x["changes"] if c["trait"] == "origin"], "→", o["origin"])
        x["origin"] = o["origin"]; x["changes"] = [c for c in x["changes"] if c["trait"] != "origin"] + [c for c in o["changes"] if c["trait"] == "origin"]
        f["revision"] = [r for r in f["revision"] if not (r["where"] == f"participant {x['id']}" and r["rule"] == 5 and r["field"] in ("origin", "changes"))]
    p.write_text(json.dumps(f, ensure_ascii=asc, indent=ind) + ("\n" if raw.endswith("\n") else ""))
    der, rep = D.derive(C.load_json(d/"judgements.json"), i, C.Facts(C.load_json(p)), C.Conflicts(C.load_json(d/"conflicts.json")))
    assert not rep.as_dict()["errors"]
    if der != json.load(open(d/"derived.json")): print("  derived moves"); (d/"derived.json").write_text(json.dumps(der, indent=1) + "\n")
