"""Collect raw audience, budget and production data for every title.

Usage: uv run code/collect_success.py STEP [STEP ...]
Steps (each writes to source_data/success/):
    imdb       IMDb average rating and vote count           -> imdb_ratings.tsv
    wikidata   Wikidata item: sitelinks, budget, box office,
               companies, distributor, broadcaster, format,
               countries, release dates, external IDs        -> wikidata.json
    infobox    Budget / box-office lines of the English and
               Spanish Wikipedia infoboxes (raw text)        -> wikipedia_infobox.tsv
    viewers    Episode viewers from English Wikipedia
               episode tables (US Nielsen, UK BARB, ...)     -> tv_viewers.tsv
    pageviews  Monthly Wikipedia page views, all languages,
               July 2015 to last full month                  -> pageviews.tsv
    all        all of the above, in that order

Raw data only: values are kept as the source gives them. Missing values are
written as "not_found" (the source has no value) or "no_article" / "no_item"
(the source has nothing for the title), never left empty. Every request goes
through the cached downloader, so re-running is cheap.
"""

import csv
import gzip
import json
import re
import sys
import urllib.error
import urllib.parse
from datetime import date, datetime, timezone
from pathlib import Path

import mwparserfromhell

from fetch_posters import BATCH, NON_WIKIPEDIA, SEARCH_BATCH, TITLES_DIR, api, claim_values
from webget import download_file, get

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "source_data" / "success"
IMDB_RATINGS = ROOT / "cache" / "imdb" / "title.ratings.tsv.gz"
IMDB_RATINGS_URL = "https://datasets.imdbws.com/title.ratings.tsv.gz"
NOT_FOUND = "not_found"

# Wikidata properties kept. Items are stored as {"id", "label"}; quantities as
# {"amount", "currency"}; times as the Wikidata time string; plus qualifiers.
PROPS = {
    "P31": "instance_of",
    "P2130": "budget",
    "P2142": "box_office",
    "P272": "production_company",
    "P750": "distributor",
    "P449": "original_broadcaster",
    "P437": "distribution_format",
    "P495": "country_of_origin",
    "P577": "publication_date",
    "P1113": "number_of_episodes",
    "P2437": "number_of_seasons",
    "P4947": "tmdb_movie_id",
    "P4983": "tmdb_tv_id",
    "P480": "filmaffinity_id",
}
QUALIFIERS = {"P585": "point_in_time", "P3005": "valid_in_place", "P291": "place_of_publication",
              "P1932": "stated_as", "P518": "applies_to_part", "P805": "statement_is_subject_of"}

INFOBOX_FIELDS = {
    "en": {"budget": "budget", "gross": "box_office"},
    "es": {"presupuesto": "budget", "recaudación": "box_office", "recaudacion": "box_office"},
}


def entries() -> list[dict]:
    return [json.loads(p.read_text()) for p in sorted(TITLES_DIR.glob("*.json"))]


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def write_tsv(name: str, header: list[str], rows: list[list]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        for r in rows:
            w.writerow([NOT_FOUND if v in (None, "") else str(v).replace("\t", " ").replace("\n", " ") for v in r])
    print(f"wrote {OUT / name} ({len(rows)} rows)")


# ---------------------------------------------------------------- IMDb

def step_imdb() -> None:
    if not IMDB_RATINGS.exists():
        download_file(IMDB_RATINGS_URL, IMDB_RATINGS)
    wanted = {e["imdb_id"]: e["type"] for e in entries()}
    found = {}
    with gzip.open(IMDB_RATINGS, "rt") as fh:
        next(fh)
        for line in fh:
            tconst, rating, votes = line.rstrip("\n").split("\t")
            if tconst in wanted:
                found[tconst] = (rating, votes)
    stamp = datetime.fromtimestamp(IMDB_RATINGS.stat().st_mtime, timezone.utc).date().isoformat()
    rows = [[i, t, *found.get(i, (NOT_FOUND, NOT_FOUND)), stamp] for i, t in sorted(wanted.items())]
    write_tsv("imdb_ratings.tsv", ["imdb_id", "type", "average_rating", "num_votes", "dataset_date"], rows)
    print(f"  {len(found)}/{len(wanted)} titles have IMDb votes")


# ---------------------------------------------------------------- Wikidata

def wikidata_entities(imdb_ids: list[str]) -> dict[str, list[dict]]:
    """IMDb ID -> list of full Wikidata entities carrying that IMDb ID (P345)."""
    import time
    result: dict[str, list[dict]] = {}
    for i in range(0, len(imdb_ids), SEARCH_BATCH):
        chunk = imdb_ids[i:i + SEARCH_BATCH]
        for attempt in range(8):
            search = api("wikidata", {
                "action": "query", "list": "search", "srlimit": "max", "srprop": "",
                "srnamespace": "0", "srsearch": "haswbstatement:" + "|".join(f"P345={x}" for x in chunk),
            })
            if search.get("error", {}).get("code") not in ("cirrussearch-too-busy-error", "maxlag"):
                break
            time.sleep(20 * (attempt + 1))
        if "query" not in search:
            raise RuntimeError(f"Wikidata search failed: {json.dumps(search)[:300]}")
        qids = [hit["title"] for hit in search["query"]["search"]]
        for j in range(0, len(qids), BATCH):
            data = api("wikidata", {"action": "wbgetentities", "props": "sitelinks|claims",
                                    "ids": "|".join(qids[j:j + BATCH])})
            for entity in data["entities"].values():
                for imdb in claim_values(entity, "P345"):
                    if imdb in chunk:
                        result.setdefault(imdb, []).append(entity)
        if (i // SEARCH_BATCH) % 20 == 0:
            print(f"  wikidata {i + len(chunk)}/{len(imdb_ids)}", flush=True)
    return result


def labels(qids: set[str]) -> dict[str, str]:
    out, ids = {}, sorted(qids)
    for i in range(0, len(ids), 50):
        data = api("wikidata", {"action": "wbgetentities", "props": "labels", "languages": "en|es|mul",
                                "ids": "|".join(ids[i:i + 50])})
        for q, ent in data["entities"].items():
            lab = ent.get("labels", {})
            out[q] = (lab.get("en") or lab.get("mul") or lab.get("es") or {}).get("value", q)
    return out


def _value(snak: dict, refs: set[str]):
    if snak.get("snaktype") != "value":
        return snak.get("snaktype")  # "somevalue" / "novalue"
    dv = snak["datavalue"]
    v, t = dv["value"], dv["type"]
    if t == "wikibase-entityid":
        refs.add(v["id"])
        return {"id": v["id"]}
    if t == "quantity":
        unit = v.get("unit", "1").rsplit("/", 1)[-1]
        if unit.startswith("Q"):
            refs.add(unit)
        return {"amount": v["amount"].lstrip("+"), "currency": {"id": unit} if unit.startswith("Q") else unit}
    if t == "time":
        return v["time"].lstrip("+")
    return v


def _attach_labels(obj, names: dict[str, str]):
    if isinstance(obj, dict):
        if set(obj) == {"id"} and obj["id"] in names:
            return {"id": obj["id"], "label": names[obj["id"]]}
        return {k: _attach_labels(v, names) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_attach_labels(v, names) for v in obj]
    return obj


def step_wikidata() -> dict:
    ids = sorted(e["imdb_id"] for e in entries())
    found = wikidata_entities(ids)
    refs: set[str] = set()
    out = {}
    for imdb in ids:
        items = []
        for ent in found.get(imdb, []):
            sitelinks = {k[:-4].replace("_", "-"): v["title"] for k, v in ent.get("sitelinks", {}).items()
                         if k.endswith("wiki") and k[:-4] not in NON_WIKIPEDIA | {"abstract"}}
            item = {"qid": ent["id"], "wikipedia_sitelinks": len(sitelinks), "wikipedia_articles": sitelinks}
            for p, name in PROPS.items():
                vals = []
                for c in ent.get("claims", {}).get(p, []):
                    val = {"value": _value(c["mainsnak"], refs), "rank": c.get("rank", "normal")}
                    for q, qname in QUALIFIERS.items():
                        if q in c.get("qualifiers", {}):
                            val[qname] = [_value(s, refs) for s in c["qualifiers"][q]]
                    vals.append(val)
                item[name] = vals if vals else NOT_FOUND
            items.append(item)
        out[imdb] = items if items else "no_item"
    names = labels(refs)
    out = _attach_labels(out, names)
    OUT.mkdir(parents=True, exist_ok=True)
    doc = {"retrieved": now(), "source": "https://www.wikidata.org (items with IMDb ID P345)",
           "properties": PROPS, "titles": out}
    (OUT / "wikidata.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    n_items = sum(isinstance(v, list) for v in out.values())
    print(f"wrote {OUT / 'wikidata.json'}: {n_items}/{len(ids)} titles have a Wikidata item")
    for name in ("budget", "box_office", "production_company", "distributor", "original_broadcaster"):
        n = sum(isinstance(v, list) and any(it[name] != NOT_FOUND for it in v) for v in out.values())
        print(f"  {name}: {n}")
    return doc


def load_wikidata() -> dict:
    path = OUT / "wikidata.json"
    return json.loads(path.read_text()) if path.exists() else step_wikidata()


def articles(wd: dict, imdb: str) -> dict[str, str]:
    items = wd["titles"].get(imdb)
    if not isinstance(items, list):
        return {}
    merged: dict[str, str] = {}
    for it in items:
        for lang, title in it["wikipedia_articles"].items():
            merged.setdefault(lang, title)
    return merged


# ---------------------------------------------------------------- Wikipedia wikitext

def wikitext(lang: str, titles: list[str]) -> dict[str, tuple[str, str]]:
    """Requested title -> (final title after redirects, wikitext). Missing pages are left out."""
    out = {}
    for i in range(0, len(titles), 50):
        chunk = titles[i:i + 50]
        data = api(lang, {"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                          "redirects": "1", "titles": "|".join(chunk)})
        q = data.get("query", {})
        back = {t: t for t in chunk}
        for n in q.get("normalized", []):
            back[n["to"]] = back.get(n["from"], n["from"])
        for r in q.get("redirects", []):
            back[r["to"]] = back.get(r["from"], r["from"])
        for page in q.get("pages", []):
            if page.get("missing") or "revisions" not in page:
                continue
            text = page["revisions"][0]["slots"]["main"]["content"]
            out[back.get(page["title"], page["title"])] = (page["title"], text)
    return out


DATE_TEMPLATES = {"start date", "start date and age", "dts", "film date", "date"}


def _clean(value: str) -> str:
    """Infobox value as plain text: references and comments removed, templates kept as text."""
    value = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>|<!--.*?-->", "", value, flags=re.S)
    code = mwparserfromhell.parse(value)
    for tpl in code.filter_templates():
        if str(tpl.name).strip().lower() in DATE_TEMPLATES:
            parts = [str(p.value).strip() for p in tpl.params if not p.showkey][:3]
            if parts and parts[0].isdigit():
                iso = parts[0] + "".join(f"-{int(x):02d}" for x in parts[1:] if x.isdigit())
                try:
                    code.replace(tpl, iso)
                except ValueError:
                    pass
    return re.sub(r"\s+", " ", code.strip_code(normalize=True, collapse=True, keep_template_params=True)).strip() \
        or re.sub(r"\s+", " ", value).strip()


def step_infobox() -> None:
    wd = load_wikidata()
    ens = entries()
    rows = []
    for lang, fields in INFOBOX_FIELDS.items():
        want = {e["imdb_id"]: articles(wd, e["imdb_id"]).get(lang) for e in ens}
        pages = wikitext(lang, sorted({t for t in want.values() if t}))
        for imdb, title in sorted(want.items()):
            if not title:
                rows.append([imdb, lang, "no_article", "", "", "", ""])
                continue
            if title not in pages:
                rows.append([imdb, lang, title, "page_missing", "", "", ""])
                continue
            final, text = pages[title]
            got = False
            for tpl in mwparserfromhell.parse(text).filter_templates(recursive=False):
                name = str(tpl.name).strip().lower()
                if not (name.startswith("infobox") or name.startswith("ficha")):
                    continue
                for p in tpl.params:
                    key = str(p.name).strip().lower()
                    if key in fields and str(p.value).strip():
                        rows.append([imdb, lang, final, str(tpl.name).strip(), fields[key],
                                     _clean(str(p.value)), re.sub(r"\s+", " ", str(p.value)).strip()[:500]])
                        got = True
            if not got:
                rows.append([imdb, lang, final, "no_budget_or_box_office_field", "", "", ""])
    write_tsv("wikipedia_infobox.tsv",
              ["imdb_id", "lang", "article", "infobox", "field", "value_text", "value_wikitext"], rows)
    for lang in INFOBOX_FIELDS:
        for field in ("budget", "box_office"):
            n = len({r[0] for r in rows if r[1] == lang and r[4] == field})
            print(f"  {lang} {field}: {n} titles")


# ---------------------------------------------------------------- TV viewers

SEASON_RE = re.compile(r"\b(?:season|series|temporada)\s*(\d+)\b", re.I)
NUM_RE = re.compile(r"\d+")


def _season_from(text: str) -> str:
    m = SEASON_RE.search(text)
    return m.group(1) if m else ""


def _num(s: str) -> str:
    m = NUM_RE.search(s or "")
    return m.group(0) if m else ""


def _viewers_number(raw: str) -> str:
    m = re.search(r"\d+(?:[.,]\d+)?", raw)
    return m.group(0).replace(",", ".") if m else ""


def _parse_episode_tables(page_title: str, text: str) -> list[dict]:
    """Every {{Episode list}} row, with the season taken from the nearest heading or the page title."""
    rows = []
    season = _season_from(page_title)
    country, viewers_note = "", ""
    position: dict[str, int] = {}
    code = mwparserfromhell.parse(text)
    for node in code.ifilter(recursive=True):
        if isinstance(node, mwparserfromhell.nodes.Heading):
            s = _season_from(node.title.strip_code())
            if s:
                season = s
            continue
        if not isinstance(node, mwparserfromhell.nodes.Template):
            continue
        name = str(node.name).strip().lower().replace("_", " ")
        if name == "episode table":
            country = _clean(str(node.get("country").value)) if node.has("country") else ""
            # "viewers" is the column width; the header text sits in other viewers* parameters.
            viewers_note = "; ".join(f"{str(p.name).strip()}={_clean(str(p.value))}" for p in node.params
                                     if str(p.name).strip().lower().startswith("viewers")
                                     and str(p.name).strip().lower() != "viewers")
            continue
        if not name.startswith("episode list"):
            continue
        get_p = lambda k: str(node.get(k).value) if node.has(k) else ""  # noqa: E731
        position[season] = position.get(season, 0) + 1
        viewers_raw = get_p("Viewers")
        if not viewers_raw.strip():
            continue
        rows.append({
            "season": season, "position": str(position[season]), "overall": _num(get_p("EpisodeNumber")),
            "episode_number_text": _clean(get_p("EpisodeNumber")),
            "in_season": _num(get_p("EpisodeNumber2")),
            "title": _clean(get_p("Title")), "air_date": _clean(get_p("OriginalAirDate")),
            "viewers_text": _clean(viewers_raw), "viewers_number": _viewers_number(_clean(viewers_raw)),
            "table_country": country, "table_viewers_header": viewers_note,
        })
    return rows


def _base(article: str) -> str:
    return re.sub(r"\s*\([^)]*\)$", "", article)


def _season_names(article: str, n_seasons: int) -> list[str]:
    """Usual names of season pages: "X season 3", "X (season 3)", "X series 3" (UK)."""
    base, out = _base(article), []
    for n in range(1, n_seasons + 1):
        for b in dict.fromkeys([base, article]):
            out += [f"{b} season {n}", f"{b} (season {n})", f"{b} series {n}", f"{b} (series {n})"]
    return out


def _candidate_pages(article: str, text: str) -> list[str]:
    """Episode-list and season pages of this series, linked or transcluded ({{:Page}}) from a page."""
    base = _base(article).lower()
    cands = [f"List of {_base(article)} episodes", f"List of {article} episodes"]
    code = mwparserfromhell.parse(text)
    titles = [str(link.title) for link in code.filter_wikilinks()]
    titles += [str(t.name).strip()[1:] for t in code.filter_templates() if str(t.name).strip().startswith(":")]
    for t in titles:
        t = t.split("#")[0].strip()
        if t and base in t.lower() and (t.startswith("List of") and "episodes" in t or SEASON_RE.search(t)):
            cands.append(t)
    return list(dict.fromkeys(cands))


def step_viewers() -> None:
    wd = load_wikidata()
    ens = entries()
    series = {e["imdb_id"]: e["title"]["original"] for e in ens if e["type"] == "series"}
    ours: dict[tuple[str, str, str], str] = {}
    for e in ens:
        if e["type"] == "episode" and isinstance(e["episode"], dict):
            ep = e["episode"]
            series.setdefault(ep["series_imdb_id"], ep["series_title"])
            ours[(ep["series_imdb_id"], str(ep["season"]), str(ep["number"]))] = e["imdb_id"]
    # Series with no Wikidata entry of their own (series of an episode) need their item too.
    missing = sorted(s for s in series if s not in wd["titles"])
    extra = wikidata_entities(missing) if missing else {}
    en_title: dict[str, str] = {}
    for s in series:
        art = articles(wd, s).get("en")
        if not art:
            for ent in extra.get(s, []):
                art = ent.get("sitelinks", {}).get("enwiki", {}).get("title") or art
        if art:
            en_title[s] = art
    mains = wikitext("en", sorted(set(en_title.values())))
    # Second round: episode-list and season pages, then the pages those list.
    seen: dict[str, tuple[str, str]] = {t: v for t, v in mains.items()}
    pages_of: dict[str, list[str]] = {}
    seasons_needed: dict[str, int] = {}
    for (s, season, _), _ep in ours.items():
        seasons_needed[s] = max(seasons_needed.get(s, 0), int(season) if season.isdigit() else 0)
    for s in en_title:
        items = wd["titles"].get(s)
        for it in items if isinstance(items, list) else []:
            for v in it["number_of_seasons"] if isinstance(it["number_of_seasons"], list) else []:
                amount = v["value"].get("amount", "0") if isinstance(v["value"], dict) else "0"
                seasons_needed[s] = max(seasons_needed.get(s, 0), min(60, int(float(amount))))
    for s, art in en_title.items():
        pages_of[s] = [art] if art in mains else []
    guesses = {g: s for s, art in en_title.items() for g in _season_names(art, seasons_needed.get(s, 0))}
    found = wikitext("en", sorted(g for g in guesses if g not in seen))
    seen.update(found)
    for g, s in guesses.items():
        if g in found and all(seen[p][0] != found[g][0] for p in pages_of[s]):
            pages_of[s].append(g)
    for depth in range(2):
        wanted: dict[str, list[str]] = {}
        for s in en_title:
            for p in list(pages_of[s]):
                for c in _candidate_pages(en_title[s], seen[p][1]):
                    if c not in pages_of[s]:
                        wanted.setdefault(c, []).append(s)
        new = wikitext("en", sorted(c for c in wanted if c not in seen))
        seen.update(new)
        for c, ss in wanted.items():
            if c in seen:
                for s in ss:
                    final = seen[c][0]
                    if c not in pages_of[s] and all(seen[p][0] != final for p in pages_of[s]):
                        pages_of[s].append(c)
    rows = []
    matched = set()
    for s in sorted(series):
        if s not in en_title:
            rows.append([s, series[s], "no_article"] + [""] * 11 + ["not_ours", "not_ours"])
            continue
        got = []
        for p in pages_of[s]:
            final, text = seen[p]
            for r in _parse_episode_tables(final, text):
                got.append((final, r))
        dedup = {}
        for final, r in got:
            dedup.setdefault((r["season"], r["in_season"] or r["overall"], r["title"]), (final, r))
        if not dedup:
            rows.append([s, series[s], en_title[s], "no_viewers_in_episode_tables"] + [""] * 10 + ["not_ours",
                         "not_ours"])
            continue
        for final, r in dedup.values():
            # Match our episodes by in-season number; tables without one (e.g. Blake's 7) by the
            # row's position within its season, which assumes the table lists every episode in order.
            ep, how = None, "not_ours"
            if r["season"] and r["in_season"]:
                ep, how = ours.get((s, r["season"], r["in_season"])), "episode_number"
            elif r["season"]:
                ep, how = ours.get((s, r["season"], r["position"])), "position_in_season"
            if ep:
                matched.add(ep)
            rows.append([s, series[s], final, r["season"] or NOT_FOUND, r["in_season"] or NOT_FOUND,
                         r["overall"] or NOT_FOUND, r["episode_number_text"] or NOT_FOUND, r["position"],
                         r["title"], r["air_date"], r["viewers_text"],
                         r["viewers_number"] or NOT_FOUND, r["table_country"] or NOT_FOUND,
                         r["table_viewers_header"] or NOT_FOUND, ep or "not_ours", how if ep else "not_ours"])
    write_tsv("tv_viewers.tsv",
              ["series_imdb_id", "series_title", "page", "season", "episode_in_season", "episode_overall",
               "episode_number_text", "position_in_season", "episode_title", "air_date", "viewers_text",
               "viewers_number", "table_country", "table_viewers_header", "our_episode_imdb_id", "match_method"],
              rows)
    n_series = len({r[0] for r in rows if r[11] not in (NOT_FOUND, "")})
    print(f"  {n_series}/{len(series)} series with viewer figures; {len(matched)}/{len(ours)} of our episodes matched")


# ---------------------------------------------------------------- page views

def _get_retrying(url: str, attempts: int = 4) -> list:
    """Page-view items of one article; network timeouts are retried with a growing pause."""
    import time
    for attempt in range(attempts):
        try:
            return json.loads(get(url)).get("items", [])
        except urllib.error.HTTPError:
            raise
        except OSError:  # timeouts, resets, DNS and other network failures
            if attempt == attempts - 1:
                raise
            time.sleep(30 * (attempt + 1))
    return []


def step_pageviews() -> None:
    wd = load_wikidata()
    first = "2015070100"
    today = date.today()
    last_month_end = date(today.year, today.month, 1).toordinal() - 1
    end = date.fromordinal(last_month_end).strftime("%Y%m%d") + "00"
    todo = []
    for e in entries():
        for lang, title in sorted(articles(wd, e["imdb_id"]).items()):
            todo.append((e["imdb_id"], lang, title))
    print(f"  {len(todo)} articles")
    rows = []
    for n, (imdb, lang, title) in enumerate(todo, 1):
        # Wikidata still uses the old code of the Taraskievica Belarusian edition.
        project = f"{'be-tarask' if lang == 'be-x-old' else lang}.wikipedia.org"
        url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
               f"{project}/all-access/user/{urllib.parse.quote(title.replace(' ', '_'), safe='')}"
               f"/monthly/{first}/{end}")
        try:
            items = _get_retrying(url)
        except OSError as exc:
            if isinstance(exc, urllib.error.HTTPError):
                if exc.code in (429, 503):
                    raise
                rows.append([imdb, lang, title, NOT_FOUND if exc.code == 404 else f"http_error_{exc.code}", 0])
            else:
                rows.append([imdb, lang, title, "network_error", 0])
            continue
        if not items:
            rows.append([imdb, lang, title, NOT_FOUND, 0])
        for it in items:
            rows.append([imdb, lang, title, it["timestamp"][:6], it["views"]])
        if n % 200 == 0:
            print(f"  pageviews {n}/{len(todo)}", flush=True)
    write_tsv("pageviews.tsv", ["imdb_id", "lang", "article", "month", "views"], rows)


STEPS = {"imdb": step_imdb, "wikidata": step_wikidata, "infobox": step_infobox,
         "viewers": step_viewers, "pageviews": step_pageviews}


def main(argv: list[str]) -> int:
    steps = list(STEPS) if argv == ["all"] else argv
    if not steps or any(s not in STEPS for s in steps):
        print(__doc__)
        return 2
    for s in steps:
        print(f"== {s}", flush=True)
        STEPS[s]()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
