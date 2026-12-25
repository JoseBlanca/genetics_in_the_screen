"""Scratch: passages of the wikitext (tables included) that name the subject. Usage: uv run wt.py [w=N] lang:Title ..."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import get

WORDS = re.compile(r"inseminat|insemina|surroga|sperm|test[- ]tube|in[- ]vitro|embryo|fertili[sz]|infertil|steril|porteuse"
                   r"|proveta|probeta|artificial[- ]womb|donor baby|baby[- ]maker", re.I)
width = 400
for arg in sys.argv[1:]:
    if arg.startswith("w="):
        width = int(arg[2:])
        continue
    lang, title = arg.split(":", 1)
    r = json.loads(get("https://" + lang + ".wikipedia.org/w/api.php", dict(
        action="query", prop="revisions", rvprop="content", rvslots="main", titles=title, redirects=1,
        format="json", formatversion=2)))
    page = r["query"]["pages"][0]
    print("#####", arg)
    if "missing" in page:
        print("MISSING")
        continue
    text = page["revisions"][0]["slots"]["main"]["content"]
    last = -1
    for m in WORDS.finditer(text):
        if m.start() > last:
            print(" *", re.sub(r"\s+", " ", text[max(0, m.start() - width):m.end() + width]))
            last = m.end() + width
    if last < 0:
        print("(no match)", len(text), "transclusions:", re.findall(r"\{\{:([^}|]+)", text))
