"""File search: uv run fsearch.py SITE 'query' ['query'...] -> files with size/ratio"""
import sys
sys.path.insert(0, "agents/posters_v2/scratch")
from wp import api
site = sys.argv[1]
for q in sys.argv[2:]:
    d = api(site, {"action": "query", "generator": "search", "gsrsearch": q, "gsrnamespace": "6", "gsrlimit": "15",
                   "prop": "imageinfo", "iiprop": "size"})
    print("##", site, q)
    for p in sorted(d.get("query", {}).get("pages", []), key=lambda p: p.get("index", 0)):
        ii = (p.get("imageinfo") or [{}])[0]
        if ii.get("width"):
            print(f"   {ii['width']/ii['height']:.2f} {ii['width']}x{ii['height']} {p['title']}")
