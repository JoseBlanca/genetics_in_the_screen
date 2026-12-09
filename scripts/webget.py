"""The single way this project downloads anything from the web: polite and cached.

Every successful (HTTP 200) response is stored in data/cache/http/ and served
from there afterwards, so no page is downloaded twice. Requests are spaced out,
honour Retry-After, and identify the project with its contact URL (approved by
the owner, as Wikimedia's User-Agent policy asks).

From Python (scripts in this directory):
    from webget import get, get_text
    raw = get(url, params)          # bytes, from the cache if present
    raw = get(url, headers={...})   # extra headers (an API key); the cache key is the URL alone
    text = get_text(url)            # visible text of an HTML page
    data = post_json(url, payload)  # JSON API call (login, download tickets): spaced, never cached

Command line (for agents: use this instead of fetching pages yourself):
    uv run scripts/webget.py URL [--raw] [--max-chars N] [--refresh]
prints the page's visible text (or raw body with --raw).

Set WEBGET_REFRESH=1 (or refresh=True) to bypass the cache and re-download.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE_DIR = ROOT / "data" / "cache" / "http"

CONTACT = os.environ.get("FILM_GENETICS_BOT_CONTACT", "https://jblanca.net/movies/").strip()
USER_AGENT = (
    "FilmAndGeneticsPosterBot/0.3 (educational non-commercial database of films about genetics"
    + (f"; {CONTACT}" if CONTACT else "")
    + f") Python-urllib/{sys.version_info[0]}.{sys.version_info[1]}"
)
# Seconds between consecutive network requests (cache hits are free).
REQUEST_INTERVAL = 2.0 if CONTACT else 6.5
MAX_RETRIES = 5
# Image servers throttle harder than the APIs; their interval grows on every 429.
MEDIA_HOSTS = {"upload.wikimedia.org", "thumb.wikimedia.org"}

_last_request = 0.0
_media_interval = REQUEST_INTERVAL if CONTACT else 15.0


def _cache_paths(url: str) -> tuple[Path, Path]:
    key = hashlib.sha256(url.encode()).hexdigest()
    folder = CACHE_DIR / key[:2]
    return folder / f"{key}.body", folder / f"{key}.json"


def cached(url: str) -> bool:
    return _cache_paths(url)[0].exists()


def get(url: str, params: dict | None = None, retries: int = MAX_RETRIES, refresh: bool = False,
        headers: dict | None = None) -> bytes:
    """GET a URL, from the cache if possible; otherwise politely from the network, then cache it."""
    global _last_request, _media_interval
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    body_path, meta_path = _cache_paths(url)
    if body_path.exists() and not (refresh or os.environ.get("WEBGET_REFRESH")):
        return body_path.read_bytes()

    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*", **(headers or {})})
    media = urllib.parse.urlparse(url).hostname in MEDIA_HOSTS
    for attempt in range(retries):
        interval = max(REQUEST_INTERVAL, _media_interval) if media else REQUEST_INTERVAL
        time.sleep(max(0.0, _last_request + interval - time.monotonic()))
        _last_request = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                body = resp.read()
                content_type = resp.headers.get("Content-Type", "")
            break
        except urllib.error.HTTPError as exc:
            if media and exc.code == 429:
                _media_interval = min(120.0, _media_interval * 1.5)
            if exc.code not in (429, 503) or attempt == retries - 1:
                raise
            retry_after = exc.headers.get("Retry-After", "")
            wait = int(retry_after) if retry_after.isdigit() else 60 * (attempt + 1)
            shown = url if params is None else urllib.parse.urlparse(url).hostname
            print(f"    HTTP {exc.code} from {shown[:160]}; waiting {wait} s (Retry-After)", file=sys.stderr, flush=True)
            time.sleep(wait + 1)
    else:
        raise AssertionError("unreachable")

    body_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = body_path.with_suffix(".tmp")
    tmp.write_bytes(body)
    os.replace(tmp, body_path)
    meta_path.write_text(json.dumps({"url": url, "fetched": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                     "content_type": content_type, "bytes": len(body)}) + "\n")
    return body


def post_json(url: str, payload: dict, headers: dict | None = None, retries: int = MAX_RETRIES) -> dict:
    """POST a JSON payload and return the JSON answer. Spaced like get(), never cached: use it only for
    calls whose answer changes (a login token, a one-time download link)."""
    global _last_request
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, method="POST", headers={
        "User-Agent": USER_AGENT, "Accept": "application/json", "Content-Type": "application/json", **(headers or {})})
    for attempt in range(retries):
        time.sleep(max(0.0, _last_request + REQUEST_INTERVAL - time.monotonic()))
        _last_request = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 503) or attempt == retries - 1:
                raise
            retry_after = exc.headers.get("Retry-After", "")
            wait = int(retry_after) if retry_after.isdigit() else 60 * (attempt + 1)
            print(f"    HTTP {exc.code} from {urllib.parse.urlparse(url).hostname}; waiting {wait} s", file=sys.stderr, flush=True)
            time.sleep(wait + 1)
    raise AssertionError("unreachable")


class _TextExtractor(HTMLParser):
    """Visible text of an HTML page, skipping scripts, styles and page chrome."""
    SKIP = {"script", "style", "nav", "header", "footer", "aside", "noscript", "svg", "form"}

    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif tag in ("p", "br", "li", "h1", "h2", "h3", "h4", "tr", "div"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def html_to_text(html: str) -> str:
    parser = _TextExtractor()
    parser.feed(html)
    text = re.sub(r"[ \t]+", " ", "".join(parser.parts))
    return re.sub(r"\n\s*\n+", "\n\n", text).strip()


def get_text(url: str, params: dict | None = None, **kwargs) -> str:
    return html_to_text(get(url, params, **kwargs).decode("utf-8", errors="replace"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch a URL through the project's cache.")
    parser.add_argument("url")
    parser.add_argument("--raw", action="store_true", help="print the raw body instead of visible text")
    parser.add_argument("--max-chars", type=int, default=0)
    parser.add_argument("--refresh", action="store_true", help="re-download even if cached")
    args = parser.parse_args()
    hit = cached(args.url)
    try:
        body = get(args.url, retries=2, refresh=args.refresh)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(f"ERROR fetching {args.url}: {exc}", file=sys.stderr)
        return 1
    text = body.decode("utf-8", errors="replace")
    if not args.raw:
        text = html_to_text(text)
    if args.max_chars:
        text = text[:args.max_chars]
    print(f"[{'cache' if hit and not args.refresh else 'downloaded'}] {args.url}", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
