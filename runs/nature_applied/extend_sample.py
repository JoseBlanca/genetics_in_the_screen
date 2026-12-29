"""The next works of the draw, for the local model: uv run runs/nature_applied/extend_sample.py. Writes sample_more.tsv and sample_last.tsv from order.tsv.

The first 500 gave 28 central works of the 61 wanted (count_second.py); the numbers go on until the rate of each period should fill it.
Then one was missing in each of two periods, and the curator agreed to read a little further (sample_last.tsv, 2026-12-28)."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARTS = {"sample_more.tsv": {"1960-1989": (140, 270), "1990-2009": (160, 480), "2010 on": (160, 430)},  # before 1960 is complete
         "sample_last.tsv": {"1960-1989": (270, 300), "1990-2009": (480, 525)}}


def main() -> None:
    with (HERE / "order.tsv").open(encoding="utf-8", newline="") as f:
        order = list(csv.DictReader(f, delimiter="\t"))
    for name, from_to in PARTS.items():
        rows = [r for r in order if r["period"] in from_to and from_to[r["period"]][0] < int(r["number"]) <= from_to[r["period"]][1]]
        with (HERE / name).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, list(rows[0]), delimiter="\t", lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        print(name, len(rows), "works")


if __name__ == "__main__":
    main()
