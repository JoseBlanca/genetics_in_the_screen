"""Draw the works of the naturalists' list, in reading order: uv run runs/nature/draw_nature.py

runs/medical/decisions.md, 10. The method, the periods and the works left out are those of the medical draws
(medical/selection/scripts/draw.py, whose --test checks it); only the groups change: a file's group is its number of words for the
study of nature (scan_nature.py), and files with more of them come up more often, by RATES. A series gets one episode.
Writes order.tsv, sample.tsv (the first works of each period, for the local program) and counts.md."""

import csv
import gzip
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runs/medical/selection/scripts"))
from draw import COLUMNS, QUOTAS, get_period, group_by_unit, make_period_orders  # noqa: E402
from sample_pilot import read_scores  # noqa: E402

HERE, SCAN = ROOT / "runs/nature", ROOT / "cache/nature"
SEED = 20270301
WEIGHTS = {"naturalist": 2, "biologist": 1, "study": 1, "specimen": 1, "watching": 1}  # guessed, not measured
CUTS = (8, 6, 4, 2.5, 1.5)  # group 1 from a score of 8 up, ... group 6 below 1.5
RATES = {1: 1.0, 2: 0.8, 3: 0.5, 4: 0.2, 5: 0.05, 6: 0.002}
FIRST = {"before 1960": 40, "1960-1989": 140, "1990-2009": 160, "2010 on": 160}
READ_AHEAD = 60  # 30 until 2026-12-25; the order is the same, only more of it is written


def calc_score(row: dict[str, str]) -> float:
    """Words near one for an animal, a plant or a wild place; the names of the professions also count anywhere."""
    near = sum(w * math.log2(1 + int(row[f"near:{name}"])) for name, w in WEIGHTS.items())
    return near + math.log2(1 + int(row["all:naturalist"]))


def read_nature_scores() -> dict[str, float]:
    scores = {}
    for path in sorted(SCAN.glob("nature_*.tsv.gz")):
        with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                scores[row["imdb"]] = calc_score(row)
    return scores


def get_group(score: float) -> int:
    return next((n for n, cut in enumerate(CUTS, start=1) if score >= cut), len(CUTS) + 1)


def main() -> None:
    rows, scores = read_scores(), read_nature_scores()
    if missing := [r["imdb"] for r in rows if r["imdb"] not in scores]:
        raise SystemExit(f"{len(missing)} files were not scanned")
    trial = json.loads((ROOT / "runs/medical/trial_works.json").read_text(encoding="utf-8"))
    excluded = {i for i in json.dumps(trial).replace('"', " ").replace(",", " ").split() if i.startswith("tt")}
    units = group_by_unit(r for r in rows if r["imdb"] not in excluded and r["year"].isdigit())
    orders = make_period_orders(
        {unit: [get_group(scores[r["imdb"]]) for r in titles] for unit, titles in units.items()},
        {unit: [get_period(r["year"]) for r in titles] for unit, titles in units.items()},
        RATES, random.Random(SEED))
    columns = [*COLUMNS, "nature_score", "files"]
    lines = ["# The draw of the naturalists' list", "", f"Seed {SEED}. In the draw: {sum(map(len, units.values())):,} files, "
             f"{len(units):,} films and series. Rates by group: {RATES}; groups from a score of {CUTS}.", ""]
    with (HERE / "order.tsv").open("w", encoding="utf-8", newline="") as f, (HERE / "sample.tsv").open("w", encoding="utf-8", newline="") as g:
        writers = [csv.DictWriter(x, columns, delimiter="\t", lineterminator="\n", extrasaction="ignore") for x in (f, g)]
        for writer in writers:
            writer.writeheader()
        for period, quota in QUOTAS.items():
            first = Counter()
            for number, drawn in enumerate(orders[period][: quota * READ_AHEAD], start=1):
                row = units[drawn.unit][drawn.position]
                score = scores[row["imdb"]]
                out = row | {"period": period, "number": number, "place": f"{drawn.place:.9f}", "rate": f"{drawn.rate:g}",
                             "chance_within": f"{drawn.within:.9f}", "score_group": get_group(score), "nature_score": f"{score:.2f}",
                             "files": len(units[drawn.unit])}
                writers[0].writerow(out)
                if number <= FIRST[period]:
                    writers[1].writerow(out)
                    first[get_group(score)] += 1
            lines.append(f"- {period}: {len(orders[period]):,} films and series; the first {FIRST[period]} by group: {dict(sorted(first.items()))}")
    (HERE / "counts.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
