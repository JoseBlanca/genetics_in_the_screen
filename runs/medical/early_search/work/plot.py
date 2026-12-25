"""Scratch: the plot section of Wikipedia articles. Usage: uv run plot.py [n=CHARS] lang:Title ..."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import get

HEAD = re.compile(r"\n==+ *(Plot|Synopsis|Premise|Story|Overview|Handlung|Trama|Sinopse|Sinopsis|Argumento|Argument|"
                  r"Résumé|Juoni|Fabuła|Konu|ストーリー|あらすじ|줄거리|劇情|剧情|Alur|Сюжет|Děj|Handling|Cselekmény)[^=]*==+", re.I)
size = 1500
for item in sys.argv[1:]:
    if item.startswith("n="):
        size = int(item[2:])
        continue
    lang, title = item.split(":", 1)
    r = json.loads(get("https://" + lang + ".wikipedia.org/w/api.php", dict(
        action="query", prop="extracts", explaintext=1, redirects=1, titles=title,
        format="json", formatversion=2)))
    text = r["query"]["pages"][0].get("extract", "MISSING PAGE")
    m = HEAD.search(text)
    body = text[m.end():] if m else text
    print("#####", item, "" if m else "(no plot section)")
    print(re.sub(r"\s+", " ", text[:160] + " >>> " + body)[:size])
