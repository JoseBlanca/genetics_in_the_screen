"""Titles of the older subtitle search (cache/opus/hits) with lines on assisted reproduction, for reading.

Usage: subs_review.py IMDB.sqlite OUT.txt CODED_IDS.txt . Writes work/subs_titles.jsonl (all titles with a strong line)
and OUT.txt (those that are fiction and not yet coded, with up to four lines each).
"""
import gzip, json, re, sqlite3, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; O = Path(__file__).resolve().parents[1] / "work"
RX = re.compile(r"\bIVF\b|\bin[- ]vitro\b|sperm (?:don|bank)\w*|\begg (?:don|bank)\w*|donor eggs?|donor sperm|donate[ds]? (?:his |her |my |your |some )?(?:sperm|eggs?\b)|(?:frozen|implant\w*|transfer\w*) (?:the |her |my |your |our )?(?:embryos?|eggs\b|sperm)|embryos? (?:transfer|implant\w*|froz\w+)|inseminat\w+|surrogacy|surrogate (?:mother|mom|pregnan)\w*|test[- ]tube bab\w+|artificial (?:womb|uterus)|fertility (?:clinic|treatment|doctor|specialist|drug)s?", re.I)
NF = {"Documentary", "News", "Talk-Show", "Reality-TV", "Game-Show", "Music"}
db = sqlite3.connect(sys.argv[1]); coded = set(Path(sys.argv[3]).read_text().split())
best = {}
for f in sorted((R / "cache/opus/hits").glob("hits_*.jsonl.gz")):
    for l in gzip.open(f, "rt"):
        r = json.loads(l); seen = {}
        for h in r["hits"]:
            for t in (h["before"], h["text"], h["after"]):
                t = " ".join(t) if isinstance(t, list) else str(t)
                m = RX.search(t)
                if m: seen.setdefault(re.sub(r"\W+", " ", t.lower())[:60], (m.group(0), t[max(0, m.start()-70):m.end()+70].replace("\n", " ")))
        if seen and len(seen) > len(best.get(r["imdb"], (0, {}))[1]): best[r["imdb"]] = (r["member"], seen)
rows = []
for i, (member, seen) in best.items():
    i = i if str(i).startswith("tt") else f"tt{int(i):07d}"
    b = db.execute("select type,t,y,g from b where id=?", (i,)).fetchone()
    e = db.execute("select s.t,e.sn,e.en,e.s from e join b s on s.id=e.s where e.id=?", (i,)).fetchone()
    if not b: continue
    fic = not (set((b[3] or "").split(",")) & NF)
    rows.append({"id": i, "type": b[0], "title": b[1], "year": b[2], "genres": b[3], "series": e[0] if e else "", "fiction": fic, "n": len(seen), "terms": sorted({v[0].lower() for v in seen.values()}), "lines": [v[1] for v in seen.values()][:6], "member": member})
rows.sort(key=lambda r: (-r["n"], str(r["year"])))
(O / "subs_titles.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
with open(sys.argv[2], "w") as o:
    for r in rows:
        if r["fiction"] and r["id"] not in coded:
            k = 4 if r["n"] > 2 else r["n"]
            o.write(f"{r['id'][2:]}|{r['n']}|{(r['series'][:22] + ': ') if r['series'] else ''}{r['title'][:34]}|{r['year']}| " + " / ".join(x.strip() for x in r["lines"][:k]) + "\n")
print(len(rows), "titles;", sum(r["fiction"] for r in rows), "fiction;", {k: sum(1 for r in rows if r['n'] >= k and r['fiction'] and r['id'] not in coded) for k in (1, 2, 3, 5)}, "fiction and not yet coded with at least that many lines")
