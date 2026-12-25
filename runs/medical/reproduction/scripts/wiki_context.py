"""Sentences around the search terms in the Wikipedia pages of screen works.

Reads work/wiki_pages.json, work/wiki_imdb.json. Writes work/wiki_context.jsonl, one row per page:
{lang, title, qid, imdb: [...], sents: [...]}. Pages without an IMDb id are kept only when they are
English lists of episodes, seasons or characters.
"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path.insert(0, str(R / "code"))
from webget import get  # noqa: E402
sys.path.insert(0, str(Path(__file__).parent))
from terms import TERMS  # noqa: E402
O = Path(__file__).resolve().parents[1] / "work"
pages = json.load(open(O / "wiki_pages.json")); imdb = json.load(open(O / "wiki_imdb.json"))
LISTS = re.compile(r"episodes|season \d|series \d|\(season|\(series|characters|storylines", re.I)
want = [p for p in pages if p[2] in imdb or (p[0] == "en" and LISTS.search(p[1]))]
print(len(want), "pages to read", flush=True)
def rx(lang):
    alts = []
    for t in TERMS[lang]:
        if t in ("IVF", "ivf", "ЭКО"): alts.append(r"(?<!\w)" + t + r"(?!\w)")
        elif len(t) < 6 and t.isascii(): alts.append(r"\b" + re.escape(t) + r"\b")
        else: alts.append(re.escape(t).replace(r"\ ", r"[\s\-]+").replace(r"\-", r"[\s\-]"))
    if lang == "en": alts += [r"inseminat\w*", r"in[- ]vitro", r"surroga\w+", r"sperm[- ](?:don\w+|bank\w*)", r"egg[- ](?:don\w+|bank)", r"fertility \w+", r"test[- ]tube bab\w+", r"artificial (?:womb|uterus)\w*"]
    return re.compile("|".join(alts), re.I if lang not in ("ru",) else 0)
def clean(w):
    w = re.sub(r"<!--.*?-->|<ref[^>/]*/>|<ref.*?</ref>", "", w, flags=re.S)
    w = re.sub(r"\{\{(?:lang|transl|nihongo|langx)[^{}]*\}\}", "", w)
    w = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", w)
    return w.replace("'''", "").replace("''", "")
by = {}
for l, t, q, terms in want: by.setdefault(l, []).append((t, q))
with open(O / "wiki_context.jsonl", "w") as out:
    for lang, items in by.items():
        r = rx(lang); qs = dict(items)
        for i in range(0, len(items), 50):
            data = json.loads(get(f"https://{lang}.wikipedia.org/w/api.php", {"action": "query", "format": "json", "formatversion": 2, "prop": "revisions", "rvprop": "content", "rvslots": "main", "titles": "|".join(t for t, _ in items[i:i+50])}))
            todo = data["query"]["pages"]; got = {p["title"] for p in todo if p.get("revisions")}
            while "continue" in data:
                data = json.loads(get(f"https://{lang}.wikipedia.org/w/api.php", {"action": "query", "format": "json", "formatversion": 2, "prop": "revisions", "rvprop": "content", "rvslots": "main", "titles": "|".join(t for t, _ in items[i:i+50]), **data["continue"]}))
                todo += data["query"]["pages"]
            for p in todo:
                if not p.get("revisions"): continue
                w = clean(p["revisions"][0]["slots"]["main"]["content"])
                sents = []
                for para in w.split("\n"):
                    for m in r.finditer(para):
                        a = max(para.rfind(". ", 0, m.start()), para.rfind("。", 0, m.start())) + 1
                        b = min([x for x in (para.find(". ", m.end()), para.find("。", m.end())) if x > 0] or [len(para)]) + 1
                        a = max(a, m.start() - 260); b = min(b, m.end() + 220)
                        s = para[a:b].strip()
                        if s and not any(s in o or o in s for o in sents): sents.append(s)
                out.write(json.dumps({"lang": lang, "title": p["title"], "qid": qs.get(p["title"], "unknown"), "imdb": imdb.get(qs.get(p["title"]), []), "sents": sents}, ensure_ascii=False) + "\n")
        print(lang, len(items), flush=True)
