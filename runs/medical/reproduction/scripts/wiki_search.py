"""Full-text search of 30 Wikipedias for assisted-reproduction terms; keep pages of screen works.

Writes work/wiki_hits.json: {qid: {imdb, types, year, countries, pages: {lang: title}}}.
Run: uv run runs/medical/reproduction/scripts/wiki_search.py
"""
import json, sys, time, urllib.parse, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import get  # noqa: E402
sys.path.insert(0, str(Path(__file__).parent))
from terms import TERMS  # noqa: E402
OUT = Path(__file__).resolve().parents[1] / "work"
OUT.mkdir(exist_ok=True)

def search(lang, term):
    url = f"https://{lang}.wikipedia.org/w/api.php"
    params = {"action": "query", "format": "json", "generator": "search", "gsrsearch": term,
              "gsrlimit": 500, "gsrnamespace": 0, "prop": "pageprops", "ppprop": "wikibase_item"}
    cont, found = {}, {}
    for _ in range(12):
        data = json.loads(get(url, {**params, **cont}))
        for wait in (5, 20, 60, 120):  # "search is too busy" comes back as HTTP 200 and is cached
            if "error" not in data:
                break
            time.sleep(wait)
            data = json.loads(get(url, {**params, **cont}, refresh=True))
        if "error" in data:
            raise RuntimeError(data["error"]["info"])
        for p in data.get("query", {}).get("pages", {}).values():
            q = p.get("pageprops", {}).get("wikibase_item")
            found[p["title"]] = q or "unknown"
        if "continue" not in data:
            return found, False
        cont = data["continue"]
    return found, True

pages, log = {}, []
for lang, terms in TERMS.items():
    for t in terms:
        try:
            found, cut = search(lang, f'"{t}"')
        except Exception as exc:
            log.append([lang, t, f"error {exc}"]); print("ERR", lang, t, exc, flush=True); continue
        log.append([lang, t, len(found), "cut" if cut else "all"])
        print(lang, t, len(found), "CUT" if cut else "", flush=True)
        for title, q in found.items():
            pages.setdefault((lang, title), {"qid": q, "terms": []})["terms"].append(t)
json.dump([[l, t, v["qid"], v["terms"]] for (l, t), v in pages.items()], open(OUT / "wiki_pages.json", "w"), ensure_ascii=False)
json.dump(log, open(OUT / "wiki_search_log.json", "w"), ensure_ascii=False, indent=1)
qids = sorted({v["qid"] for v in pages.values()} - {"unknown"})
print(len(pages), "pages", len(qids), "items", flush=True)
imdb = {}
for i in range(0, len(qids), 300):
    q = "SELECT ?i ?m WHERE { VALUES ?i {" + " ".join("wd:" + x for x in qids[i:i+300]) + "} ?i wdt:P345 ?m . FILTER(STRSTARTS(?m,'tt')) }"
    data = json.loads(get("https://query.wikidata.org/sparql", {"format": "json", "query": q}))
    for b in data["results"]["bindings"]:
        imdb.setdefault(b["i"]["value"].rsplit("/", 1)[1], []).append(b["m"]["value"])
json.dump(imdb, open(OUT / "wiki_imdb.json", "w"))
print(len(imdb), "items with an IMDb title id")
