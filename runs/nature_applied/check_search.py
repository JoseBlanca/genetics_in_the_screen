"""Does the search put known films high? uv run runs/nature_applied/check_search.py. The known films only test it; none is added by hand."""

import csv
import gzip
import math
import sys
from bisect import bisect_left
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLASSES = ("pests", "growing", "releasing", "managing", "conserving")
KNOWN = {
    "should be high": "tt0067756 tt0069005 tt0076271 tt0078350 tt0116329 tt0060182 tt0091288 tt3659388 tt0047264 tt2909116 tt0106965 tt0453494",
    "should be lower": "tt0195685 tt0087015 tt0056869 tt0073453 tt1272878 tt0100557",
}


def calc_score(row: dict[str, str]) -> float:
    """The strongest class in full, the others at half: a film of one kind of work is not behind one that touches them all."""
    parts = sorted((math.log2(1 + int(row[name])) for name in CLASSES), reverse=True)
    return parts[0] + sum(parts[1:]) / 2


def read_rows() -> dict[str, dict[str, str]]:
    rows = {}
    for path in sorted((ROOT / "cache/nature_applied").glob("applied_*.tsv.gz")):
        with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
            rows |= {row["imdb"]: row for row in csv.DictReader(f, delimiter="\t")}
    return rows


def main() -> None:
    rows = read_rows()
    scores = {i: calc_score(row) for i, row in rows.items()}
    with gzip.open(ROOT / "cache/medical/scores.tsv.gz", "rt", encoding="utf-8", newline="") as f:
        info = {r["imdb"]: r for r in csv.DictReader(f, delimiter="\t")}
    ranked = sorted(scores.values())
    print(len(scores), "files,", len(info), "expected")
    for cut in (10, 8, 7, 6, 5, 4, 3, 2, 1):
        print("score >=", cut, len(ranked) - bisect_left(ranked, cut))
    for name in CLASSES:
        print(f"{name}: {sum(int(r[name]) >= 5 for r in rows.values())} files with 5 lines or more")
    for label, ids in KNOWN.items():
        print(label)
        for i in ids.split():
            if i in scores:
                counts = " ".join(f"{name} {rows[i][name]}" for name in CLASSES)
                print(f"  {info[i]['title'][:28]:29}{scores[i]:5.1f}  above it: {len(ranked) - bisect_left(ranked, scores[i] + 1e-9):6}  {counts}")
    print("top films:", [f"{info[i]['title']} {info[i]['year']}" for i, _ in sorted(scores.items(), key=lambda x: -x[1])[:40]])
    if len(scores) != len(info):
        sys.exit("files missing")


if __name__ == "__main__":
    main()
