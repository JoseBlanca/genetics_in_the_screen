"""Check a re-judger's verdicts: every AC place of its works answered once, keep or remove, with a reason.
Run: uv run runs/codification/revision_1222/ac_rejudge/check.py runs/codification/revision_1222/ac_rejudge/acr-NN"""
import json
import sys
from pathlib import Path

H = Path(__file__).parent
folder = Path(sys.argv[1])
plan = json.loads((H / "plan.json").read_text())
places = json.loads((H / "places.json").read_text())
ids = plan[folder.name]
expected = {(i, p["where"]) for i in ids for p in places[i]}
errors = []
try:
    verdicts = json.loads((folder / "verdicts.json").read_text())
except (OSError, json.JSONDecodeError) as err:
    sys.exit(f"cannot read verdicts.json: {err}")
seen = {}
for k, v in enumerate(verdicts):
    key = (v.get("imdb_id"), v.get("where"))
    if key not in expected:
        errors.append(f"item {k}: {key} is not a listed entry")
    if key in seen:
        errors.append(f"item {k}: {key} answered twice")
    seen[key] = v
    if v.get("rule") != "AC" or v.get("verdict") not in ("keep", "remove") or not v.get("reason"):
        errors.append(f"item {k}: needs rule AC, verdict keep or remove, and a reason")
errors += [f"missing: {key}" for key in sorted(expected - set(seen))]
print("\n".join(errors) or "")
print(f"{len(errors)} errors; {len(seen)} of {len(expected)} entries answered; "
      f"{sum(v.get('verdict') == 'remove' for v in seen.values())} removals")
