from tools import *
import sys
site = sys.argv[2] if len(sys.argv) > 2 else "en"
pages = sys.argv[1].split("|")
data = api(site, {"action": "query", "redirects": "1", "prop": "pageimages", "piprop": "thumbnail|name", "pithumbsize": "500", "pilicense": "any", "titles": "|".join(pages)})
for p in data["query"]["pages"]:
    th = p.get("thumbnail")
    print(p["title"], "|", (p.get("pageimage"), th["width"], th["height"]) if th else None)
