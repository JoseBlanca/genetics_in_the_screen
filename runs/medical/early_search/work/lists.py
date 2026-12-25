"""Scratch: from the already cached searches, the hits that are episode lists, seasons, character or
storyline pages (their Wikidata items have no title id). Usage: uv run lists.py queries.tsv ..."""
import json
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import cached, get

KEEP = re.compile(r"episode|season|storyline|characters|series [0-9]|\(.*(TV|series|soap|EastEnders|Days|Lives|World|"
                  r"Hospital|Street|Brookside|Dynasty|Dallas).*\)|filmograph|films of 19|liste|staffel|saison|soap", re.I)
seen = dict()
for path in sys.argv[1:]:
    for line in open(path, encoding="utf-8"):
        if not line.strip():
            continue
        lang, query, maximum = line.rstrip("\n").split("\t")
        for offset in range(0, int(maximum), 50):
            params = dict(action="query", list="search", srsearch=query, srlimit=50, sroffset=offset,
                          srprop="snippet", format="json", formatversion=2)
            url = "https://" + lang + ".wikipedia.org/w/api.php"
            if not cached(url + "?" + urllib.parse.urlencode(params)):
                break
            r = json.loads(get(url, params))
            for hit in r.get("query", dict()).get("search", []):
                if KEEP.search(hit["title"]):
                    snippet = re.sub("<[^>]+>|&[a-z#0-9]+;", "", hit["snippet"]).replace("\n", " ")
                    seen.setdefault((lang, hit["title"]), []).append(snippet)
for (lang, title), snippets in sorted(seen.items()):
    if not re.search(r"20[012][0-9]", title):
        print(lang, title, "|", " // ".join(dict.fromkeys(snippets))[:260])
