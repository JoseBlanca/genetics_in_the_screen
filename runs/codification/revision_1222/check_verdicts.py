"""Scratch: check a reviser's verdicts.json against the places of its works (places.json, plan.json):
one valid verdict per place, nothing else.
Run: uv run runs/codification/revision_1222/check_verdicts.py DIR [DIR ...]"""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
PLACES = json.load(open(H/"places.json")); PLAN = json.load(open(H/"plan.json"))
VERDICTS = {"AC": {"keep", "remove"}, "POR": {"keep", "change"}, "WRN": {"keep", "remove"},
            "CAR": {"judge", "drop"}, "ORI": {"keep", "change"}}
PORTRAYAL = {"positive", "negative", "mixed", "neutral"}
JUDGED = {"endorsed", "condemned", "contested", "unmarked"}
TRAITS = {"disease", "intelligence", "ability", "behaviour", "sexuality", "appearance", "sex", "ancestry", "kinship",
          "lifespan", "fertility", "identity", "whole_genome", "origin", "none", "not_stated"}
def text(x): return isinstance(x, str) and x.strip() != ""
def check_item(v, actions):
    e = []; r = v.get("rule"); d = v.get("verdict"); to = v.get("to")
    if d not in VERDICTS.get(r, ()): return [f"verdict {d!r} is not one of {sorted(VERDICTS.get(r, ()))}"]
    if not text(v.get("reason")): e.append("no reason")
    if d in ("keep", "remove", "drop") and to not in ("", None): e.append("`to` must be \"\" for keep, remove and drop")
    if r == "POR" and d == "change":
        if to not in PORTRAYAL: e.append(f"`to` {to!r} is not a portrayal value")
        if to == "mixed": e.append("a change cannot be to mixed")
        if not text(v.get("new_reason")): e.append("a POR change needs `new_reason`")
    if r == "CAR" and d == "judge":
        if to not in JUDGED: e.append(f"`to` {to!r} is not one of {sorted(JUDGED)}")
        ev = v.get("evidence_actions")
        if not isinstance(ev, list) or not ev or any(x not in actions for x in ev): e.append(f"`evidence_actions` must list existing action orders, got {ev!r}")
    if r == "ORI" and d == "change":
        if not isinstance(to, list) or not to or any(t not in TRAITS for t in to): e.append(f"`to` must be a list of trait values, got {to!r}")
        elif "origin" not in to: e.append("an ORI change must include `origin`")
    return e
def check(folder):
    errs = []; f = folder/"verdicts.json"
    if not f.exists(): return ["verdicts.json missing"], {}
    try: V = json.load(open(f))
    except json.JSONDecodeError as x: return [f"invalid JSON: {x}"], {}
    if not isinstance(V, list): return ["verdicts.json must be a list"], {}
    want = {(i, p["rule"], p["where"]) for i in PLAN[folder.name] for p in PLACES[i]}
    seen = {}; n = {}
    for k, v in enumerate(V):
        key = (v.get("imdb_id"), v.get("rule"), v.get("where"))
        if key not in want: errs.append(f"item {k} {key}: not a listed place"); continue
        if key in seen: errs.append(f"item {k} {key}: second verdict for the place (first is item {seen[key]})"); continue
        seen[key] = k
        actions = {a["order"] for a in json.load(open(H/"input"/key[0]/"facts.json"))["actions"]}
        errs += [f"item {k} {key}: {x}" for x in check_item(v, actions)]
        if v.get("verdict") not in ("keep", None): n[key[1]] = n.get(key[1], 0) + 1
    errs += [f"no verdict for {k}" for k in sorted(want - seen.keys())]
    return errs, n
if __name__ == "__main__":
    total = 0
    for d in sys.argv[1:]:
        folder = Path(d).resolve(); errs, n = check(folder); total += len(errs)
        for e in errs: print(e)
        print(f"{folder.name}: {len(PLAN[folder.name])} works, {len(errs)} errors; non-keep verdicts by rule {n}")
    sys.exit(1 if total else 0)
