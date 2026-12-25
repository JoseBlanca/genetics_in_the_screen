"""Episodes whose summary on English Wikipedia names assisted reproduction, mapped to IMDb episodes.

Reads the same (cached) page batches as wiki_context.py. Usage: wiki_episodes.py IMDB.sqlite
Writes work/wiki_episodes.jsonl: {id, series_id, series, season, episode, title, year, page, text}; id is
"unknown" when no IMDb episode of that series has that name.
"""
import json, re, sqlite3, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path.insert(0, str(R / "code"))
from webget import get  # noqa: E402
O = Path(__file__).resolve().parents[1] / "work"
db = sqlite3.connect(sys.argv[1])
pages = json.load(open(O / "wiki_pages.json")); imdb = json.load(open(O / "wiki_imdb.json"))
LISTS = re.compile(r"episodes|season \d|series \d|\(season|\(series|characters|storylines", re.I)
want = [(p[1], p[2]) for p in pages if p[0] == "en" and (p[2] in imdb or LISTS.search(p[1]))]
RX = re.compile(r"surrogacy|surrogate (?:mother|pregn|for|to|carr|birth)|(?:as|a|the|her|his|their) surrogate(?! (?:father|son|daught|brother|sister|famil|parent))|inseminat|in[- ]vitro|\bIVF\b|sperm[- ](?:don|bank|sampl)|donate[sd]? (?:his )?sperm|\begg[- ](?:don|bank)|(?:frozen|implant\w*) (?:sperm|eggs?|embryo)|embryos?\b|fertility (?:cl|tr|sp|do|ex)|test[- ]tube bab|artificial (?:womb|ut)", re.I)
def clean(w):
    w = re.sub(r"<!--.*?-->|<ref[^>/]*/>|<ref.*?</ref>", "", w, flags=re.S)
    w = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", w)
    return w.replace("'''", "").replace("''", "")
def series_name(page):
    s = re.sub(r"^List of ", "", page)
    s = re.sub(r"\s*(?:\(season.*|season \d+.*|series \d+.*|episodes.*|characters.*)$", "", s, flags=re.I)
    return re.sub(r"\s*\([^)]*\)", "", s).strip()
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower().replace("&", "and"))
eps = {}
def lookup(series, title):
    if series not in eps:
        ids = [r[0] for r in db.execute("select id from b where t=? collate nocase and type in ('tvSeries','tvMiniSeries')", (series,))]
        eps[series] = [r for i in ids for r in db.execute("select b.id,b.t,b.y,e.s,e.sn,e.en from e join b on b.id=e.id where e.s=?", (i,))]
    n = norm(title); hit = [r for r in eps[series] if norm(r[1]) == n]
    if not hit and len(n) > 7: hit = [r for r in eps[series] if n in norm(r[1]) or (len(norm(r[1])) > 7 and norm(r[1]) in n)]
    return hit
first, later = [], []  # episodes written with the older {{Episode list}} form come first, so that row numbers stay stable
n = k = 0
for i in range(0, len(want), 50):
    q = {"action": "query", "format": "json", "formatversion": 2, "prop": "revisions", "rvprop": "content", "rvslots": "main", "titles": "|".join(t for t, _ in want[i:i+50])}
    url = "https://en.wikipedia.org/w/api.php"
    data = json.loads(get(url, q)); todo = data["query"]["pages"]
    while "continue" in data:
        data = json.loads(get(url, {**q, **data["continue"]})); todo += data["query"]["pages"]
    for p in todo:
        if not p.get("revisions"): continue
        w = clean(p["revisions"][0]["slots"]["main"]["content"])
        chunks = [(False, c) for c in re.split(r"\{\{\s*[Ee]pisode list", w)[1:]] + [(True, c) for c in re.split(r"\{\{\s*#invoke:\s*[Ee]pisode list", w)[1:]]
        for invoked, ch in chunks:
            ch = ch[:6000]
            tm = re.search(r"\|\s*(?:Title|RTitle)\s*=\s*([^\n|{]*)", ch); sm = re.search(r"\|\s*ShortSummary\s*=(.*?)(?=\n\s*\|\s*\w+\s*=|\Z)", ch, re.S)
            body = sm.group(1) if sm else ""; title = tm.group(1).strip().strip('"') if tm else ""
            m = RX.search(title + " ~ " + body)
            if not m: continue
            txt = title + " ~ " + body; txt = re.sub(r"\s+", " ", txt)
            m = RX.search(txt); a = max(0, m.start() - 220)
            s = series_name(p["title"]); hit = lookup(s, title) if title else []
            n += 1; k += bool(hit)
            h = hit[0] if hit else ("unknown", title, "unknown", "unknown", "unknown", "unknown")
            (later if invoked else first).append(json.dumps({"id": h[0], "n_match": len(hit), "series_id": h[3], "series": s, "season": h[4], "episode": h[5], "title": title, "imdb_title": h[1], "year": h[2], "page": p["title"], "text": txt[a:m.end() + 260]}, ensure_ascii=False) + "\n")
(O / "wiki_episodes.jsonl").write_text("".join(first + later))
print(n, "episodes named;", k, "matched to an IMDb episode")
