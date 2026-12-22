"""Scratch: the AC places of the targeted revision (../places.json), re-judged against the curator's
restated AC-H1 rule (2026-12-22). Writes places.json (AC only), plan.json and rendered/revise/<agent>.md.
The input files are the revision's (../input/<id>/). Run: uv run runs/codification/revision_1222/ac_rejudge/prepare.py"""
import json
from pathlib import Path

H = Path(__file__).parent
REV = H.parent
CAP = 16  # weight per batch: a reading cost of 6 per work plus 1 per entry (guessed, ~8 batches)
places_all = json.loads((REV / "places.json").read_text())
cand = json.loads((REV / "candidates.json").read_text())
places = {i: [p for p in ps if p["rule"] == "AC"] for i, ps in places_all.items()}
places = {i: ps for i, ps in places.items() if ps}
(H / "places.json").write_text(json.dumps(places, ensure_ascii=False, indent=1) + "\n")
wt = {i: 6 + len(ps) for i, ps in places.items()}
n = -(-sum(wt.values()) // (CAP * 6))
bins: list[list[str]] = [[] for _ in range(n)]
for i in sorted(wt, key=lambda i: (-wt[i], i)):
    min(bins, key=lambda b: (sum(wt[j] for j in b), len(b))).append(i)
plan = {f"acr-{k:02d}": sorted(b) for k, b in enumerate(bins, 1)}
(H / "plan.json").write_text(json.dumps(plan, indent=1) + "\n")
template = (H / "prompt.md").read_text()
out = H / "rendered/revise"
out.mkdir(parents=True, exist_ok=True)
for name, ids in plan.items():
    lines = []
    for i in ids:
        files = ", ".join(f"`runs/codification/revision_1222/input/{i}/{f}.json`" for f in ("conflicts", "facts"))
        pl = "\n".join(f"    - {p['rule']} {p['where']}: {p['note']}" for p in places[i])
        lines.append(f"- {i} {cand[i]['title']}: {files}, `works/dossiers/{i}.md`, `works/dossiers/{i}.enrichment.md`\n  entries:\n{pl}")
    text = (template.replace("{AGENT}", name).replace("{N}", str(len(ids))).replace("{WORKS}", "\n".join(lines))
            .replace("{OUTDIR}", f"runs/codification/revision_1222/ac_rejudge/{name}"))
    (out / f"{name}.md").write_text(text)
print(len(places), "works;", sum(map(len, places.values())), "entries;", len(plan), "batches:",
      {k: len(v) for k, v in plan.items()})
