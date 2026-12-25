"""Scratch: TMDB keyword names matching each term. Usage: uv run tmdbkw.py term ..."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))
from webget import get

for term in sys.argv[1:]:
    html = get("https://www.themoviedb.org/search/keyword", dict(query=term)).decode()
    print(term, "->", " ".join(sorted(set(re.findall(r"/keyword/([0-9]+-[a-z0-9-]+)", html)))))
