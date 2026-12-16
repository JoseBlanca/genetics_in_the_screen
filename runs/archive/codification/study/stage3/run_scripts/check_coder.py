"""Check one coder's folder against the plan: files present and parsing, no null, required fields,
unique action orders (stage 3), and the pooling of units (1_foundations.md, Units).

    uv run check_coder.py <coder folder> <plan.json>
"""
import json, sys, re
from collections import Counter
from pathlib import Path
d = Path(sys.argv[1]); plan = json.loads(Path(sys.argv[2]).read_text())
works = plan["coders"][d.name]
probs = []


def pool(values):
    """Each vote positive/negative/mixed/neutral; neutral set aside; mixed votes count on neither side."""
    pos, neg = values.count("positive"), values.count("negative")
    if not pos and not neg:
        return "mixed" if "mixed" in values else "neutral"
    small, large = min(pos, neg), max(pos, neg)
    if small and small * 3 >= pos + neg:
        return "mixed"
    return "positive" if pos > neg else "negative"


for w in works:
    for suf in ("facts", "judgements"):
        f = d / f"{w}.{suf}.json"
        if not f.exists(): probs.append(f"missing {f.name}"); continue
        t = f.read_text()
        try: j = json.loads(t)
        except Exception as e: probs.append(f"parse {f.name}: {e}"); continue
        if re.search(r":\s*null\b", t): probs.append(f"null in {f.name}")
        if suf == "facts":
            dup = [o for o, c in Counter(a.get("order") for a in j.get("actions", [])).items() if c > 1]
            if dup: probs.append(f"{w}: repeated action orders {dup}")
        if suf == "judgements":
            if not j.get("central_conflict"): probs.append(f"{w}: no central_conflict")
            ar = j.get("analyst_reading")
            if not (isinstance(ar, dict) and ar.get("value")): probs.append(f"{w}: analyst_reading {ar!r}")
            for x in j.get("judgements", []):
                if x.get("direction") not in (1, -1, 0) or not x.get("direction_reason"):
                    probs.append(f"{w}: judgement {x.get('element')} {x.get('ref')} direction {x.get('direction')!r}")
            dv = j.get("derived", {})
            units = j.get("derived_by_unit") or {}
            note = ""
            if units:
                # arcs vote one each; the stand-alone episodes are pooled first into one vote
                us = [u for u in units.values() if isinstance(u, dict)]
                if any(u.get("kind") not in ("arc", "episode") for u in us):
                    probs.append(f"{w}: a unit without kind arc/episode")
                arcs = [u.get("overall_portrayal") for u in us if u.get("kind") != "episode"]
                eps = [u.get("overall_portrayal") for u in us if u.get("kind") == "episode"]
                expect = pool(arcs + ([pool(eps)] if eps else []))
                if expect != dv.get("overall_portrayal"):
                    probs.append(f"{w}: pooled units give {expect}, derived says {dv.get('overall_portrayal')}")
                note = f" | {len(arcs)} arcs, {len(eps)} episodes, pooled {expect}"
            print(w, dv.get("overall_portrayal"), "| reading:", (ar or {}).get("value") if isinstance(ar, dict) else ar,
                  "| units:", list(units.keys()), note)
if not (d / "feedback.md").exists(): probs.append("no feedback.md")
print("PROBLEMS:", probs or "none")
