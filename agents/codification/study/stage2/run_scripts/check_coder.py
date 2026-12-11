import json, sys, re
from pathlib import Path
d = Path(sys.argv[1]); plan = json.loads(Path(sys.argv[2]).read_text())
works = plan["coders"][d.name]
probs = []
for w in works:
    for suf in ("facts", "judgements"):
        f = d / f"{w}.{suf}.json"
        if not f.exists(): probs.append(f"missing {f.name}"); continue
        t = f.read_text()
        try: j = json.loads(t)
        except Exception as e: probs.append(f"parse {f.name}: {e}"); continue
        if re.search(r":\s*null\b", t): probs.append(f"null in {f.name}")
        if suf == "judgements":
            if not j.get("central_conflict"): probs.append(f"{w}: no central_conflict")
            ar = j.get("analyst_reading")
            if not (isinstance(ar, dict) and ar.get("value")): probs.append(f"{w}: analyst_reading {ar!r}")
            for x in j.get("judgements", []):
                if x.get("direction") not in (1, -1, 0) or not x.get("direction_reason"):
                    probs.append(f"{w}: judgement {x.get('element')} {x.get('ref')} direction {x.get('direction')!r}")
            dv = j.get("derived", {})
            print(w, dv.get("overall_portrayal"), "| reading:", (ar or {}).get("value") if isinstance(ar, dict) else ar, "| units:", list((j.get("derived_by_unit") or {}).keys()))
if not (d / "feedback.md").exists(): probs.append("no feedback.md")
print("PROBLEMS:", probs or "none")
