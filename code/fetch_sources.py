"""Download source texts for building dossiers (a local cache, not committed).

Usage:
    uv run code/fetch_sources.py [IMDB_ID ...] [--force]

For each title (all entries if no IDs are given) writes plain-text files to
works/sources/<imdb_id>/:
    wikipedia_<lang>.txt   full article: English, Spanish, and the longest
                           other-language article (episodes: the episode's article)
    fandom_<n>.txt         Fandom wiki articles linked from Wikidata (P6262)
    web_<n>.txt            pages the description agents cited as sources
    manifest.json          URL and size of every file
Existing folders are skipped unless --force is given. Requests are polite and
identify the project, as in fetch_posters.py.
"""

import argparse
import json
import sys
import urllib.error
import urllib.parse
from pathlib import Path

from fetch_posters import TITLES_DIR, api, wikidata
from webget import get, html_to_text

ROOT = Path(__file__).resolve().parent.parent
SOURCES_DIR = ROOT / "works" / "sources"
MAX_WEB_CHARS = 30_000
EXTRA_LANGS = ["de", "fr", "it", "pt", "ja", "ko", "zh", "ru", "nl", "sv", "pl", "ca"]


def wikipedia_text(lang: str, title: str) -> str:
    data = api(lang, {"action": "query", "prop": "extracts", "explaintext": "1", "redirects": "1",
                      "titles": title})
    pages = data.get("query", {}).get("pages", [])
    return pages[0].get("extract", "") if pages else ""


def fandom_text(fandom_id: str) -> tuple[str, str]:
    """P6262 value like 'memory-alpha:Space_Seed_(episode)' or 'de.memory-alpha:...' -> (url, text)."""
    wiki, _, article = fandom_id.partition(":")
    lang, _, name = wiki.rpartition(".")
    base = f"https://{name}.fandom.com" + (f"/{lang}" if lang else "")
    data = json.loads(get(f"{base}/api.php", {"action": "parse", "page": article, "prop": "text",
                                               "format": "json", "formatversion": "2", "redirects": "1"}))
    html = data.get("parse", {}).get("text", "")
    return f"{base}/wiki/{article}", html_to_text(html)


def web_text(url: str) -> str:
    return html_to_text(get(url, retries=1).decode("utf-8", errors="replace"))[:MAX_WEB_CHARS]


def cited_urls(entry: dict) -> list[str]:
    urls = []
    for field in ("plot", "genetics_summary"):
        v = entry[field].get("en")
        if isinstance(v, dict):
            urls += [u for u in v.get("sources", []) if u not in urls]
    return urls


def fetch_one(entry: dict, wd: dict) -> list[dict]:
    imdb_id = entry["imdb_id"]
    out = SOURCES_DIR / imdb_id
    out.mkdir(parents=True, exist_ok=True)
    manifest = []

    def save(name: str, url: str, text: str):
        if len(text) < 200:  # stubs and errors are not worth keeping
            return
        (out / name).write_text(text, encoding="utf-8")
        manifest.append({"file": name, "url": url, "chars": len(text)})

    articles = wd.get("articles", {})
    for lang in ["en", "es"]:
        if lang in articles:
            title = articles[lang]
            save(f"wikipedia_{lang}.txt", f"https://{lang}.wikipedia.org/wiki/{urllib.parse.quote(title.replace(' ', '_'))}",
                 wikipedia_text(lang, title))
    others = [(lang, articles[lang]) for lang in EXTRA_LANGS if lang in articles]
    best = max(((lang, t, wikipedia_text(lang, t)) for lang, t in others[:3]), key=lambda x: len(x[2]), default=None)
    if best and len(best[2]) > 2000:
        lang, title, text = best
        save(f"wikipedia_{lang}.txt", f"https://{lang}.wikipedia.org/wiki/{urllib.parse.quote(title.replace(' ', '_'))}", text)
    for n, fid in enumerate(wd.get("fandom", [])[:2], 1):
        try:
            url, text = fandom_text(fid)
            save(f"fandom_{n}.txt", url, text)
        except (urllib.error.URLError, ValueError, KeyError) as exc:
            print(f"    fandom {fid}: {exc}", flush=True)
    wiki_urls = {m["url"] for m in manifest}
    n = 0
    for url in cited_urls(entry):
        if urllib.parse.unquote(url) in {urllib.parse.unquote(u) for u in wiki_urls}:
            continue  # already have this Wikipedia article via the API
        try:
            text = web_text(url)
        except (urllib.error.URLError, ValueError, TimeoutError, OSError) as exc:
            print(f"    web {url[:80]}: {exc}", flush=True)
            continue
        n += 1
        save(f"web_{n}.txt", url, text)
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def candidate_entries(path: Path) -> list[dict]:
    """Minimal entries for candidate titles not yet in the database (e.g. runs/archive/discovery_pass3/candidates.json).

    Each candidate needs imdb_id, title, original_title, year, type, source, and for episodes series_title,
    season and episode. Candidates without a verified IMDb ID use their "key" as the folder name.
    """
    entries = []
    for c in json.loads(path.read_text(encoding="utf-8")):
        imdb_id = c["imdb_id"] if c["imdb_id"].startswith("tt") else c["key"]
        src = {"sources": [c["source"]]} if c.get("source") else {}
        entries.append({
            "imdb_id": imdb_id, "year": c["year"], "type": c["type"],
            "title": {"en": c["title"], "original": c.get("original_title", c["title"])},
            "episode": ({"series_title": c["series_title"], "season": c["season"], "number": c["episode"]}
                        if c["type"] == "episode" else "not_applicable"),
            "plot": {"en": src}, "genetics_summary": {"en": {}},
        })
    return entries


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--candidates", type=Path, metavar="FILE",
                        help="fetch for candidate titles in FILE instead of database entries")
    args = parser.parse_args()

    entries = (candidate_entries(args.candidates) if args.candidates
               else [json.loads(p.read_text()) for p in sorted(TITLES_DIR.glob("*.json"))])
    if args.ids:
        entries = [e for e in entries if e["imdb_id"] in args.ids]
    if not args.force:
        entries = [e for e in entries if not (SOURCES_DIR / e["imdb_id"] / "manifest.json").exists()]
    if not entries:
        print("Nothing to do.")
        return 0
    # Episodes: use the episode's own Wikidata item (its article and fandom page), not the series'.
    wd = wikidata({e["imdb_id"] for e in entries if e["imdb_id"].startswith("tt")})
    for i, e in enumerate(entries, 1):
        manifest = fetch_one(e, wd.get(e["imdb_id"], {}))
        total = sum(m["chars"] for m in manifest)
        print(f"[{i}/{len(entries)}] {e['imdb_id']} {e['title']['en']}: "
              f"{', '.join(m['file'] for m in manifest) or 'nothing'} ({total:,} chars)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
