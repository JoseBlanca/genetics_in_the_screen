"""For each work where the pilot and the settled coding differ on the ownership warning: the pilot's sentences and the settled warnings. Writes extra.md."""
import csv, json
from pathlib import Path
H = Path(__file__).resolve().parent
works = json.loads((H / "works.json").read_text(encoding="utf-8"))
out = []
for r in csv.DictReader((H / "wording_works.csv").open(encoding="utf-8")):
    n = int(r["wpeople"]) + int(r["wbeings"])
    s = r["in_the_settled_coding"] == "True"
    if (n > 0) == s:
        continue
    i = r["imdb_id"]
    out.append(f"\n## {r['title']} ({i}; {r['group']}) settled={s} people={r['wpeople']} beings={r['wbeings']}")
    for arm in ("wpeople", "wbeings"):
        for c in (1, 2):
            a = json.loads((H / f"main/coders/{arm}-b{works[i]['batch']}-c{c}/{i}.json").read_text(encoding="utf-8"))
            out.append(f"- {arm}{c} {a['present']}/{a['weight']}/{a['how']}/{a['stance']} {a['about']}: {a['sentence']} DOUBTS {a['doubts']}")
    p = H.parents[1] / "works/codings" / i / "warnings.json"
    for e in json.loads(p.read_text(encoding="utf-8"))["entries"]:
        out.append(f"- SETTLED {json.dumps(e, ensure_ascii=False)[:420]}")
(H / "extra.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
