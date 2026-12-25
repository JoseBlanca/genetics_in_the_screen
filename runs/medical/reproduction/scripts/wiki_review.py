"""One line per screen work with its Wikipedia sentences, for reading. Usage: wiki_review.py IMDB.sqlite OUTDIR"""
import json, sqlite3, sys
from collections import defaultdict
from pathlib import Path
R = Path(__file__).resolve().parents[4]; O = Path(__file__).resolve().parents[1] / "work"
db = sqlite3.connect(sys.argv[1]); out = Path(sys.argv[2])
NF = {"Documentary", "News", "Talk-Show", "Reality-TV", "Game-Show"}
ours = {p.stem for p in (R / "works/entries").glob("*.json")}
rows = [json.loads(l) for l in open(O / "wiki_context.jsonl")]
w = defaultdict(list); lists = []; nosent = defaultdict(list)
for r in rows:
    if not r["imdb"]:
        if r["sents"]: lists.append(r)
        continue
    for i in r["imdb"]: (w if r["sents"] else nosent)[i].append(r)
n = 0; dropped = []
lines = []
for i, rs in w.items():
    b = db.execute("select type,t,o,y,g from b where id=?", (i,)).fetchone() or ("unknown", rs[0]["title"], "", "9999", "")
    if set(b[4].split(",")) & NF: dropped.append((i, b[1])); continue
    rs.sort(key=lambda r: (r["lang"] != "en", -sum(map(len, r["sents"]))))
    budget = 420; txt = []
    for r in rs[:3]:
        s = " ¶ ".join(r["sents"])[:budget]
        txt.append(f"[{r['lang']}] {s}"); budget -= len(s)
        if budget < 120: break
    lines.append((b[3], f"{i}{'*' if i in ours else ''}|{b[1][:45]}|{b[3]}|{b[0].replace('tv','')[:4]}|{'/'.join(r['lang'] for r in rs)[:14]}| " + " ".join(txt)))
lines.sort()
(out / "wiki_works.txt").write_text("\n".join(l for _, l in lines))
(out / "wiki_lists.json").write_text(json.dumps(lists, ensure_ascii=False))
(out / "wiki_nosent.txt").write_text("\n".join(f"{i}|{r[0]['title']}|{'/'.join(x['lang'] for x in r)}" for i, r in nosent.items() if i not in w))
print(len(lines), "works;", len(dropped), "non-fiction dropped;", len(lists), "list pages;", sum(i not in w for i in nosent), "without sentence")
json.dump(dropped, open(out / "dropped.json", "w"), ensure_ascii=False)
