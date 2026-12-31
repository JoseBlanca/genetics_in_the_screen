"""Check one coder's files against the sheet. Run: uv run runs/therapy/check.py runs/therapy/pilot/coders/<name>"""
import json, re, sys
from pathlib import Path
VALUES = {"positive","negative","mixed","neutral","not_shown","cannot_tell"}; RESULTS = {"helps","harms","both","no_effect","not_told","not_applicable"}
KINDS = ("repair","parts","reproductive","guided","treat","prevent","remedy"); RANK = {"negative": 0, "mixed": 1, "neutral": 1, "positive": 2}
def problems(x, i, known):
    bad = []; t, o, k = x["therapy"], x["other"], x["health_acts"]
    if x.get("imdb_id") != i or not isinstance(x.get("doubts"), list): bad.append("imdb_id or doubts")
    if set(k) != set(KINDS): bad.append(f"health_acts needs exactly the kinds {KINDS}"); return bad
    sorted_acts = [n for v in k.values() for n in v]; ta, oa, both = set(t["acts"]), set(o["acts"]), set(x["acts_in_both"])
    if len(sorted_acts) != len(set(sorted_acts)): bad.append("an act has two kinds")
    if unknown := (set(sorted_acts) | ta | oa | both) - known: bad.append(f"unknown acts {sorted(unknown)}")
    for name, a in (("therapy", t), ("other", o)):
        if a["value"] not in VALUES: bad.append(f"{name} value {a['value']!r}")
        if not a["reason"].strip(): bad.append(f"{name} no reason")
        if a["value"] == "not_shown" and a["acts"]: bad.append(f"{name} not_shown with acts")
    if ta != {n for q in ("repair", "parts", "treat", "prevent") for n in k[q]}: bad.append("therapy acts are not those in repair, parts, treat and prevent")
    if both != ta & oa: bad.append(f"acts_in_both is not the acts in both lists: {sorted(ta & oa)}")
    if extra := (oa & set(sorted_acts)) - ta: bad.append(f"other has acts of a kind that is not judged: {sorted(extra)}")
    v, w, r = t["value"], t["without_unblamed_harm"], t["result"]
    if w not in VALUES: bad.append(f"without_unblamed_harm {w!r}")
    elif (v in RANK) != (w in RANK) or (v not in RANK and v != w): bad.append("without_unblamed_harm must equal not_shown or cannot_tell")
    elif v in RANK and RANK[w] < RANK[v]: bad.append("without_unblamed_harm is worse than the value")
    if r not in RESULTS or (r == "not_applicable") != (v == "not_shown"): bad.append(f"result {r!r} with value {v!r}")
    return bad
if __name__ == "__main__":
    d = Path(sys.argv[1]); bad = []; ids = re.findall(r"^- (tt\d+)", (d/"works.md").read_text(encoding="utf-8"), re.M)
    for i in ids:
        if not (f := d/f"{i}.json").exists(): bad.append(f"{i}: missing"); continue
        facts = json.loads((d.parents[1]/"packets"/i/"facts.json").read_text(encoding="utf-8"))
        try: bad += [f"{i}: {b}" for b in problems(json.loads(f.read_text(encoding="utf-8")), i, {a["order"] for a in facts["actions"]})]
        except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as e: bad.append(f"{i}: not in the sheet's format ({type(e).__name__}: {e})")
    print("\n".join(bad) or f"ok, {len(ids)} works"); sys.exit(bool(bad))
