"""Packets for the blind subtype reading: the entries of one tension without answer, remainder or notes.
Run: uv run runs/explore/moral_resolutions/packets.py MT-A2"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
code = sys.argv[1]
works = list(csv.DictReader((ROOT / "results/why_they_fear_us/v1/inputs/codings/works.csv").open(encoding="utf-8")))
for work in works:
    folder = ROOT / "works/codings" / work["imdb_id"]
    entries = json.loads((folder / "conflicts.json").read_text(encoding="utf-8"))["entries"]
    chosen = [(n, e) for n, e in enumerate(entries) if e["code"] == code]
    if not chosen:
        continue
    facts = json.loads((folder / "facts.json").read_text(encoding="utf-8"))
    acts = {a["order"]: a for a in facts["actions"]}
    people = {p["id"]: f"{p['name']}[{'/'.join(p['expertise'] if 'expertise' in p else ['not a person'])}]" for p in facts["participants"]}
    for n, e in chosen:
        print(f"\n## {work['imdb_id']}#{n} {work['title']} ({work['year']}) {e['unit'] if e['unit'] != 'not_applicable' else ''} | {e['conflict']}")
        for k, pole in enumerate(e["poles"], 1):
            who = ", ".join(people.get(b, b) for b in pole["bearers"])
            print(f" P{k} {pole['value']} of {pole['whose']}: {pole['at_stake']} <{who}>")
            for order in pole["acts"][:3]:
                if order in acts:
                    a = acts[order]
                    print(f"   {order} {a['act']}/{'+'.join(a['purpose'])}: {a['evidence'][:230]}")
