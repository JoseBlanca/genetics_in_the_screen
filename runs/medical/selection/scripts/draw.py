"""Draw the medical works: the order in which they are read, period by period.

    uv run runs/medical/selection/scripts/draw.py --test     # checks the method on made-up works
    uv run runs/medical/selection/scripts/draw.py --write    # writes runs/medical/draw/order.tsv and counts.md

The curator's decisions (runs/medical/decisions.md, 2026-12-24): fixed numbers per period, random within each,
with known chances; a series counts once, by one random episode; the trial works are left out. Works already
coded for genetics stay in. Reads cache/medical/scores.tsv.gz and runs/medical/trial_works.json.

The method is that of order.py, with periods. A series first gets its one episode, among all its episodes of any
year, and the year of that episode puts the series in a period: so it is in one period only. Then each period has
its own order, and works are read in it until its number of works that qualify is complete. With T the place of the
first qualifying work left out of a period, the chance of a kept work was min(1, rate x T) x (chance of the episode
within its series).
"""

import argparse
import csv
import json
import random
from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping, Sequence
from typing import NamedTuple

from frame import ROOT
from order import make_order, select
from sample_pilot import get_group, read_scores

OUT = ROOT / "runs" / "medical" / "draw"
SEED = 20270101  # written in selection/plan.md before anything was drawn
RATES = {1: 1.0, 2: 0.8, 3: 0.5, 4: 0.3, 5: 0.1, 6: 0.02}  # those of effort.py for medicine
PERIODS = ((1960, "before 1960"), (1990, "1960-1989"), (2010, "1990-2009"), (9999, "2010 on"))
# for the first 100 works; for all 200: 5, 54, 71, 70 (the curator, 2026-12-24)
QUOTAS = {"before 1960": 3, "1960-1989": 27, "1990-2009": 35, "2010 on": 35}
READ_AHEAD = 20  # works listed for each one wanted: far more than the pilot says will be read (about 4)
COLUMNS = (
    "period",
    "number",
    "place",
    "rate",
    "chance_within",
    "score_group",
    "imdb",
    "unit",
    "kind",
    "type",
    "title",
    "series_title",
    "season",
    "episode",
    "year",
    "genres",
    "lines",
    "words",
    "member",
)

type Row = dict[str, str]


class Drawn(NamedTuple):
    place: float
    unit: str
    position: int
    rate: float
    within: float


def get_period(year: str) -> str:
    return next(name for end, name in PERIODS if int(year) < end)


def make_period_orders(
    groups: Mapping[str, Sequence[int]],
    periods: Mapping[str, Sequence[str]],
    rates: Mapping[int, float],
    rng: random.Random,
) -> dict[str, list[Drawn]]:
    """The reading order of each period; `groups` and `periods` give each unit's titles, in the same order."""
    orders = defaultdict(list)
    for item in make_order({unit: list(given) for unit, given in groups.items()}, dict(rates), rng):
        drawn = Drawn(*item)
        orders[periods[drawn.unit][drawn.position]].append(drawn)
    return dict(orders)


def group_by_unit(rows: Iterable[Row]) -> dict[str, list[Row]]:
    units = defaultdict(list)
    for row in rows:
        units[row["unit"]].append(row)
    return {unit: sorted(titles, key=lambda row: row["imdb"]) for unit, titles in units.items()}


def test() -> None:
    """The weighted totals of many draws of made-up works must match the true totals, period by period, and no
    series may come up twice in a draw."""
    rng = random.Random(2)
    rates = {1: 1.0, 2: 0.4, 3: 0.1}
    share = {1: 0.8, 2: 0.3, 3: 0.05}
    groups = {f"film{i}": [rng.choice([1, 2, 3, 3, 3])] for i in range(600)}
    groups |= {
        f"series{i}": [rng.choice([1, 2, 3, 3]) for _ in range(rng.randint(2, 60))] for i in range(120)
    }
    # a long series runs from the old period into the new one
    periods = {
        unit: [rng.choice(["old", "new"])]
        if len(titles) == 1
        else sorted(rng.choices(["old", "new"], k=len(titles)), reverse=True)
        for unit, titles in groups.items()
    }
    qualifies = {
        (u, i): rng.random() < share[g] for u, titles in groups.items() for i, g in enumerate(titles)
    }
    truth = Counter()
    for (unit, i), yes in qualifies.items():
        truth[periods[unit][i], unit.rstrip("0123456789")] += yes
    totals = Counter()
    n_draws = 6000
    for _ in range(n_draws):
        seen = Counter()
        for period, order in make_period_orders(groups, periods, rates, rng).items():
            kept, place = select(order, qualifies, {"old": 15, "new": 35}[period])
            seen.update(drawn.unit for drawn in kept)
            for drawn in kept:
                weight = 1 / (min(1.0, drawn.rate * place) * drawn.within)
                totals[period, drawn.unit.rstrip("0123456789")] += weight / n_draws
        assert max(seen.values()) == 1
    for key in sorted(truth):
        print(f"{key}: true {truth[key]}, mean estimate {totals[key]:.1f}")
        assert abs(totals[key] / truth[key] - 1) < 0.06


def write(rows: list[Row], excluded: frozenset[str]) -> None:
    kept = [row for row in rows if row["imdb"] not in excluded and row["year"].isdigit()]
    n_excluded = sum(row["imdb"] in excluded for row in rows)
    units = group_by_unit(kept)
    orders = make_period_orders(
        {unit: [get_group(row, "medicine") for row in titles] for unit, titles in units.items()},
        {unit: [get_period(row["year"]) for row in titles] for unit, titles in units.items()},
        RATES,
        random.Random(SEED),
    )
    OUT.mkdir(parents=True, exist_ok=True)
    counts = [
        "# The medical draw: what is in it",
        "",
        (
            f"Seed {SEED}. Files with dialogue: {len(rows):,}. Left out: {n_excluded} trial works in the collection, "
            f"{len(rows) - n_excluded - len(kept):,} with no year. In the draw: {len(kept):,} files, "
            f"{len(units):,} films and series."
        ),
        "",
        "| Period | Wanted | Films and series | Listed for reading | Films in the list | Series in the list |",
        "|---|---|---|---|---|---|",
    ]
    with (OUT / "order.tsv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n", extrasaction="ignore"
        )
        writer.writeheader()
        for period, quota in QUOTAS.items():
            listed = orders[period][: quota * READ_AHEAD]
            kinds = Counter()
            for number, drawn in enumerate(listed, start=1):
                row = units[drawn.unit][drawn.position]
                kinds[row["kind"]] += 1
                writer.writerow(
                    row
                    | {
                        "period": period,
                        "number": number,
                        "place": f"{drawn.place:.9f}",
                        "rate": f"{drawn.rate:g}",
                        "chance_within": f"{drawn.within:.9f}",
                        "score_group": get_group(row, "medicine"),
                    }
                )
            counts.append(
                f"| {period} | {quota} | {len(orders[period]):,} | {len(listed)} | {kinds['film']} | {kinds['series']} |"
            )
    text = "\n".join(counts) + "\n"
    (OUT / "counts.md").write_text(text, encoding="utf-8")
    print(text)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--test", action="store_true")
    action.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.test:
        test()
        return
    trial = json.loads((ROOT / "runs" / "medical" / "trial_works.json").read_text(encoding="utf-8"))
    write(read_scores(), frozenset(trial["ids"]))


if __name__ == "__main__":
    main()
