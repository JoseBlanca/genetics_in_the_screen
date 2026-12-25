"""Scratch: full-text Wikipedia searches, kept where the page's Wikidata item has an IMDb title id
dated before 1990 in the local IMDb table.
Usage: uv run wpsearch.py queries.tsv out.jsonl   (tsv: lang<TAB>query<TAB>max results)"""
import gzip
import json
import re
import sys
import urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import get

HERE = Path(__file__).resolve().parent


def api(host, **params):
    params.update(format="json", formatversion=2)
    return json.loads(get("https://" + host + "/w/api.php", params))


def chunks(items, n):
    for i in range(0, len(items), n):
        yield items[i:i + n]


queries = [line.rstrip("\n").split("\t") for line in open(sys.argv[1]) if line.strip()]
pages, log = {}, []
for lang, query, maximum in queries:
    host = lang + ".wikipedia.org"
    offset = total = 0
    while offset < int(maximum):
        try:
            r = api(host, action="query", list="search", srsearch=query, srlimit=50,
                    sroffset=offset, srprop="snippet")
        except (urllib.error.URLError, OSError) as exc:
            log.append((lang, query, "ERROR", exc))
            print("ERROR", lang, query, exc)
            break
        if "error" in r:
            log.append((lang, query, "ERROR", r["error"].get("info")))
            print("ERROR", lang, query, r["error"].get("info"))
            break
        total = r["query"].get("searchinfo", dict()).get("totalhits", 0)
        for hit in r["query"]["search"]:
            page = pages.setdefault((lang, hit["title"]), dict(q=[], s=[], qid="none"))
            page["q"].append(query)
            snippet = re.sub("<[^>]+>", "", hit["snippet"])
            if snippet not in page["s"]:
                page["s"].append(snippet)
        if "continue" not in r:
            break
        offset += 50
    log.append((lang, query, "hits", total))

for lang in sorted(set(k[0] for k in pages)):
    titles = [k[1] for k in pages if k[0] == lang]
    for part in chunks(titles, 50):
        r = api(lang + ".wikipedia.org", action="query", prop="pageprops",
                ppprop="wikibase_item", titles="|".join(part))
        for p in r["query"]["pages"]:
            if (lang, p["title"]) in pages:
                pages[(lang, p["title"])]["qid"] = p.get("pageprops", dict()).get("wikibase_item", "none")

RUN = Path(sys.argv[2]).stem
cache_file = HERE / (RUN + "_qid.json")
known = json.loads(cache_file.read_text()) if cache_file.exists() else dict()
qids = sorted(set(p["qid"] for p in pages.values()) - set(["none"]))
for part in chunks([q for q in qids if q not in known], 50):
    r = api("www.wikidata.org", action="wbgetentities", ids="|".join(part), props="claims")
    for q in part:
        claims = r["entities"].get(q, dict()).get("claims", dict()).get("P345", [])
        known[q] = [c["mainsnak"]["datavalue"]["value"] for c in claims if "datavalue" in c["mainsnak"]]
cache_file.write_text(json.dumps(known))

wanted = set(i for q in qids for i in known[q] if i.startswith("tt"))
info = dict()
with open(HERE / "pre1990.tsv", encoding="utf-8") as f:
    for line in f:
        key = line.split("\t", 1)[0]
        if key in wanted:
            info[key] = line.rstrip("\n").split("\t")
out = dict()
for (lang, title), page in pages.items():
    for i in known.get(page["qid"], []):
        b = info.get(i)
        if b and b[5].isdigit() and int(b[5]) < 1990:
            o = out.setdefault(i, dict(id=i, type=b[1], title=b[2], orig=b[3], year=b[5], pages=[]))
            o["pages"].append([lang, title, page["q"], page["s"]])
ordered = sorted(out.values(), key=lambda o: o["year"])
with open(sys.argv[2], "w") as f:
    for o in ordered:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
with open(HERE / (RUN + "_searchlog.tsv"), "a") as f:
    for row in log:
        f.write("\t".join(map(str, row)) + "\n")
seen_file = HERE / (RUN + "_seen.txt")
seen = set(seen_file.read_text().split()) if seen_file.exists() else set()
for o in ordered:
    if o["id"] in seen:
        continue
    print("\n" + " ".join([o["id"], o["year"], o["type"], o["title"]]))
    for g in o["pages"][:3]:
        print("   ", g[0], g[1], "|", " // ".join(g[3])[:300].replace("\n", " "))
seen_file.write_text("\n".join(sorted(seen | set(out))))
