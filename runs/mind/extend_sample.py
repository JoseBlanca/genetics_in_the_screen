"""Join the second part of the draw (sample_more.tsv, qwen_mind_more.jsonl) to the first: uv run runs/mind/extend_sample.py

Rewrites sample.tsv, in the order of the draw, and qwen_mind.jsonl; running it again changes nothing."""

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PERIODS = ("before 1960", "1960-1989", "1990-2009", "2010 on")


def main() -> None:
    rows: dict[str, dict[str, str]] = {}
    for name in ("sample.tsv", "sample_more.tsv"):
        with (HERE / name).open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                if rows.setdefault(row["imdb"], row) != row:
                    raise ValueError(f"{name}: {row['imdb']} is in both with different values")
    works = sorted(rows.values(), key=lambda r: (PERIODS.index(r["period"]), int(r["number"])))
    for period in PERIODS:
        numbers = [int(r["number"]) for r in works if r["period"] == period]
        if numbers != list(range(1, len(numbers) + 1)):
            raise ValueError(f"{period}: the works are not the first ones of the draw")
        print(period, len(numbers))
    lines: dict[str, str] = {}
    for name in ("qwen_mind.jsonl", "qwen_mind_more.jsonl"):
        for line in (HERE / name).read_text(encoding="utf-8").splitlines():
            if lines.setdefault(json.loads(line)["imdb"], line) != line:
                raise ValueError(f"{name}: two answers about {json.loads(line)['imdb']}")
    with (HERE / "sample.tsv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(works[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(works)
    (HERE / "qwen_mind.jsonl").write_text("\n".join(lines.values()) + "\n", encoding="utf-8")
    print(len(works), "works,", len(lines), "answers of the local program")


if __name__ == "__main__":
    main()
