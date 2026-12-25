"""Add the next works of the draw to the local program's sample, up to a number per period (decision 7: more central
works). uv run runs/medical/draw/extend_sample.py
Works already in the sample stay where they are; the new ones follow, in the order of the draw."""

import csv
from collections import Counter
from pathlib import Path

DRAW = Path(__file__).resolve().parent
UP_TO = {"before 1960": 60, "1960-1989": 260, "1990-2009": 280, "2010 on": 200}


def main() -> None:
    sample = DRAW / "local/sample_acts.tsv"
    with sample.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        rows, columns = list(reader), list(reader.fieldnames or [])
    have = {row["imdb"] for row in rows}
    with (DRAW / "order.tsv").open(encoding="utf-8", newline="") as f:
        new = [r for r in csv.DictReader(f, delimiter="\t") if int(r["number"]) <= UP_TO[r["period"]] and r["imdb"] not in have]
    with sample.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, columns, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows([*rows, *new])
    print(len(rows), "+", len(new), dict(Counter(r["period"] for r in new)))


if __name__ == "__main__":
    main()
