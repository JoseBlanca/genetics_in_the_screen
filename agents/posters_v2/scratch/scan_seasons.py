import json, sys
sys.path.insert(0, "agents/posters_v2/scratch")
from wp import api, INPUT
roman = {1:"I",2:"II",3:"III",4:"IV",5:"V",6:"VI",7:"VII",8:"VIII",9:"IX",10:"X"}
eps = sorted({(x["series"], x["season"]) for x in INPUT.values() if x["type"] == "episode"})
cands = []
for s, n in eps:
    base = s.replace("The Outer Limits", "The Outer Limits (1995 TV series)")
    for t in [f"{s} season {n}", f"{s} (season {n})", f"{s} series {n}", f"{s} (series {n})", f"{base} season {n}",
              f"{s} (series {roman.get(n,n)})", f"{s} series {roman.get(n,n)}", s]:
        cands.append(t)
cands = list(dict.fromkeys(cands))
for i in range(0, len(cands), 50):
    ch = cands[i:i+50]
    d = api("en", {"action": "query", "redirects": "1", "prop": "pageimages", "piprop": "thumbnail|name",
                   "pithumbsize": "500", "pilicense": "any", "titles": "|".join(ch)})
    q = d["query"]; m = {}
    for k in ("normalized", "redirects"):
        for r in q.get(k, []): m[r["from"]] = r["to"]
    pages = {p["title"]: p for p in q["pages"]}
    for t in ch:
        f = t
        while f in m: f = m[f]
        p = pages.get(f, {})
        if p.get("missing"): continue
        th = p.get("thumbnail")
        r = round(th["width"]/th["height"], 2) if th else None
        print(f"{t!r:60} -> {f!r} {p.get('pageimage')} {r}")
