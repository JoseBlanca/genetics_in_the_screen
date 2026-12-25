"""Scratch: passages about the subject in pages. Usage: uv run ev.py [w=WIDTH] item ...
An item is lang:Wikipedia title, or a URL."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import get, get_text

WORDS = re.compile(
    r"inseminat|insémin|insemin|test[- ]?tube|surrogat|embryo|in[- ]vitro|\bIVF\b|sperm|semen\b|artificial(ly)? (concep|preg|impreg|fertil)|"
    r"künstliche[nr]? (befr|bes)|künstlich (befr)|retorten|leihm|samen|fecondazione|provetta|utero in|probeta|proveta|"
    r"madre de alquiler|aluguel|fecundaci|sterile|fertili[tsz]|infertil|éprouvette|mère porteuse|"
    r"人工授精|人工受精|試験管|代理母|代理出産|体外受精|精子|encubadora|bayi tabung|artificial womb|donor|koeputki", re.I)
width = 170
for item in sys.argv[1:]:
    if item.startswith("w="):
        width = int(item[2:])
        continue
    print("#####", item)
    try:
        if item.startswith("http"):
            text = get_text(item)
        else:
            lang, title = item.split(":", 1)
            r = json.loads(get("https://" + lang + ".wikipedia.org/w/api.php", dict(
                action="query", prop="extracts", explaintext=1, redirects=1, titles=title,
                format="json", formatversion=2)))
            text = r["query"]["pages"][0].get("extract", "MISSING PAGE")
    except OSError as exc:
        print("ERROR", exc)
        continue
    text = re.sub(r"\s+", " ", text)
    spans = []
    for m in WORDS.finditer(text):
        a, b = max(0, m.start() - width), min(len(text), m.end() + width)
        if spans and a <= spans[-1][1]:
            spans[-1][1] = b
        else:
            spans.append([a, b])
    if not spans:
        print("(no match)", text[:300])
    for a, b in spans[:8]:
        print(" *", text[a:b][:900])
