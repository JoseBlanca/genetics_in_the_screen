"""Scratch: from candidates.json, the places per work (places.json, the list check_verdicts.py and
apply.py hold the verdicts to), input/<id>/ (copies of the four stored coding files), plan.json
(batches) and rendered/revise/<agent>.md. Run after candidates.py.
Run: uv run runs/codification/revision_1222/prepare.py [--cap N]"""
import argparse, json, re, shutil
from pathlib import Path
H = Path(__file__).parent; R = H.parents[2]
ap = argparse.ArgumentParser(); ap.add_argument("--cap", type=int, default=70); a = ap.parse_args()
W = json.load(open(H/"candidates.json"))
places = {}
for i, w in W.items():
    c = w["candidates"]; J = None
    if (R/"works/codings"/i/"judgements.json").exists(): J = json.load(open(R/"works/codings"/i/"judgements.json"))
    p = []
    for e in c.get("AC", []): p.append({"rule": "AC", "where": f"entry {e['entry']}", "note": f"{e['code']} \"{e['conflict']}\" unit {e['unit']}, borne_out {e['borne_out']}"})
    for e in c.get("POR", []): p.append({"rule": "POR", "where": f"unit {e['unit']}", "note": "mixed"})
    for e in c.get("WRN", []): p.append({"rule": "WRN", "where": f"entry {e['entry']}", "note": f"{e['warning']} unit {e['unit']}" + (f"; FLAG: cites acts judged endorsed {e['cites_endorsed_acts']}" if e["cites_endorsed_acts"] else "")})
    for e in c.get("CAR", []):
        k = int(re.match(r"judgements\[(\d+)\]", e).group(1)); j = J["judgements"][k]
        p.append({"rule": "CAR", "where": f"judgement {k}", "note": f"{j['element']} {j['ref']} unit {j['unit']}: stored `{j['value']}` ({j['source']}, minimum_set {j['minimum_set']}) from {[x['code'] + ' ' + repr(x['conflict']) for x in j['entries']]}"})
    for e in c.get("ORI", []): p.append({"rule": "ORI", "where": f"action {e['action']}", "note": f"{e['act']}, trait {e['trait']}, made patients {e['made_patients']}"})
    if p: places[i] = p
(H/"places.json").write_text(json.dumps(places, ensure_ascii=False, indent=1) + "\n")
inp = H/"input"; inp.mkdir(exist_ok=True)
for i in places:
    (inp/i).mkdir(exist_ok=True)
    for s in ("facts", "conflicts", "judgements", "warnings"):
        f = R/"works/codings"/i/f"{s}.json"
        if f.exists(): shutil.copy(f, inp/i/f"{s}.json")
# balance: a reading cost per work, the places, and the size of the facts
wt = {i: 6 + len(p) + W[i]["n_actions"] // 15 for i, p in places.items()}
n = -(-sum(wt.values()) // a.cap); bins = [[] for _ in range(n)]
for i in sorted(wt, key=lambda i: (-wt[i], i)): min(bins, key=lambda b: (sum(wt[j] for j in b), len(b))).append(i)
plan = {f"rev-{k:02d}": sorted(b) for k, b in enumerate(bins, 1)}
(H/"plan.json").write_text(json.dumps(plan, indent=1) + "\n")
T = (H/"prompt.md").read_text(); out = H/"rendered/revise"; out.mkdir(parents=True, exist_ok=True)
for name, ids in plan.items():
    lines = []
    for i in ids:
        files = ", ".join(f"`runs/codification/revision_1222/input/{i}/{f.name}`" for f in sorted((inp/i).iterdir()))
        pl = "\n".join(f"    - {x['rule']} {x['where']}: {x['note']}" for x in places[i])
        lines.append(f"- {i} {W[i]['title']}: {files}, `works/dossiers/{i}.md`, `works/dossiers/{i}.enrichment.md`\n  places:\n{pl}")
    (out/f"{name}.md").write_text(T.replace("{AGENT}", name).replace("{N}", str(len(ids))).replace("{WORKS}", "\n".join(lines)).replace("{OUTDIR}", f"runs/codification/revision_1222/{name}"))
print(len(places), "works with places;", sum(map(len, places.values())), "places;", len(plan), "batches")
print({k: (len(v), sum(wt[i] for i in v)) for k, v in plan.items()})
