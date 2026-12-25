"""Scratch: Wikipedia pages of episode lists, seasons, characters and storylines that name the subject.
Prints snippets. Usage: uv run eplists.py query ...   (English Wikipedia, CirrusSearch syntax)"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import get

for query in sys.argv[1:]:
    r = json.loads(get("https://en.wikipedia.org/w/api.php", dict(
        action="query", list="search", srsearch=query, srlimit=100, srprop="snippet", format="json", formatversion=2)))
    if "error" in r:
        print("ERROR", query, r["error"].get("info"))
        continue
    print("=====", query, r["query"]["searchinfo"]["totalhits"])
    for hit in r["query"]["search"]:
        snippet = re.sub("<[^>]+>|&[a-z#0-9]+;", "", hit["snippet"]).replace("\n", " ")
        if not re.search(r"(199[1-9]|20[0-2][0-9])", snippet):
            print(" -", hit["title"], "|", snippet[:230])
