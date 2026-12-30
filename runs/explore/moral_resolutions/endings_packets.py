"""Blind packets for the check of endings: 16 entries drawn from each of four coded groups (seed 20261230),
shuffled, with the coded answer, remainder and mode hidden. The key is written apart."""
import csv
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
rng = random.Random(20261230)
groups = {"loss": [], "no_loss": [], "compromise": [], "open": []}
for work in csv.DictReader((ROOT / "results/why_they_fear_us/v1/inputs/codings/works.csv").open(encoding="utf-8")):
    entries = json.loads((ROOT / "works/codings" / work["imdb_id"] / "conflicts.json").read_text(encoding="utf-8"))["entries"]
    for n, e in enumerate(entries):
        if not (e["code"].startswith("MT-") or e["code"] == "WK"):
            continue
        a = e["answer"]
        g = {"yes": "loss", "no": "no_loss"}[e["other"]["remainder"]] if a.startswith("pole") else a
        if g in groups:
            groups[g].append((work, n, e, g))
drawn = [x for g in groups for x in rng.sample(groups[g], 16)]
rng.shuffle(drawn)
with (HERE / "endings_key.csv").open("w", encoding="utf-8", newline="") as out:
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["packet", "entry", "code", "coded", "answer"])
    for k, (work, n, e, g) in enumerate(drawn, 1):
        w.writerow([k, f"{work['imdb_id']}#{n}", e["code"], g, e["answer"]])
for k, (work, n, e, _) in enumerate(drawn, 1):
    f = json.loads((ROOT / "works/codings" / work["imdb_id"] / "facts.json").read_text(encoding="utf-8"))
    acts = {a["order"]: a for a in f["actions"]}
    ends = {p["id"]: (p["name"], [s["fate"] for s in p["story_end"]]) for p in f["participants"] if "story_end" in p}
    print(f"\n[{k}] {work['title']} ({work['year']}) {e['code']}: {e['conflict']}")
    for i, p in enumerate(e["poles"], 1):
        print(f" P{i} {p['value']}: {p['at_stake']} <{'; '.join(f'{ends[b][0]}:{ends[b][1]}' for b in p['bearers'] if b in ends)}>")
    orders = sorted(set(e["evidence"]["actions"]) | {a for p in e["poles"] for a in p["acts"]})
    for o in orders[-6:]:
        if o in acts:
            print(f"   {o} {acts[o]['evidence'][:240]}")
    for q in e["evidence"]["dossier"]:
        print(f"   quote: {q[:240]}")
