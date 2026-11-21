"""Helpers for the poster v2 search. Run with: uv run agents/posters_v2/scratch/wp.py CMD ARGS"""
import json, sys, urllib.parse
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_posters import api, download, save_webp, file_page  # noqa

PV = ROOT / "agents/posters_v2"
MAN = PV / "manifest.json"
INPUT = {x["imdb_id"]: x for x in json.loads((PV / "input.json").read_text())}


def qid(imdb):
    s = api("wikidata", {"action": "query", "list": "search", "srsearch": f"haswbstatement:P345={imdb}", "srprop": ""})
    return [h["title"] for h in s["query"]["search"]]


def entity(q):
    e = api("wikidata", {"action": "wbgetentities", "ids": q, "props": "sitelinks|claims|labels", "languages": "en"})["entities"][q]
    cl = e.get("claims", {})
    def vals(p):
        return [c["mainsnak"]["datavalue"]["value"] for c in cl.get(p, []) if c["mainsnak"].get("snaktype") == "value"]
    links = {k[:-4]: v["title"] for k, v in e.get("sitelinks", {}).items() if k.endswith("wiki")}
    return {"q": q, "label": e.get("labels", {}).get("en", {}).get("value"), "links": links,
            "P18": vals("P18"), "P3383": vals("P3383"), "P154": vals("P154"), "P373": vals("P373"),
            "P527": [v["id"] for v in vals("P527")]}


def page_files(site, title):
    """All images on a page with size; pageimage first marked."""
    d = api(site, {"action": "query", "redirects": "1", "titles": title, "prop": "pageimages",
                   "piprop": "name", "pilicense": "any"})
    pages = d.get("query", {}).get("pages", [])
    pi = pages[0].get("pageimage") if pages else None
    real = pages[0]["title"] if pages else title
    d = api(site, {"action": "query", "redirects": "1", "titles": real, "generator": "images", "gimlimit": "max",
                   "prop": "imageinfo", "iiprop": "size|url", "iiurlwidth": "500"})
    out = []
    for p in d.get("query", {}).get("pages", []):
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii.get("width"):
            continue
        name = p["title"].split(":", 1)[1]
        if name.lower().endswith((".svg",)) and ii["width"] < 400 and name.replace(" ", "_") != (pi or ""):
            pass
        out.append({"name": name, "w": ii["width"], "h": ii["height"], "r": round(ii["width"] / ii["height"], 2),
                    "thumb": ii.get("thumburl", ii.get("url")), "page": ii.get("descriptionurl"),
                    "pi": name.replace(" ", "_") == (pi or "").replace(" ", "_")})
    return real, pi, out


def search(site, q, ns=0, n=10):
    d = api(site, {"action": "query", "list": "search", "srsearch": q, "srnamespace": str(ns), "srlimit": str(n), "srprop": ""})
    return [h["title"] for h in d.get("query", {}).get("search", [])]


def fileinfo(site, name):
    d = api(site, {"action": "query", "titles": "File:" + name, "prop": "imageinfo", "iiprop": "size|url", "iiurlwidth": "500"})
    p = d["query"]["pages"][0]
    ii = p["imageinfo"][0]
    return {"name": name, "w": ii["width"], "h": ii["height"], "thumb": ii.get("thumburl", ii["url"]), "page": ii["descriptionurl"]}


def load_man():
    return json.loads(MAN.read_text()) if MAN.exists() else []


def record(imdb, status, what="", note="", source_page="", image_url="", raw=None):
    man = [m for m in load_man() if m["imdb_id"] != imdb]
    w = h = 0
    if status == "new":
        w, h = save_webp(raw, PV / "staged" / f"{imdb}.webp")
    man.append({"imdb_id": imdb, "title": INPUT[imdb]["title"], "status": status, "source_page": source_page,
                "image_url": image_url.split("?")[0], "width": w, "height": h, "what": what, "note": note})
    order = list(INPUT)
    man.sort(key=lambda m: order.index(m["imdb_id"]))
    MAN.write_text(json.dumps(man, indent=1, ensure_ascii=False) + "\n")
    return w, h


def stage(imdbs, site, name, what, note=""):
    """Download file `name` (from wiki `site` or commons) and record it as new for all imdbs."""
    fi = fileinfo(site, name)
    raw = download(fi["thumb"])
    host = urllib.parse.urlsplit(fi["page"]).netloc
    page = f"https://{host}/wiki/File:{urllib.parse.quote(fi['name'].replace(' ', '_'))}"
    for i in imdbs:
        w, h = record(i, "new", what, note, page, fi["thumb"], raw)
    print("staged", imdbs, fi["thumb"], w, h)


def show(site, title):
    real, pi, files = page_files(site, title)
    print(f"== {site}:{real}  pageimage={pi}")
    for f in sorted(files, key=lambda f: f["r"]):
        print(f"  {'*' if f['pi'] else ' '} {f['r']:5} {f['w']}x{f['h']} {f['name']}")


if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    if cmd == "wd":
        for imdb in a:
            for q in qid(imdb):
                print(imdb, json.dumps(entity(q), ensure_ascii=False))
    elif cmd == "show":
        show(a[0], a[1])
    elif cmd == "search":
        print(search(a[0], a[1], int(a[2]) if len(a) > 2 else 0))
    elif cmd == "stage":
        stage(a[0].split(","), a[1], a[2], a[3], a[4] if len(a) > 4 else "")
    elif cmd == "record":
        for i in a[0].split(","):
            record(i, a[1], a[2] if len(a) > 2 else "", a[3] if len(a) > 3 else "")
