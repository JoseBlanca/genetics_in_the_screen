"""Scratch: TMDB keyword pages, oldest first. Prints each page's start.
Usage: uv run tmdb.py keyword-slug ..."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import get_text

for slug in sys.argv[1:]:
    for kind, order in (("movie", "primary_release_date.asc"), ("tv", "first_air_date.asc")):
        url = "https://www.themoviedb.org/keyword/" + slug + "/" + kind + "?sort_by=" + order
        try:
            text = get_text(url)
        except OSError as exc:
            print("ERROR", url, exc)
            continue
        body = text.split("¿No encuentras una pel")[0]
        body = re.sub(r"\n+", "\n", body)
        kept = []
        for line in body.split("\n"):
            m = re.search(r"de (\d{4})$", line)
            if m and int(m.group(1)) >= 1992:
                break
            kept.append(line[:420])
        print("=====", slug, kind)
        print("\n".join(kept[1:]))
