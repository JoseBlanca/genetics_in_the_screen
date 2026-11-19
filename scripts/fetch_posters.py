"""Download posters from Wikipedia / Wikimedia Commons and store small WebP versions.

Usage:
    uv run scripts/fetch_posters.py [IMDB_ID ...]

For every entry whose image is "pending" (or only the given IDs, whatever
their current image):

    IMDb ID -> Wikidata item, then the first of these that yields an image:
      1. the English Wikipedia article's main image (normally the infobox poster);
      2. the Spanish Wikipedia article's main image;
      3. the item's Wikidata "film poster" (P3383), a Commons file;
      4. the main image of the article in other Wikipedias (LANG_FALLBACK
         order first, then the rest alphabetically).

Episodes use their series' poster. The image is resized to fit within
342x513 px (never upscaled), saved as data/images/<imdb_id>.webp, and the
entry's "image" field is filled with reviewed "no". Entries without a poster
stay "pending". Other-language fallbacks can pick a non-poster image (an
actor photo, a still), so results must be checked visually.

Posters are copyrighted and are used under the educational, non-commercial
exception; source_page records the file description page of each one.

Wikimedia etiquette (https://wikitech.wikimedia.org/wiki/Robot_policy and
https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy):
a descriptive bot User-Agent, one request at a time, a pause between requests,
only standard thumbnail sizes (via the imageinfo API, never a hand-built
thumbnail URL) or originals, and Retry-After is honoured on 429/503.
"""

import io
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TITLES_DIR = ROOT / "data" / "titles"
IMAGES_DIR = ROOT / "data" / "images"
MAX_SIZE = (342, 513)
WEBP_QUALITY = 80
# One of Wikimedia's standard thumbnail widths (20, 40, 60, 120, 250, 330, 500,
# 960, ...). The API returns the original instead when it is narrower.
THUMB_WIDTH = 500
USER_AGENT = (
    "FilmAndGeneticsPosterBot/0.2 (educational non-commercial database of films about "
    f"genetics; fetches one poster per title) Python-urllib/{sys.version_info[0]}.{sys.version_info[1]}"
)
API_DELAY = 1.0       # seconds between API requests (policy: < 5/s, 1 concurrent)
DOWNLOAD_DELAY = 2.0  # seconds between media downloads
MAX_RETRIES = 5
NON_WIKIPEDIA = {"commons", "species", "meta", "mediawiki", "wikidata", "sources", "outreach",
                 "incubator", "wikimania", "wikifunctions"}
LANG_FALLBACK = ["fr", "de", "it", "pt", "ca", "nl", "sv", "pl", "ru", "ja", "ko", "zh"]


def get(url: str, params: dict | None = None, delay: float = API_DELAY) -> bytes:
    """GET with a polite pause afterwards; honours Retry-After on 429/503."""
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    for attempt in range(MAX_RETRIES):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = resp.read()
            time.sleep(delay)
            return body
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 503) or attempt == MAX_RETRIES - 1:
                raise
            retry_after = exc.headers.get("Retry-After", "")
            wait = int(retry_after) if retry_after.isdigit() else 30 * (attempt + 1)
            print(f"    HTTP {exc.code}; waiting {wait} s as asked (Retry-After)", flush=True)
            time.sleep(wait + 1)
    raise AssertionError("unreachable")


def api(lang: str, params: dict) -> dict:
    base = "https://commons.wikimedia.org" if lang == "commons" else f"https://{lang}.wikipedia.org"
    return json.loads(get(f"{base}/w/api.php", {"format": "json", "formatversion": "2", **params}))


def claim_values(entity: dict, prop: str) -> list[str]:
    return [c["mainsnak"]["datavalue"]["value"] for c in entity.get("claims", {}).get(prop, [])
            if c["mainsnak"].get("snaktype") == "value"]


def wikidata(imdb_ids: set[str]) -> dict[str, dict]:
    """IMDb ID -> {"articles": {lang: title}, "posters": [Commons file names]}.

    Uses the Wikidata Action API (search by haswbstatement, then wbgetentities),
    50 IDs per request, instead of the query service, which throttles hard.
    """
    result: dict[str, dict] = {}
    ids = sorted(imdb_ids)
    for i in range(0, len(ids), 50):
        chunk = ids[i:i + 50]
        search = json.loads(get("https://www.wikidata.org/w/api.php", {
            "action": "query", "format": "json", "formatversion": "2", "list": "search",
            "srlimit": "max", "srprop": "", "srnamespace": "0",
            "srsearch": "haswbstatement:" + "|".join(f"P345={x}" for x in chunk),
        }))
        qids = [hit["title"] for hit in search["query"]["search"]]
        for j in range(0, len(qids), 50):
            data = json.loads(get("https://www.wikidata.org/w/api.php", {
                "action": "wbgetentities", "format": "json", "props": "sitelinks|claims",
                "ids": "|".join(qids[j:j + 50]),
            }))
            for entity in data["entities"].values():
                articles = {key[:-4].replace("_", "-"): link["title"]
                            for key, link in entity.get("sitelinks", {}).items()
                            if key.endswith("wiki") and key[:-4] not in NON_WIKIPEDIA}
                for imdb in claim_values(entity, "P345"):
                    if imdb in chunk:
                        entry = result.setdefault(imdb, {"articles": {}, "posters": []})
                        entry["articles"] = {**articles, **entry["articles"]}
                        entry["posters"] += [p for p in claim_values(entity, "P3383")
                                             if p not in entry["posters"]]
    return result


def page_image(lang: str, title: str) -> str | None:
    """File name of the article's main image (pageimages, any licence), or None."""
    data = api(lang, {"action": "query", "redirects": "1", "prop": "pageimages",
                      "piprop": "name", "pilicense": "any", "titles": title})
    pages = data.get("query", {}).get("pages", [])
    return pages[0].get("pageimage") if pages else None


def image_info(lang: str, file_name: str) -> tuple[str, str] | None:
    """(download URL at a standard size or original, file description page)."""
    data = api(lang, {"action": "query", "prop": "imageinfo", "titles": f"File:{file_name}",
                      "iiprop": "url|size|mime", "iiurlwidth": str(THUMB_WIDTH)})
    pages = data.get("query", {}).get("pages", [])
    if not pages or not pages[0].get("imageinfo"):
        return None
    info = pages[0]["imageinfo"][0]
    if not info.get("mime", "").startswith("image/"):
        return None
    url = info.get("thumburl") or info["url"]
    return url, info["descriptionurl"]


def candidates(wd: dict) -> list[tuple[str, str]]:
    """(wiki, article title or Commons file) in the order they are tried."""
    articles = wd.get("articles", {})
    out = [(lang, articles[lang]) for lang in ("en", "es") if lang in articles]
    out += [("commons-file", name) for name in wd.get("posters", [])]
    others = [lang for lang in LANG_FALLBACK if lang in articles]
    others += sorted(lang for lang in articles if lang not in others and lang not in ("en", "es"))
    out += [(lang, articles[lang]) for lang in others]
    return out


def find_image(wd: dict) -> tuple[str, str] | None:
    for wiki, name in candidates(wd):
        try:
            if wiki == "commons-file":
                info = image_info("commons", name)
            else:
                file_name = page_image(wiki, name)
                info = image_info(wiki, file_name) if file_name else None
        except urllib.error.URLError as exc:  # e.g. a wiki code without its own domain
            print(f"    skipped {wiki}:{name}: {exc}", flush=True)
            continue
        if info:
            return info
    return None


def save_webp(raw: bytes, dest: Path) -> tuple[int, int]:
    img = Image.open(io.BytesIO(raw))
    img = img.convert("RGBA" if img.mode in ("RGBA", "LA", "P") else "RGB")
    if img.mode == "RGBA":  # flatten transparency onto white
        bg = Image.new("RGB", img.size, "white")
        bg.paste(img, mask=img.getchannel("A"))
        img = bg
    img.thumbnail(MAX_SIZE, Image.Resampling.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    img.save(dest, "WEBP", quality=WEBP_QUALITY, method=6)
    return img.size


def main(argv: list[str]) -> int:
    entries = {}
    for path in sorted(TITLES_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if (argv and data["imdb_id"] in argv) or (not argv and data["image"] == "pending"):
            entries[data["imdb_id"]] = (path, data)
    if not entries:
        print("Nothing to do.")
        return 0

    def poster_id(data: dict) -> str:
        return data["episode"]["series_imdb_id"] if data["type"] == "episode" else data["imdb_id"]

    wd = wikidata({poster_id(d) for _, d in entries.values()})
    done: dict[str, tuple[bytes, str]] = {}  # poster_id -> (raw image, source page)
    found, missing = 0, []
    for imdb_id, (path, data) in entries.items():
        pid = poster_id(data)
        try:
            if pid not in done:
                info = find_image(wd.get(pid, {}))
                if info:
                    done[pid] = (get(info[0], delay=DOWNLOAD_DELAY), info[1])
            if pid not in done:
                langs = sorted(wd.get(pid, {}).get("articles", {})) or "none"
                missing.append(f"{imdb_id} {data['title']['original']} (no image; articles: {langs})")
                continue
            raw, source_page = done[pid]
            width, height = save_webp(raw, IMAGES_DIR / f"{imdb_id}.webp")
        except (urllib.error.URLError, OSError, ValueError) as exc:
            missing.append(f"{imdb_id} {data['title']['original']} (error: {exc})")
            continue
        data["image"] = {"file": f"images/{imdb_id}.webp", "width": width, "height": height,
                         "source_page": source_page, "reviewed": "no"}
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        found += 1
        print(f"ok  {imdb_id} {data['title']['original']}  {width}x{height}  {source_page}", flush=True)

    print(f"\n{found}/{len(entries)} posters saved; {len(missing)} not found:")
    for m in missing:
        print(f"  - {m}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
