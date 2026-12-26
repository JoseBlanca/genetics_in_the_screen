"""The next works of the naturalists' draw, for the local program: uv run runs/nature/extend_sample.py

The central works fell short in the first 500 (46 of the 61 wanted, before second readers). The next ones come in the order of the draw,
after the last one read. Writes more/sample.tsv."""

import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
UP_TO = {"before 1960": 160, "1960-1989": 240, "1990-2009": 210, "2010 on": 330}


def main() -> None:
    with (HERE / "sample.tsv").open(encoding="utf-8", newline="") as f:
        have = {r["imdb"] for r in csv.DictReader(f, delimiter="\t")}
    with (HERE / "order.tsv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        rows = [r for r in reader if int(r["number"]) <= UP_TO[r["period"]] and r["imdb"] not in have]
        columns = list(reader.fieldnames or [])
    (HERE / "more").mkdir(exist_ok=True)
    with (HERE / "more/sample.tsv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, columns, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(len(rows), dict(Counter(r["period"] for r in rows)))


if __name__ == "__main__":
    main()
