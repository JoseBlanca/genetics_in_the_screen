"""For every not-yet-done input title, collect page images from all Wikipedia languages + Wikidata P18/P3383."""
import sys, json
from collections import defaultdict
sys.path.insert(0, "agents/posters_v2/scratch"); sys.path.insert(0, "scripts")
from wp import api, INPUT, load_man, PV
from fetch_posters import wikidata, NON_WIKIPEDIA
done = {m["imdb_id"] for m in load_man()}
pid = {}
for i, x in INPUT.items():
    if i in done: continue
    pid.setdefault(x["series_imdb_id"] if x["type"] == "episode" else i, []).append(i)
wd = wikidata(set(pid))
bylang = defaultdict(list)
for p, e in wd.items():
    for l, t in e["articles"].items():
        bylang[l].append((p, t))
res = defaultdict(dict)  # pid -> file -> (ratio, [langs], thumb)
for l, lst in sorted(bylang.items()):
    for i in range(0, len(lst), 50):
        ch = lst[i:i+50]
        try:
            d = api(l, {"action": "query", "redirects": "1", "prop": "pageimages", "piprop": "thumbnail|name", "pithumbsize": "500", "pilicense": "any", "titles": "|".join(t for _, t in ch)})
        except Exception as ex:
            print("skip", l, ex, file=sys.stderr); continue
        q = d.get("query", {}); m = {}
        for k in ("normalized", "redirects"):
            for r in q.get(k, []): m[r["from"]] = r["to"]
        pages = {pg["title"]: pg for pg in q.get("pages", [])}
        for p, t in ch:
            f = t
            while f in m: f = m[f]
            pg = pages.get(f, {})
            th = pg.get("thumbnail")
            if th:
                r = res[p].setdefault(pg["pageimage"], [round(th["width"]/th["height"], 2), [], th["source"].split("?")[0]])
                r[1].append(l)
out = {}
for p, e in wd.items():
    out[p] = {"for": pid[p], "titles": [INPUT[i]["title"] for i in pid[p]], "en": e["articles"].get("en"),
              "commons_posters": e["posters"], "images": sorted(([k] + v for k, v in res[p].items()), key=lambda r: r[1])}
for p in pid:
    if p not in out: out[p] = {"for": pid[p], "titles": [INPUT[i]["title"] for i in pid[p]], "missing_wd": True}
(PV / "scratch" / "scan_all.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
