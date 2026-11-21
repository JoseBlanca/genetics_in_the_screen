"""For series QIDs, list season items and pageimages (with ratio) of all their sitelinks."""
import sys, re
from collections import defaultdict
sys.path.insert(0, "agents/posters_v2/scratch")
from wp import api
want = {  # series QID -> seasons wanted
 "Q1339570": [2], "Q558112": [3, 4], "Q73622": [7], "Q108774": [5, 6, 7], "Q886": [25],
 "Q20922": [1], "Q1045743": [1], "Q156329": [1, 7], "Q1621450": [2, 3, 4, 5, 6, 7]}
if len(sys.argv) > 1:
    want = {a.split("=")[0]: [int(x) for x in a.split("=")[1].split(",")] for a in sys.argv[1:]}
ser = api("wikidata", {"action": "wbgetentities", "ids": "|".join(want), "props": "claims"})["entities"]
items = {}
for q, e in ser.items():
    parts = [c["mainsnak"]["datavalue"]["value"]["id"] for c in e["claims"].get("P527", [])]
    for i in range(0, len(parts), 50):
        d = api("wikidata", {"action": "wbgetentities", "ids": "|".join(parts[i:i+50]), "props": "labels|sitelinks|claims", "languages": "en"})
        for pq, pe in d["entities"].items():
            lab = pe.get("labels", {}).get("en", {}).get("value", "")
            m = re.search(r"(season|series|year)\s+(\d+)", lab, re.I)
            # also P1545 series ordinal qualifier is on the series claim; use label
            n = int(m.group(2)) if m else None
            if n in want[q]:
                links = {k[:-4]: v["title"] for k, v in pe.get("sitelinks", {}).items() if k.endswith("wiki") and k not in ("commonswiki",)}
                p18 = [c["mainsnak"]["datavalue"]["value"] for c in pe["claims"].get("P18", []) + pe["claims"].get("P3383", []) if c["mainsnak"].get("snaktype") == "value"]
                items[pq] = (q, n, lab, links, p18)
bylang = defaultdict(list)
for pq, (q, n, lab, links, p18) in items.items():
    print(q, n, pq, lab, "P18/P3383:", p18, sorted(links))
    for l, t in links.items():
        bylang[l].append((pq, t))
for l, lst in bylang.items():
    try:
        d = api(l, {"action": "query", "redirects": "1", "prop": "pageimages", "piprop": "thumbnail|name", "pithumbsize": "500", "pilicense": "any", "titles": "|".join(t for _, t in lst)})
    except Exception as ex:
        print("skip", l, ex); continue
    for p in d.get("query", {}).get("pages", []):
        th = p.get("thumbnail")
        if th:
            pq = next((pq for pq, t in lst), None)
            print(f"  {l}: {p['title']} -> {p.get('pageimage')} {round(th['width']/th['height'],2)}")
