"""Helpers for the v4 poster review (wrap scripts/fetch_posters.py)."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_posters import api, download, save_webp, wikidata, page_images, file_page  # noqa

V4 = ROOT / "agents/posters_v4"

def page_files(site, title, minratio=0.0, limit=60):
    """Images used on an article: [(file, w, h, thumburl, url, descpage)]."""
    data = api(site, {"action": "query", "redirects": "1", "generator": "images", "gimlimit": str(limit),
                      "titles": title, "prop": "imageinfo", "iiprop": "url|size", "iiurlwidth": "500"})
    out = []
    for p in data.get("query", {}).get("pages", []):
        ii = (p.get("imageinfo") or [{}])[0]
        if not ii.get("width"):
            continue
        name = p["title"]
        if name.lower().endswith(".svg") and "logo" in name.lower():
            pass
        r = ii["height"] / ii["width"]
        if r >= minratio:
            out.append((name, ii["width"], ii["height"], ii.get("thumburl", ii["url"]), ii["url"], ii["descriptionurl"]))
    return out

def file_info(site, fname):
    data = api(site, {"action": "query", "titles": fname, "prop": "imageinfo", "iiprop": "url|size",
                      "iiurlwidth": "500"})
    p = data["query"]["pages"][0]
    ii = (p.get("imageinfo") or [{}])[0]
    if not ii:
        return None
    return (p["title"], ii["width"], ii["height"], ii.get("thumburl", ii["url"]), ii["url"], ii["descriptionurl"])

def search(site, q, ns="0", limit=10):
    data = api(site, {"action": "query", "list": "search", "srsearch": q, "srlimit": str(limit), "srnamespace": ns, "srprop": ""})
    return [h["title"] for h in data.get("query", {}).get("search", [])]
