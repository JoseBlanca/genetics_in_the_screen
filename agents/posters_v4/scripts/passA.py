import json
from tools import *
wd = json.load(open(V4 / "scratch/wd.json"))
bylang = {}
for imdb, e in wd.items():
    for lang, t in e["articles"].items():
        bylang.setdefault(lang, {}).setdefault(t, []).append(imdb)
res = {}
for lang, titles in sorted(bylang.items()):
    tl = sorted(titles)
    for i in range(0, len(tl), 50):
        chunk = tl[i:i+50]
        try:
            data = api(lang, {"action": "query", "redirects": "1", "prop": "pageimages", "piprop": "thumbnail|name",
                          "pithumbsize": "500", "pilicense": "any", "titles": "|".join(chunk)})
        except Exception as exc:
            print("skip", lang, exc); continue
        q = data.get("query", {})
        final = {t: t for t in chunk}
        for key in ("normalized", "redirects"):
            for m in q.get(key, []):
                for t, cur in final.items():
                    if cur == m["from"]: final[t] = m["to"]
        byt = {p["title"]: p for p in q.get("pages", [])}
        for t in chunk:
            p = byt.get(final[t], {})
            if "thumbnail" in p:
                th = p["thumbnail"]
                for imdb in titles[t]:
                    res.setdefault(imdb, []).append({"lang": lang, "file": p["pageimage"], "w": th["width"], "h": th["height"],
                                                     "src": th["source"], "page": file_page(lang, th["source"], p["pageimage"])})
json.dump(res, open(V4 / "scratch/passA.json", "w"), indent=1, ensure_ascii=False)
