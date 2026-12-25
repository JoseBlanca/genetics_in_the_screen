"""The next works of the practitioners' draw, for the local program: uv run runs/medical/research/extend_practitioners.py

Some works of the first reading are central by their research and not by their treating (decision 8), so the central layer needs more
works. They come in the order of the draw, after the last one read. Writes more/sample_acts.tsv."""

import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROM_TO = {"1960-1989": (260, 350), "1990-2009": (280, 320), "2010 on": (200, 270)}


def main() -> None:
    with (HERE.parent / "draw/order.tsv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        rows = [r for r in reader if r["period"] in FROM_TO and FROM_TO[r["period"]][0] < int(r["number"]) <= FROM_TO[r["period"]][1]]
        columns = list(reader.fieldnames or [])
    with (HERE.parent / "draw/local/sample_acts.tsv").open(encoding="utf-8", newline="") as f:
        if repeated := {r["imdb"] for r in csv.DictReader(f, delimiter="\t")} & {r["imdb"] for r in rows}:
            raise ValueError(f"already read: {repeated}")
    (HERE / "more").mkdir(exist_ok=True)
    with (HERE / "more/sample_acts.tsv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, columns, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(len(rows), dict(Counter(r["period"] for r in rows)))


if __name__ == "__main__":
    main()
