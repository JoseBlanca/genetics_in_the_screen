"""Merge all decisions into candidates.json and candidates.md.

Reads work/decisions/*.txt, work/wiki_works.txt, work/wiki_context.jsonl, work/wiki_episodes.jsonl,
work/subs_titles.jsonl, work/ours_context.jsonl, works/entries (ids only) and a SQLite copy of the IMDb tables
(scripts/imdb_db.py). Every id is looked up in the IMDb tables; an id that is not there is set apart in the list of exclusions.

Run: uv run scripts/build.py IMDB.sqlite
"""
import json, re, sqlite3, sys, urllib.parse
from collections import Counter, defaultdict
from pathlib import Path

R = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(R / "code"))
from webget import get  # noqa: E402

O = Path(__file__).resolve().parents[1]
W, D = O / "work", O / "work/decisions"
TECH = {"v": "in vitro fertilisation", "i": "artificial insemination", "g": "sperm or egg donation, sperm bank", "e": "embryo transfer, freezing, selection or mix-up; egg freezing", "s": "surrogacy", "w": "artificial womb", "c": "fertility clinic or treatment", "o": "other"}
ROLE = {"D": "drives the story", "S": "secondary strand", "M": "only mentioned", "U": "unclear"}
CERT = {"h": "high", "m": "medium", "l": "low"}
KIND = {"": "none", "nat": "surrogate without medical means", "fert": "infertility treatment, technique not named", "sf": "science fiction", "alien": "aliens or the supernatural", "animal": "animals", "clone": "cloning", "theft": "sperm taken or used without consent, or forced", "feigned": "false claim of a technique", "other": "other", "micro": "vertical micro-drama"}
NOT_FICTION = {"Documentary", "Reality-TV", "Talk-Show", "News", "Game-Show"}
RANK = {"our entries": 0, "Wikipedia pages": 1, "Wikipedia episode lists": 2, "single pages": 3, "subtitles": 4, "IMDb titles": 5}


def wiki_url(lang: str, title: str) -> str:
    return f"https://{lang}.wikipedia.org/wiki/{urllib.parse.quote(title.replace(' ', '_'), safe='()_,:!')}"


def rows(name: str, n: int):
    for line in (D / name).read_text(encoding="utf-8").splitlines():
        if line.strip():
            p = line.split("|")
            if len(p) != n: raise ValueError(f"{name}: {line}")
            yield p


db = sqlite3.connect(sys.argv[1])
def basics(i): return db.execute("select id,type,t,o,y,g,y2 from b where id=?", (i,)).fetchone()
def last_year(i, y, y2):
    """Last year of a series: the one IMDb gives, else that of its latest episode, else its first year."""
    if y2.isdigit(): return int(y2)
    ys = [int(r[0]) for r in db.execute("select b.y from e join b on b.id = e.id where e.s = ?", (i,)) if r[0].isdigit()]
    return max(ys + [int(y)])
def episode(i): return db.execute("select s,sn,en from e where id=?", (i,)).fetchone()

ours = {p.stem for p in (R / "works/entries").glob("tt*.json")}
pages, sents = defaultdict(list), {}
for line in (W / "wiki_context.jsonl").open(encoding="utf-8"):
    r = json.loads(line)
    for i in r["imdb"]:
        if r["sents"]: pages[i].append(wiki_url(r["lang"], r["title"])); sents.setdefault(i, " ".join(r["sents"][:2])[:500])
subs = {r["id"]: r for r in map(json.loads, (W / "subs_titles.jsonl").open(encoding="utf-8"))}
ctx = {r["id"]: r for r in map(json.loads, (W / "ours_context.jsonl").open(encoding="utf-8"))}
RX = re.compile(r"\bIVF\b|vitro|insemin|surroga|artificial (?:womb|uter)|sperm|egg (?:don|bank|freez)|donated egg|embryo|fertility (?:clin|treat|doc|spec|exp|cent)|test[- ]tube|incubat|hatcher|gestat|implant", re.I)
found = defaultdict(list)


def add(i, via, tech, role, cert, kind, desc, quote, sources):
    found[i].append({"via": via, "tech": [t for t in tech.split(",") if t], "role": role, "cert": cert, "kind": kind, "desc": desc, "quote": quote, "sources": sources})


keep = (W / "wiki_works.txt").read_text(encoding="utf-8").splitlines()
for f in ("wiki_a.txt", "wiki_b.txt", "wiki_c.txt"):
    for k, t, r, c, kd, d in rows(f, 6):
        i = keep[int(k) - 1].split("|")[0].strip("*")
        if not pages[i]: raise ValueError(f"no page for {i}")
        add(i, "Wikipedia pages", t, r, c, kd, d, sents[i], pages[i][:3])
eps = [json.loads(x) for x in (W / "wiki_episodes.jsonl").open(encoding="utf-8")]
for k, t, r, c, kd, d in rows("wiki_ep.txt", 6):
    e = eps[int(k)]
    if not e["id"]: raise ValueError(f"no id: row {k}")
    add(e["id"], "Wikipedia episode lists", t, r, c, kd, d, e["text"][:500], [wiki_url("en", e["page"])])
for f in ("manual.txt", "leads.txt"):
    for i, t, r, c, kd, d, u in rows(f, 7): add(i, "single pages", t, r, c, kd, d, "unknown", [u])
for i, t, r, c, kd, d in rows("subs.txt", 6):
    s = subs[i]
    if d.startswith("@"): d = "Known only from the subtitles, where one hears: " + " / ".join(f"“{x.strip()}”" for x in d[1:].split(" / "))
    add(i, "subtitles", t, r, c, kd, d, " / ".join(s["lines"][:3])[:500], [f"cache/opus/hits (subtitle {s['member']})" if s.get("member") else "cache/opus/hits"])
for i, t, r, c, kd, d in rows("ours.txt", 6):
    i = "tt" + i; x = ctx.get(i, {"entry": [], "dossier": []})
    q = [s for s in x["entry"] if RX.search(s)] or [re.sub(r"^[\s*\-|]+|\*\*", "", s) for s in x["dossier"] if RX.search(s)]
    add(i, "our entries", t, r, c, kd, d or (" ".join(q[:1]) if q else "unknown"), " ".join(q[:2])[:500] or "unknown", [f"works/entries/{i}.json", f"works/dossiers/{i}.md"])
for line in (D / "titles.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip(): continue
    t, ids = line.split("|")
    for i in ids.split():
        add(i, "IMDb titles", t.strip("*"), "U", "l", "micro" if t.endswith("*") else "", "Only the title is known; what happens is unknown.", "unknown", ["cache/imdb/title.basics.tsv.gz"])

out, excluded = [], []
for i, fs in found.items():
    b = basics(i)
    if not b:
        w = [l.split("|") for l in keep if l.startswith(i)]
        excluded.append({"imdb_id": i, "title": w[0][1] if w else "unknown", "year": w[0][2] if w else "unknown", "reason": "id not in the IMDb tables"}); print("NOT IN IMDB", excluded[-1], fs[0]["via"], fs[0]["desc"])
        continue
    fs.sort(key=lambda f: RANK[f["via"]])
    m, (_, typ, t, o, y, g, y2) = fs[0], b
    span = typ in ("tvSeries", "tvMiniSeries") and y.isdigit() and last_year(i, y, y2) - int(y) >= 8
    e = episode(i) if typ == "tvEpisode" else None
    sb = basics(e[0]) if e else None
    genres = [x for x in (g if g != r"\N" else (sb[5] if sb else "")).split(",") if x and x != r"\N"]
    bad = NOT_FICTION & (set(genres) | set((sb[5] if sb else "").split(",")))
    via = [f["via"] for f in fs]
    if i in pages and "Wikipedia pages" not in via and i in ours: via.append("Wikipedia pages")
    if i in subs and "subtitles" not in via: via.append("subtitles")
    x = {"imdb_id": i, "title": t, "original_title": o, "year": int(y) if y.isdigit() else "unknown", "type": typ,
         "year_note": "first year of a series that ran for eight years or more: the storyline may be much later" if span else "none",
         "series": sb[2] if sb else "not_applicable", "series_id": sb[0] if sb else "not_applicable",
         "season": ("unknown" if e[1] == r"\N" else e[1]) if e else "not_applicable", "episode": ("unknown" if e[2] == r"\N" else e[2]) if e else "not_applicable",
         "country": ["unknown"], "genres": genres or ["unknown"],
         "techniques": [TECH[k] for k in TECH if any(k in f["tech"] for f in fs[:2])], "role": ROLE[m["role"]], "what_happens": m["desc"],
         "source_sentence": m["quote"], "sources": list(dict.fromkeys(s for f in fs for s in f["sources"])), "found_by": list(dict.fromkeys(via)),
         "already_ours": i in ours, "series_already_ours": bool(sb and sb[0] in ours), "borderline_kind": KIND[m["kind"]], "certainty": CERT[m["cert"]]}
    if typ == "videoGame" or (bad and i not in ours): excluded.append({"imdb_id": i, "title": t, "year": x["year"], "reason": "video game" if typ == "videoGame" else ", ".join(sorted(bad))})
    else: out.append(x)

# countries of production from Wikidata, through the IMDb id; an episode takes those of its series
want = sorted({x["series_id"] if x["series_id"] != "not_applicable" else x["imdb_id"] for x in out}); land = defaultdict(list)
for k in range(0, len(want), 150):
    q = "SELECT ?i ?cLabel WHERE { VALUES ?i { " + " ".join(f'"{i}"' for i in want[k:k + 150]) + ' } ?w wdt:P345 ?i; wdt:P495 ?c. ?c rdfs:label ?cLabel. FILTER(LANG(?cLabel)="en") }'
    for r in json.loads(get("https://query.wikidata.org/sparql", {"format": "json", "query": q}))["results"]["bindings"]: land[r["i"]["value"]].append(r["cLabel"]["value"])
for x in out:
    c = land.get(x["series_id"] if x["series_id"] != "not_applicable" else x["imdb_id"])
    if c: x["country"] = sorted(set(c))
key = lambda x: (x["year"] if x["year"] != "unknown" else 9999, x["series"] if x["series"] != "not_applicable" else x["title"], x["imdb_id"])
out.sort(key=key)
if len({x["imdb_id"] for x in out}) != len(out): raise ValueError("duplicate ids")
def nulls(v): return v is None or v == "" or v == [] or (isinstance(v, dict) and any(nulls(z) for z in v.values())) or (isinstance(v, list) and any(nulls(z) for z in v))
if bad := [x["imdb_id"] for x in out if nulls(x)]: raise ValueError(f"empty values: {bad[:20]}")
(O / "candidates.json").write_text(json.dumps({"candidates": out, "excluded_not_fiction": sorted(excluded, key=lambda x: x["imdb_id"])}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

SHORT = {TECH[k]: v for k, v in {"v": "IVF", "i": "insemination", "g": "donor", "e": "embryo", "s": "surrogacy", "w": "artificial womb", "c": "clinic", "o": "other"}.items()}
def md(xs):
    r = ["| Year | Title | Type | Country | Technique | Role | What happens | Ours | Certainty | IMDb |", "|---|---|---|---|---|---|---|---|---|---|"]
    for x in xs:
        t = x["title"] + (f" ({x['original_title']})" if x["original_title"] != x["title"] else "")
        if x["series"] != "not_applicable": t = f"{x['series']}, {x['season']}x{x['episode']}: {t}"
        d = x["what_happens"] + (f" [{x['borderline_kind']}]" if x["borderline_kind"] != "none" else "")
        r.append("| " + " | ".join(str(c).replace("|", "/").replace("\n", " ") for c in (str(x["year"]) + ("+" if x["year_note"] != "none" else ""), t, x["type"], ", ".join(x["country"]), ", ".join(SHORT[k] for k in x["techniques"]), x["role"], d, "yes" if x["already_ours"] else ("series" if x["series_already_ours"] else "no"), x["certainty"], x["imdb_id"])) + " |")
    return "\n".join(r)
A = [x for x in out if x["role"] in (ROLE["D"], ROLE["S"])]; B = [x for x in out if x["role"] == ROLE["M"]]
C = [x for x in out if x["role"] == ROLE["U"] and x["found_by"][0] != "IMDb titles"]; E = [x for x in out if x["role"] == ROLE["U"] and x["found_by"][0] == "IMDb titles"]
(O / "candidates.md").write_text(f"""# Works of fiction with assisted reproduction: candidates

{len(out)} titles, by year. An episode is a title of its own. The full record of each (genres, sources, source sentence) is in `candidates.json`.
"Ours" says whether the title is already in the database ("series": the episode is not, its series is).
A "+" after the year marks a series that ran for eight years or more: the year is its first, and the storyline may be much later.

1. [Part of the story](#1-part-of-the-story) ({len(A)})
2. [Unclear how much it matters](#2-unclear-how-much-it-matters) ({len(C)})
3. [Only mentioned](#3-only-mentioned) ({len(B)})
4. [Known only by their title](#4-known-only-by-their-title) ({len(E)})

## 1. Part of the story

{md(A)}

## 2. Unclear how much it matters

{md(C)}

## 3. Only mentioned

{md(B)}

## 4. Known only by their title

{md(E)}
""", encoding="utf-8")
print(len(out), "candidates;", len(excluded), "excluded", Counter(x["reason"] for x in excluded)); print(Counter(x["role"] for x in out), sum(x["already_ours"] for x in out))
