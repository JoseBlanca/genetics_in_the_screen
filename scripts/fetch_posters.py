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

Wikimedia etiquette
-------------------
https://wikitech.wikimedia.org/wiki/Robot_policy,
https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy and
https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits:

- A descriptive bot User-Agent. The policy asks for contact information (an
  email or a URL); without it the client is in the "unidentified" tier, about
  10 requests per minute, and upload.wikimedia.org answers 429 to anything
  faster. Set FILM_GENETICS_BOT_CONTACT to a URL or email of the project to be
  a compliant client, which allows a much shorter pause between requests.
- One request at a time, a pause before every request (API and media alike),
  and Retry-After is honoured on 429/503.
- API queries are batched (50 titles per request) to keep the request count low.
- Only API-provided thumbnails at a standard width (500 px) or originals are
  downloaded, never a hand-built thumbnail URL.
"""

import io
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

from update_entry import UpdateError, update_entry

ROOT = Path(__file__).resolve().parent.parent
TITLES_DIR = ROOT / "data" / "titles"
IMAGES_DIR = ROOT / "data" / "images"
MAX_SIZE = (342, 513)
WEBP_QUALITY = 80
# One of Wikimedia's standard thumbnail widths (20, 40, 60, 120, 250, 330, 500,
# 960, ...). The API returns the original instead when it is narrower.
THUMB_WIDTH = 500
# Contact URL approved by the project owner for Wikimedia's User-Agent policy.
CONTACT = os.environ.get("FILM_GENETICS_BOT_CONTACT", "https://jblanca.net/movies/").strip()
USER_AGENT = (
    "FilmAndGeneticsPosterBot/0.3 (educational non-commercial database of films about genetics"
    + (f"; {CONTACT}" if CONTACT else "")
    + f") Python-urllib/{sys.version_info[0]}.{sys.version_info[1]}"
)
# Seconds between consecutive requests of any kind: 6.5 s keeps an unidentified
# client under 10 requests/minute; a compliant one (with contact) may go faster.
REQUEST_INTERVAL = 2.0 if CONTACT else 6.5
MAX_RETRIES = 5
BATCH = 50
# CirrusSearch rejects queries over 300 characters: ~16 characters per P345 clause.
SEARCH_BATCH = 15
NON_WIKIPEDIA = {"commons", "species", "meta", "mediawiki", "wikidata", "sources", "outreach",
                 "incubator", "wikimania", "wikifunctions"}
LANG_FALLBACK = ["fr", "de", "it", "pt", "ca", "nl", "sv", "pl", "ru", "ja", "ko", "zh"]

_last_request = 0.0
# Pause before each image download (upload/thumb.wikimedia.org). Unidentified
# clients get far less there than on the APIs, so it starts slower and grows
# on every 429.
MEDIA_HOSTS = {"upload.wikimedia.org", "thumb.wikimedia.org"}
_media_interval = REQUEST_INTERVAL if CONTACT else 15.0


def get(url: str, params: dict | None = None, retries: int = MAX_RETRIES) -> bytes:
    """Polite GET: one at a time, REQUEST_INTERVAL apart, honouring Retry-After."""
    global _last_request
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    global _media_interval
    media = urllib.parse.urlparse(url).hostname in MEDIA_HOSTS
    for attempt in range(retries):
        interval = max(REQUEST_INTERVAL, _media_interval) if media else REQUEST_INTERVAL
        time.sleep(max(0.0, _last_request + interval - time.monotonic()))
        _last_request = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if media and exc.code == 429:  # media servers throttle unidentified clients hard
                _media_interval = min(120.0, _media_interval * 1.5)
            if exc.code not in (429, 503) or attempt == retries - 1:
                raise
            retry_after = exc.headers.get("Retry-After", "")
            wait = int(retry_after) if retry_after.isdigit() else 60 * (attempt + 1)
            shown = url if params is None else urllib.parse.urlparse(url).hostname
            print(f"    HTTP {exc.code} from {shown[:160]}; waiting {wait} s (Retry-After)", flush=True)
            time.sleep(wait + 1)
    raise AssertionError("unreachable")


def api(site: str, params: dict) -> dict:
    """Action API call; site is a Wikipedia language code, "commons" or "wikidata"."""
    host = {"commons": "commons.wikimedia.org", "wikidata": "www.wikidata.org"}.get(
        site, f"{site}.wikipedia.org")
    return json.loads(get(f"https://{host}/w/api.php",
                          {"format": "json", "formatversion": "2", **params}))


def claim_values(entity: dict, prop: str) -> list[str]:
    return [c["mainsnak"]["datavalue"]["value"] for c in entity.get("claims", {}).get(prop, [])
            if c["mainsnak"].get("snaktype") == "value"]


def wikidata(imdb_ids: set[str]) -> dict[str, dict]:
    """IMDb ID -> {"articles": {lang: title}, "posters": [Commons file names]}.

    Uses the Wikidata Action API (search by haswbstatement, then wbgetentities)
    rather than the query service, which throttles bursts very hard.
    """
    result: dict[str, dict] = {}
    ids = sorted(imdb_ids)
    for i in range(0, len(ids), SEARCH_BATCH):
        chunk = ids[i:i + SEARCH_BATCH]
        for attempt in range(8):
            search = api("wikidata", {
                "action": "query", "list": "search", "srlimit": "max", "srprop": "",
                "srnamespace": "0", "srsearch": "haswbstatement:" + "|".join(f"P345={x}" for x in chunk),
            })
            busy = search.get("error", {}).get("code") in ("cirrussearch-too-busy-error", "maxlag")
            if not busy:
                break
            print(f"    Wikidata search busy; retrying in {20 * (attempt + 1)} s", flush=True)
            time.sleep(20 * (attempt + 1))
        if "query" not in search:
            raise RuntimeError(f"Wikidata search failed: {json.dumps(search)[:300]}")
        qids = [hit["title"] for hit in search["query"]["search"]]
        for j in range(0, len(qids), BATCH):
            data = api("wikidata", {"action": "wbgetentities", "props": "sitelinks|claims",
                                    "ids": "|".join(qids[j:j + BATCH])})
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


def file_page(site: str, thumb_url: str, file_name: str) -> str:
    """Description page of a file: on Commons if it is hosted there, else on the wiki."""
    host = ("commons.wikimedia.org" if "/wikipedia/commons/" in thumb_url
            else f"{site}.wikipedia.org")
    return f"https://{host}/wiki/File:{urllib.parse.quote(file_name.replace(' ', '_'))}"


def page_images(site: str, titles: list[str]) -> dict[str, tuple[str, str]]:
    """Article (or Commons "File:" page) title -> (thumbnail URL, file page), batched."""
    found: dict[str, tuple[str, str]] = {}
    for i in range(0, len(titles), BATCH):
        chunk = titles[i:i + BATCH]
        data = api(site, {"action": "query", "redirects": "1", "prop": "pageimages",
                          "piprop": "thumbnail|name", "pithumbsize": str(THUMB_WIDTH),
                          "pilicense": "any", "titles": "|".join(chunk)})
        query = data.get("query", {})
        final = {t: t for t in chunk}
        for key in ("normalized", "redirects"):
            for m in query.get(key, []):
                for t, cur in final.items():
                    if cur == m["from"]:
                        final[t] = m["to"]
        by_title = {p["title"]: p for p in query.get("pages", [])}
        for t in chunk:
            page = by_title.get(final[t], {})
            if "thumbnail" in page and "pageimage" in page:
                src = page["thumbnail"]["source"]
                found[t] = (src, file_page(site, src, page["pageimage"]))
    return found


def find_images(wd: dict[str, dict]) -> dict[str, tuple[str, str]]:
    """poster IMDb ID -> (download URL, file page), trying the sources in order."""
    result: dict[str, tuple[str, str]] = {}

    def stage(site: str, wanted: dict[str, str]) -> None:
        if not wanted:
            return
        try:
            images = page_images(site, sorted(set(wanted.values())))
        except urllib.error.URLError as exc:  # e.g. a wiki code without its own domain
            print(f"    skipped {site}: {exc}", flush=True)
            return
        for pid, title in wanted.items():
            if title in images:
                result[pid] = images[title]

    def articles_in(lang: str) -> dict[str, str]:
        return {pid: e["articles"][lang] for pid, e in wd.items()
                if pid not in result and lang in e["articles"]}

    stage("en", articles_in("en"))
    stage("es", articles_in("es"))
    # Commons files: the File: page's own image is the file itself.
    stage("commons", {pid: f"File:{e['posters'][0]}" for pid, e in wd.items()
                      if pid not in result and e["posters"]})
    others = {lang for e in wd.values() for lang in e["articles"]} - {"en", "es"}
    for lang in [x for x in LANG_FALLBACK if x in others] + sorted(others - set(LANG_FALLBACK)):
        stage(lang, articles_in(lang))
    return result


def download(url: str, retries: int = MAX_RETRIES) -> bytes:
    """Fetch an image. upload.wikimedia.org throttles a client per file: a URL
    that answered 429 stays blocked while it is retried, though other files
    still load. A thumbnail that keeps answering 429 may also be one the
    thumbnailer fails to render, so for thumbnails the original file (which
    needs no rendering) is tried instead."""
    try:
        return get(url, retries=retries)
    except urllib.error.HTTPError as exc:
        parts = urllib.parse.urlsplit(url)
        segs = parts.path.split("/")
        if exc.code != 429 or "thumb" not in segs or retries == 1:
            raise
        i = segs.index("thumb")
        original = urllib.parse.urlunsplit((parts.scheme, "upload.wikimedia.org",
                                            "/".join(segs[:i] + segs[i + 1:-1]), "", ""))
        print(f"    thumbnail throttled; fetching the original {original}", flush=True)
        return get(original, retries=retries)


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

    if not CONTACT:
        print("No FILM_GENETICS_BOT_CONTACT set: running at the unidentified-client rate "
              f"(one request every {REQUEST_INTERVAL} s).", flush=True)
    wd = wikidata({poster_id(d) for _, d in entries.values()})
    sources = find_images(wd)
    print(f"{len(sources)} images located; downloading.", flush=True)
    downloaded: dict[str, bytes] = {}  # poster_id -> raw image
    found, missing = 0, []
    todo = list(entries.items())
    # First pass: one try per image; files answering 429 are put aside (retrying
    # them at once only prolongs their block) and fetched in a second pass that
    # honours Retry-After.
    for retries in (1, MAX_RETRIES):
        deferred = []
        for imdb_id, (path, data) in todo:
            pid = poster_id(data)
            if pid not in sources:
                langs = sorted(wd.get(pid, {}).get("articles", {})) or "none"
                missing.append(f"{imdb_id} {data['title']['original']} (no image; articles: {langs})")
                continue
            url, source_page = sources[pid]
            try:
                if pid not in downloaded:
                    downloaded[pid] = download(url, retries)
                width, height = save_webp(downloaded[pid], IMAGES_DIR / f"{imdb_id}.webp")
            except urllib.error.HTTPError as exc:
                if exc.code == 429 and retries == 1:
                    print(f"    deferred {imdb_id} (HTTP 429)", flush=True)
                    deferred.append((imdb_id, (path, data)))
                else:
                    missing.append(f"{imdb_id} {data['title']['original']} (error: {exc})")
                continue
            except (urllib.error.URLError, OSError, ValueError) as exc:
                missing.append(f"{imdb_id} {data['title']['original']} (error: {exc})")
                continue
            image = {"file": f"images/{imdb_id}.webp", "width": width, "height": height,
                     "source_page": source_page, "reviewed": "no"}
            try:
                # Locked, fresh read-modify-write of only this field: safe alongside other agents.
                update_entry(imdb_id, {"image": image})
            except UpdateError as exc:
                missing.append(f"{imdb_id} {data['title']['original']} (not saved: {exc})")
                continue
            found += 1
            print(f"ok  {imdb_id} {data['title']['original']}  {width}x{height}  {source_page}", flush=True)
        todo = deferred
        if deferred:
            print(f"Second pass for {len(deferred)} deferred images.", flush=True)

    print(f"\n{found}/{len(entries)} posters saved; {len(missing)} not found:")
    for m in missing:
        print(f"  - {m}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
