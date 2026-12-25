"""Does the search put known films high? uv run runs/nature/test_search.py. The known films only test it; none is added by hand."""

import csv
import gzip
import math
import sys
from bisect import bisect_left
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEIGHTS = {"naturalist": 2, "biologist": 1, "study": 1, "specimen": 1, "watching": 1}
KNOWN = {"study of nature": """tt0095243 tt0104839 tt0107290 tt0073195 tt0362270 tt0086005 tt0112365 tt0120004 tt0069946 tt0046876 tt7983894""".split()}


def main() -> None:
    scores = {}
    for path in sorted((ROOT / "cache/nature").glob("nature_*.tsv.gz")):
        with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                scores[row["imdb"]] = (sum(w * math.log2(1 + int(row[f"near:{n}"])) for n, w in WEIGHTS.items())
                                       + math.log2(1 + int(row["all:naturalist"])))
    with gzip.open(ROOT / "cache/medical/scores.tsv.gz", "rt", encoding="utf-8", newline="") as f:
        info = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    ranked = sorted(scores.values())
    print(len(scores), "files", len(info), "expected")
    for cut in (12, 10, 8, 6, 5, 4, 3, 2, 1):
        print("score >=", cut, len(ranked) - bisect_left(ranked, cut))
    for i in KNOWN["study of nature"]:
        print(f"{info[i]['title'][:35]:36}{scores[i]:6.1f}  above it: {len(ranked) - bisect_left(ranked, scores[i] + 1e-9)}")
    print("top films:", [f"{info[i]['title']} {info[i]['year']} {s:.0f}" for i, s in sorted(scores.items(), key=lambda x: -x[1])[:40]])
    if len(scores) != len(info):
        sys.exit("files missing")


if __name__ == "__main__":
    main()
