"""Draw the works of the medical scientists' list, in reading order: uv run runs/medical/research/draw_research.py

runs/medical/decisions.md, 8. The method, the periods and the works left out are those of the medical draw
(selection/scripts/draw.py, whose --test checks it); only the groups change: here a file's group is its number of research words
said near medical ones (scan_research.py), and files with more of them come up more often, by RATES. A series gets one episode.
Writes order.tsv, sample_acts.tsv (the first works of each period, for the local program) and counts.md."""

import csv
import gzip
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "runs/medical/selection/scripts"))
from draw import COLUMNS, QUOTAS, get_period, group_by_unit, make_period_orders  # noqa: E402
from sample_pilot import read_scores  # noqa: E402

HERE, SCAN = ROOT / "runs/medical/research", ROOT / "cache/medical/research"
SEED = 20270201
WEIGHTS = {"research": 1, "scientist": 1, "experiment": 1, "trial": 1, "cure_sought": 1, "laboratory": 0.5, "finding": 0.5, "agent": 0.5}
CUTS = (6, 4, 3, 2, 1)  # group 1 from a score of 6 up, group 2 from 4, ... group 6 below 1
RATES = {1: 1.0, 2: 0.9, 3: 0.5, 4: 0.2, 5: 0.04, 6: 0.002}
FIRST = {"before 1960": 40, "1960-1989": 140, "1990-2009": 160, "2010 on": 160}
READ_AHEAD = 30


def read_research_scores() -> dict[str, float]:
    scores = {}
    for path in sorted(SCAN.glob("research_*.tsv.gz")):
        with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                scores[row["imdb"]] = sum(w * math.log2(1 + int(row[f"near:{name}"])) for name, w in WEIGHTS.items())
    return scores


def get_group(score: float) -> int:
    return next((n for n, cut in enumerate(CUTS, start=1) if score >= cut), len(CUTS) + 1)


def main() -> None:
    rows, scores = read_scores(), read_research_scores()
    if missing := [r["imdb"] for r in rows if r["imdb"] not in scores]:
        raise SystemExit(f"{len(missing)} files were not scanned")
    trial = json.loads((ROOT / "runs/medical/trial_works.json").read_text(encoding="utf-8"))
    excluded = {i for i in json.dumps(trial).replace('"', " ").replace(",", " ").split() if i.startswith("tt")}
    units = group_by_unit(r for r in rows if r["imdb"] not in excluded and r["year"].isdigit())
    orders = make_period_orders(
        {unit: [get_group(scores[r["imdb"]]) for r in titles] for unit, titles in units.items()},
        {unit: [get_period(r["year"]) for r in titles] for unit, titles in units.items()},
        RATES, random.Random(SEED))
    columns = [*COLUMNS, "research_score", "files"]
    lines = ["# The draw of the medical scientists' list", "", f"Seed {SEED}. In the draw: {sum(map(len, units.values())):,} files, "
             f"{len(units):,} films and series. Rates by group: {RATES}; groups from a research score of {CUTS}.", ""]
    with (HERE / "order.tsv").open("w", encoding="utf-8", newline="") as f, (HERE / "sample_acts.tsv").open("w", encoding="utf-8", newline="") as g:
        writers = [csv.DictWriter(x, columns, delimiter="\t", lineterminator="\n", extrasaction="ignore") for x in (f, g)]
        for writer in writers:
            writer.writeheader()
        for period, quota in QUOTAS.items():
            first = Counter()
            for number, drawn in enumerate(orders[period][: quota * READ_AHEAD], start=1):
                row = units[drawn.unit][drawn.position]
                score = scores[row["imdb"]]
                out = row | {"period": period, "number": number, "place": f"{drawn.place:.9f}", "rate": f"{drawn.rate:g}",
                             "chance_within": f"{drawn.within:.9f}", "score_group": get_group(score), "research_score": f"{score:.2f}",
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
