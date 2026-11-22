import json, sys
sys.path.insert(0, "scripts")
from webget import get
ids = sys.argv[1:]
for imdb in ids:
    s = json.loads(get(f"https://www.wikidata.org/w/api.php?action=query&list=search&srsearch=haswbstatement:P345={imdb}&format=json"))
    hits = [h["title"] for h in s["query"]["search"]]
    print("=====", imdb, hits)
    for q in hits:
        e = json.loads(get(f"https://www.wikidata.org/wiki/Special:EntityData/{q}.json"))["entities"][q]
        lab = {k: e["labels"][k]["value"] for k in ("en", "es", "it", "ja", "ko", "de", "fr") if k in e["labels"]}
        c = e["claims"]
        def vals(p):
            out = []
            for cl in c.get(p, []):
                dv = cl["mainsnak"].get("datavalue", {}).get("value")
                quals = cl.get("qualifiers", {})
                place = [qq["datavalue"]["value"]["id"] for qq in quals.get("P291", []) if "datavalue" in qq]
                if isinstance(dv, dict):
                    dv = dv.get("time") or dv.get("text") and (dv["text"], dv.get("language")) or dv.get("id")
                out.append((dv, place) if place else dv)
            return out
        print(q, lab)
        print("  P31", vals("P31"), "P1476", vals("P1476"), "P577", vals("P577"), "P345", vals("P345"), "P495", vals("P495"))
        sl = e.get("sitelinks", {})
        print("  wiki:", {k: v["title"] for k, v in sl.items() if k in ("enwiki", "eswiki", "itwiki", "jawiki", "kowiki", "dewiki")})
