"""Yearly share of each term in US English Google Books, no smoothing -> ngram_us.csv."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "code"))
from webget import get
from terms import NGRAM
rows = []
for topic, terms in NGRAM.items():
    got = json.loads(get("https://books.google.com/ngrams/json", {"content": ",".join(terms), "year_start": 1900,
        "year_end": 2022, "corpus": "en-US", "smoothing": 0, "case_insensitive": "true"}))
    series = [s for s in got if s["type"] in ("CASE_INSENSITIVE", "NGRAM")]
    print(topic, "| asked", len(terms), "| got", [s["ngram"] for s in series])
    for s in series:
        assert len(s["timeseries"]) == 123
        rows += [(topic, s["ngram"].replace(" (All)", ""), 1900 + i, f"{v * 1e6:.6f}") for i, v in enumerate(s["timeseries"])]
with open(Path(__file__).parent / "ngram_us.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["topic", "term", "year", "per_million_words"]); w.writerows(rows)
