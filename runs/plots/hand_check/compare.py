"""Compare the readers' marks with the script's moves. Run from the project root."""
import csv, json, sys
from collections import Counter, defaultdict
from pathlib import Path
H = Path("runs/plots/hand_check") / sys.argv[1]  # round1 or round2
found = defaultdict(dict)
for r in csv.DictReader(open("results/plots/moves.csv")): found[r["imdb_id"], r["unit"]][r["move"]] = int(r["order"])
n_actions = lambda s: sum(a["unit"] == s["story"] for a in json.loads(Path(f"works/codings/{s['imdb_id']}/facts.json").read_text())["actions"])
tab = defaultdict(Counter); dis = []
for n in "123":
    for s in json.loads((H / f"r{n}/marks.json").read_text()):
        if n_actions(s) < 5: print("left out:", s["title"], s["story"]); continue
        got = found[s["imdb_id"], s["story"]]
        for m, v in s["moves"].items():
            tab[m][("S" if m in got else "-") + v["mark"]] += 1
            if (m in got) != (v["mark"] == "yes") and not (m not in got and v["mark"] == "unsure"):
                dis.append((m, s["title"], s["story"], got.get(m), v["mark"], v["why"], s["imdb_id"]))
tot = Counter()
print(f"{'move':22} both  script_only script/unsure  reader_only neither")
for m, c in tab.items():
    tot += c; print(f"{m:22} {c['Syes']:4} {c['Sno']:8} {c['Sunsure']:10} {c['-yes']:12} {c['-no']+c['-unsure']:9}")
print(dict(tot))
if "-v" in sys.argv:
    for d in sorted(dis):
        a = ""
        if d[3] is not None:
            f = json.loads(Path(f"works/codings/{d[6]}/facts.json").read_text())
            x = next(x for x in f["actions"] if x["order"] == d[3])
            a = f"\n    ACTION {x['order']}: {x['act']} {x['agents']}->{[(p['id'],p['role']) for p in x['patients']]} | {str(x.get('evidence'))[:260]}"
        print(f"\n[{d[0]}] {d[1]} / {d[2]}: script={'yes' if d[3] is not None else 'no'} reader={d[4]}\n    {d[5][:420]}{a}")
