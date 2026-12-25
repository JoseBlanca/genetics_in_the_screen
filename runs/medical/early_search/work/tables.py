"""Scratch: English Wikipedia pages with episode tables whose wikitext has a term; prints the episodes aired before
1990 whose entry names the subject. Usage: uv run tables.py term ..."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import get

API = "https://en.wikipedia.org/w/api.php"
WORDS = re.compile(r"inseminat|surrogate (mother|baby|pregnan|parent|wom)|surrogacy|\bsperm|test[- ]tube|in[- ]vitro|embryo"
                   r"|fertility|infertil|\bsterile\b|artificial womb|have (her|his|their) baby for|carry (a|the|their|her) (baby|child)", re.I)
DATE = re.compile(r"(?:AirDate|Date)\w*\s*=[^\n]{0,40}?((?:19|20)\d\d)", re.I)
titles = dict()
for term in sys.argv[1:]:
    offset = 0
    while offset < 1000:
        r = json.loads(get(API, dict(action="query", list="search", srlimit=250, sroffset=offset, srprop="",
                                     srsearch='hastemplate:"Episode list" insource:"' + term + '"',
                                     format="json", formatversion=2)))
        if "error" in r:
            print("ERROR", term, r["error"].get("info"))
            break
        for h in r["query"]["search"]:
            titles[h["title"]] = term
        total = r["query"]["searchinfo"]["totalhits"]
        if "continue" not in r:
            break
        offset = r["continue"]["sroffset"]
    print("==", term, "pages:", total)
names = sorted(titles)
print("pages in all:", len(names))
for i in range(0, len(names), 20):
    r = json.loads(get(API, dict(action="query", prop="revisions", rvprop="content", rvslots="main",
                                 titles="|".join(names[i:i + 20]), format="json", formatversion=2)))
    for page in r["query"]["pages"]:
        if "revisions" not in page:
            print("NO TEXT", page["title"])
            continue
        text = page["revisions"][0]["slots"]["main"]["content"]
        for part in re.split(r"\{\{\s*[Ee]pisode list", text)[1:]:
            years = DATE.findall(part[:3000])
            if years and int(years[0]) < 1990:
                m = WORDS.search(part)
                if m:
                    t = re.search(r"Title(?:_1)?\s*=\s*([^\n|]+)", part)
                    print("*", page["title"], "|", years[0], "|", t.group(1).strip() if t else "no title", "|",
                          re.sub(r"\s+", " ", part[max(0, m.start() - 220):m.end() + 220]))
