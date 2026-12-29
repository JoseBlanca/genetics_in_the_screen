"""What agree_pilot.py left open, asked after seeing the answers. Run: uv run runs/resistance/private/read_pilot.py"""
import csv
import json
from collections import Counter

from agree_pilot import HERE, JUDGED, PILOT, kappa, read

who = {c["case"]: c for c in json.loads((HERE / "pilot_cases.json").read_text(encoding="utf-8"))}
judged, cut, whole = read("appraisal", "appraisal"), read("cut", "motives"), read("whole", "motives")
print("one answer for 'no side' and 'not shown':")
silent = {"no_side", "not_shown"}
for f in [*JUDGED, "held_against"]:
    def get(i, c, f=f):
        v = judged[i][c][f]
        v = "+".join(sorted(v)) if isinstance(v, list) else v
        return "none" if v in silent | ({"nothing"} if f == "held_against" else set()) else v
    pairs = [(get("c1", c), get("c2", c)) for c in who]
    print(f"  {f:14} same {kappa(pairs)[0]:.2f} kappa {kappa(pairs)[1]:.2f}; a verdict from both {sum('none' not in p and 'not_applicable' not in p for p in pairs)} of 20")
for name, sort in (("scientists", True), ("beings", False)):
    here = [c for c in who if who[c]["stratum"].startswith("scientist") == sort and whole["c1"][c]["resists"] == "yes"]
    print(name, "resist:", len(here), "; motive known to both coders, cut:", [c for c in here if "not_shown" not in {cut[i][c]["main_motive"] for i in cut}], "whole:", [c for c in here if "not_shown" not in {whole[i][c]["main_motive"] for i in whole}])
    print("   wronged or in danger before (cut):", {c: [f"{cut[i][c]['wronged_before']}/{cut[i][c]['in_danger_before']}" for i in ("c1", "c2")] for c in here})
rows = list(csv.DictReader((HERE.parents[2] / "results/why_they_fear_us/v1/inputs/codings/judgements.csv").open(encoding="utf-8")))
acts = {p.stem: json.loads(p.read_text(encoding="utf-8"))["action"] for p in PILOT.glob("passages-*/answers/c*.json")}
print("settled judgements of the same acts:")
for c in sorted(who):
    found = [r["value"] for r in rows if r["imdb_id"] == who[c]["imdb_id"] and r["element"] == "action" and r["ref"] == str(acts[c])]
    print(" ", c, who[c]["name"], acts[c], judged["c1"][c]["act"], judged["c2"][c]["act"], found)
