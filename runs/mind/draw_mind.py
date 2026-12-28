"""Draw the works of the psychiatrists' and psychologists' lists, in reading order: uv run runs/mind/draw_mind.py

runs/medical/decisions.md, 17. One draw serves both lists. The method, the periods and the works left out are those of the medical
draws (medical/selection/scripts/draw.py, whose --test checks it); only the groups change: a file's group is its score for words
about the mind (mind_score of cache/medical/scores.tsv.gz), and files with more of them come up more often, by the rates planned
for the mind in effort.py. A series gets one episode. Writes order.tsv, sample.tsv (the first works of each period, for the local
program) and counts.md."""

import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runs/medical/selection/scripts"))
from draw import COLUMNS, get_period, group_by_unit, make_period_orders  # noqa: E402
from effort import RATES  # noqa: E402
from sample_pilot import CUTS, get_group, read_scores  # noqa: E402

HERE = ROOT / "runs/mind"
SEED = 20270501  # written in runs/medical/decisions.md, 17, before anything was drawn
FIRST = {"before 1960": 100, "1960-1989": 420, "1990-2009": 500, "2010 on": 500}  # guessed from the pilot's shares
LISTED = {"before 1960": 400, "1960-1989": 1600, "1990-2009": 2000, "2010 on": 2000}  # order.tsv, in case the first are not enough


def main() -> None:
    if (HERE / "order.tsv").exists():
        raise SystemExit("already drawn")
    rates, rows = RATES["mind"], read_scores()
    excluded = set(json.loads((ROOT / "runs/medical/trial_works.json").read_text(encoding="utf-8"))["ids"])
    units = group_by_unit(r for r in rows if r["imdb"] not in excluded and r["year"].isdigit())
    orders = make_period_orders(
        {unit: [get_group(r, "mind") for r in titles] for unit, titles in units.items()},
        {unit: [get_period(r["year"]) for r in titles] for unit, titles in units.items()},
        rates, random.Random(SEED))
    columns = [*COLUMNS, "mind_score", "files"]
    lines = ["# The draw of the psychiatrists' and psychologists' lists", "", f"Seed {SEED}. In the draw: {sum(map(len, units.values())):,} files, "
             f"{len(units):,} films and series. Rates by group: {rates}; groups from a score of {CUTS['mind']}.", ""]
    with (HERE / "order.tsv").open("w", encoding="utf-8", newline="") as f, (HERE / "sample.tsv").open("w", encoding="utf-8", newline="") as g:
        writers = [csv.DictWriter(x, columns, delimiter="\t", lineterminator="\n", extrasaction="ignore") for x in (f, g)]
        for writer in writers:
            writer.writeheader()
        for period, first in FIRST.items():
            by_group = Counter()
            for number, drawn in enumerate(orders[period][: LISTED[period]], start=1):
                row = units[drawn.unit][drawn.position]
                group = get_group(row, "mind")
                out = row | {"period": period, "number": number, "place": f"{drawn.place:.9f}", "rate": f"{drawn.rate:g}",
                             "chance_within": f"{drawn.within:.9f}", "score_group": group, "files": len(units[drawn.unit])}
                writers[0].writerow(out)
                if number <= first:
                    writers[1].writerow(out)
                    by_group[group] += 1
            lines.append(f"- {period}: {len(orders[period]):,} films and series; the first {first} by group: {dict(sorted(by_group.items()))}")
    (HERE / "counts.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
