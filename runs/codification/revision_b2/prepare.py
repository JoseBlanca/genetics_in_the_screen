"""Scratch: input/<id>.facts.json (stored facts without the nine moved slots and their changes),
plan.json (batches) and rendered/<batch>.md. Run after candidates.py."""
import json
from pathlib import Path
H = Path(__file__).parent; R = H.parents[2]
MOVED = {"attitude_to_own_work", "life_outside_work", "method", "manner", "practical_sense", "warmth", "fixation", "mental_state", "trait_basis"}
CAP = 130
NOTES = {"tt20565150": "data check: FT (Federico Trujano) has `expertise` `clinician`, `authority`, and a later coder found no support for it. Check the dossier, enrichment and episode dossiers; correct `expertise` if nothing supports it (record as rule 2)."}
W = json.load(open(H/"candidates.json")); (H/"input").mkdir(exist_ok=True); (H/"rendered").mkdir(exist_ok=True)
dropped = 0
for i in W:
    F = json.load(open(R/"works/codings"/i/"facts.json"))
    for p in F["participants"]:
        for k in MOVED: p.pop(k, None)
        if "changes" in p:
            keep = [c for c in p["changes"] if c["trait"] not in MOVED]; dropped += len(p["changes"]) - len(keep); p["changes"] = keep
    (H/"input"/f"{i}.facts.json").write_text(json.dumps(F, ensure_ascii=False, indent=1) + "\n")
print("changes of moved traits dropped:", dropped)
# greedy balance by weight: actions plus a fixed reading cost per work
w = {i: x["n_actions"] + 8 for i, x in W.items()}
n = -(-sum(w.values()) // CAP); bins = [[] for _ in range(n)]
for i in sorted(w, key=lambda i: (-w[i], i)): min(bins, key=lambda b: (sum(w[j] for j in b), len(b))).append(i)
plan = {f"rev_b{k:02d}": sorted(b) for k, b in enumerate(bins, 1)}
json.dump(plan, open(H/"plan.json", "w"), indent=1)
T = (H/"prompt.md").read_text()
for name, ids in plan.items():
    lines = []
    for i in ids:
        c = W[i]["candidates"]
        lines.append(f"- {i} {W[i]['title']}: `runs/codification/revision_b2/input/{i}.facts.json`, `works/dossiers/{i}.md`, `works/dossiers/{i}.enrichment.md`\n  places a script found: {json.dumps(c, ensure_ascii=False) if c else 'none'}" + (f"\n  {NOTES[i]}" if i in NOTES else ""))
    (H/"rendered"/f"{name}.md").write_text(T.replace("{AGENT}", name).replace("{N}", str(len(ids))).replace("{WORKS}", "\n".join(lines)).replace("{OUTDIR}", f"runs/codification/revision_b2/{name}"))
print({k: (len(v), sum(W[i]["n_actions"] for i in v)) for k, v in plan.items()})
