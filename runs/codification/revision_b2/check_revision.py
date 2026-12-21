"""Scratch: check a reviser's folder: the facts validator, and a diff against input/ that allows only
what the five rules touch, each change with its `revision` record.
Run: uv run runs/codification/revision_b2/check_revision.py DIR [DIR ...]"""
import json, sys
from pathlib import Path
H = Path(__file__).parent; R = H.parents[2]; sys.path.insert(0, str(R/"code"))
import validate_coding as vc
P_OK = {"origin": {5}, "changes": {5}, "evidence": {2, 5, 6, 7}, "expertise": {2}, "knows_origin": {5}, "variant_origin": {5}, "units": {7}, "narrative_role": {7}}
A_OK = {"agents": {7}, "defies": {8}, "trait": {6, 9}, "act": {5}, "expression": {5}, "technique": {5, 6}, "patients": {5, 6, 8}, "purpose": {6, 8}, "caused_by": {6, 8}, "evidence": {8}, "evidence_extra": {5, 6, 7, 8, 9}, "instigator": {7}, "motive": {8}, "success": {6, 8}}
plan = json.load(open(H/"plan.json")); total = 0
def check(folder):
    errs = []; n = {}
    for i in plan[folder.name]:
        f = folder/f"{i}.facts.json"
        if not f.exists(): errs.append(f"{i}: file missing"); continue
        new, old = json.load(open(f)), json.load(open(H/"input"/f"{i}.facts.json"))
        rep = vc.Report(f); vc.validate_facts(new, rep, i); errs += [f"{i}: {e}" for e in rep.errors]
        if "revision" not in new: errs.append(f"{i}: no revision list"); continue
        rec = {(r["where"], r["field"]): r["rule"] for r in new["revision"]}
        for r in new["revision"]: n[r["rule"]] = n.get(r["rule"], 0) + 1
        used = set()
        def need(where, field, ok):
            if ok is None: errs.append(f"{i} {where}: {field} changed, which no rule allows"); return
            rule = rec.get((where, field))
            if rule is None: errs.append(f"{i} {where}: {field} changed without a revision record"); return
            used.add((where, field))
            if ok and rule not in ok: errs.append(f"{i} {where}: {field} changed under rule {rule}; only {sorted(ok)} touch it")
        for k in set(new) | set(old):
            if k not in ("participants", "actions", "relations", "revision", "doubts") and new.get(k) != old.get(k): errs.append(f"{i}: {k} changed")
        np, op = {p["id"]: p for p in new["participants"]}, {p["id"]: p for p in old["participants"]}
        na, oa = {a["order"]: a for a in new["actions"]}, {a["order"]: a for a in old["actions"]}
        errs += [f"{i}: participant {p} removed" for p in op.keys() - np.keys()] + [f"{i}: action {a} removed" for a in oa.keys() - na.keys()]
        for p in np.keys() - op.keys(): need(f"participant {p}", "added", set())
        for a in sorted(na.keys() - oa.keys()):
            need(f"action {a}", "added", {6, 8})
            if a <= max(oa): errs.append(f"{i}: new action {a} is not after the highest number {max(oa)}")
            if na[a].get("placed_after") not in {0, *oa}: errs.append(f"{i}: new action {a}: placed_after must be 0 or an existing order")
        for p in op.keys() & np.keys():
            for k in set(op[p]) | set(np[p]):
                if op[p].get(k) != np[p].get(k): need(f"participant {p}", k, P_OK.get(k))
        for a in oa.keys() & na.keys():
            for k in set(oa[a]) | set(na[a]):
                if oa[a].get(k) != na[a].get(k): need(f"action {a}", k, A_OK.get(k))
        key = lambda r: json.dumps(r, sort_keys=True)
        olds = {key(r) for r in old["relations"]}; news = {key(r) for r in new["relations"]}
        if olds - news: errs.append(f"{i}: a relation was changed or removed")
        for r in new["relations"]:
            if key(r) not in olds: need(f"relation {r['a']}-{r['b']}", "added", set())
        errs += [f"{i}: revision record {w} {f_} matches no change" for w, f_ in rec.keys() - used]
    return errs, n
if __name__ == "__main__":
    for d in sys.argv[1:]:
        errs, n = check(Path(d).resolve()); total += len(errs)
        for e in errs: print(e)
        print(f"{Path(d).name}: {len(plan[Path(d).resolve().name])} works, {len(errs)} errors; records by rule {dict(sorted(n.items(), key=str))}")
    sys.exit(1 if total else 0)
