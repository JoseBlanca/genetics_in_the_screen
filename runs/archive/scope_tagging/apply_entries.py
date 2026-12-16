"""Write the reconciled scope into each entry; set evaluation to not_evaluated where the title is not rated."""
import json, sys
sys.path.insert(0, "scripts")
from update_entry import update_entry, UpdateError

ok = fail = unrated = 0
for o in json.load(open("agents/scope_tagging/final_entries.json")):
    scope = {"groups": o["groups"], "prominence": o["prominence"], "nature_nurture": o["nature_nurture"],
             "rationale": o["rationale"], "origin": "ai", "reviewed": "no"}
    rated = ("genetics" in o["groups"] and o["prominence"] == "plot_theme") or "eugenics" in o["groups"]
    patch = {"scope": scope}
    if not rated:
        patch.update({"evaluation.overall_portrayal": "not_evaluated", "evaluation.intervention_outcome": "not_evaluated",
                      "evaluation.practitioners": "not_evaluated"})
        unrated += 1
    try:
        update_entry(o["id"], patch); ok += 1
    except (UpdateError, Exception) as e:
        fail += 1; print("FAIL", o["id"], o["title"], e)
print("applied", ok, "failed", fail, "set not_evaluated", unrated)
