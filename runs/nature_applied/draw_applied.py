"""Draw the works for applied knowledge of nature, in reading order: uv run runs/nature_applied/draw_applied.py

The method, the periods and the works left out are those of the medical draws (medical/selection/scripts/draw.py, whose --test checks
it); only the groups change: a file's group is its score for words about applied knowledge of nature (check_search.py) plus half its
score for the study of nature (runs/nature), because films about animals use few technical words; files with more of them come up more often, by RATES. A series gets one episode. Writes order.tsv, sample.tsv (the first works of each period,
for the local program) and counts.md. Refuses to draw twice."""

import csv
import json
import random
from collections import Counter
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "runs/medical/selection/scripts"), str(ROOT / "runs/nature")]
from draw import COLUMNS, QUOTAS, get_period, group_by_unit, make_period_orders  # noqa: E402
from draw_nature import read_nature_scores  # noqa: E402
from sample_pilot import read_scores  # noqa: E402
from check_search import calc_score, read_rows  # noqa: E402

HERE = ROOT / "runs/nature_applied"
SEED = 20270701  # written before anything was drawn
CUTS = (5, 4, 3, 2, 1)  # group 1 from a score of 5 up, ... group 6 below 1; set after seeing where the known films fall, before the draw
NATURE_WEIGHT = 0.5  # chosen among 0, 1/4 and 1/2 by the places of the known films
RATES = {1: 1.0, 2: 0.8, 3: 0.5, 4: 0.2, 5: 0.05, 6: 0.002}  # those of the naturalists' draw
FIRST = {"before 1960": 40, "1960-1989": 140, "1990-2009": 160, "2010 on": 160}  # as in the naturalists' first reading
READ_AHEAD = 60


def get_group(score: float) -> int:
    return next((n for n, cut in enumerate(CUTS, start=1) if score >= cut), len(CUTS) + 1)


def main() -> None:
    if (HERE / "order.tsv").exists():
        raise SystemExit("already drawn")
    rows, nature = read_scores(), read_nature_scores()
    scores = {i: calc_score(row) + NATURE_WEIGHT * nature[i] for i, row in read_rows().items()}
    if missing := [r["imdb"] for r in rows if r["imdb"] not in scores]:
        raise SystemExit(f"{len(missing)} files were not scanned")
    excluded = set(json.loads((ROOT / "runs/medical/trial_works.json").read_text(encoding="utf-8"))["ids"])
    units = group_by_unit(r for r in rows if r["imdb"] not in excluded and r["year"].isdigit())
    orders = make_period_orders(
        {unit: [get_group(scores[r["imdb"]]) for r in titles] for unit, titles in units.items()},
        {unit: [get_period(r["year"]) for r in titles] for unit, titles in units.items()},
        RATES, random.Random(SEED))
    columns = [*COLUMNS, "applied_score", "files"]
    lines = ["# The draw for applied knowledge of nature", "", f"Seed {SEED}. In the draw: {sum(map(len, units.values())):,} files, "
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
                             "chance_within": f"{drawn.within:.9f}", "score_group": get_group(score), "applied_score": f"{score:.2f}",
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
