from tools import *
import sys
for t in sys.argv[1].split("|"):
    d = api("wikidata", {"action": "wbgetentities", "sites": "enwiki", "titles": t, "props": "sitelinks"})
    for q, e in d["entities"].items():
        links = {k[:-4]: v["title"] for k, v in e.get("sitelinks", {}).items() if k.endswith("wiki") and k not in ("commonswiki","specieswiki")}
        print("==", t, q, len(links))
        for lang, title in links.items():
            try:
                r = api(lang.replace("_","-"), {"action": "query", "redirects": "1", "prop": "pageimages", "piprop": "thumbnail|name", "pithumbsize": "500", "pilicense": "any", "titles": title})
            except Exception as ex:
                continue
            for p in r["query"]["pages"]:
                th = p.get("thumbnail")
                if th: print("   %s %.2f %dx%d %s" % (lang, th["height"]/th["width"], th["width"], th["height"], p["pageimage"]))
