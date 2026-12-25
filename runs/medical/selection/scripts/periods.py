"""How the works kept would share out by period, if the pilot shares hold. Expectations only: no draw.

    uv run runs/medical/selection/scripts/periods.py

The pilot is too small for shares by period, so each score group gets the same share in every period.
Writes pilot/periods.tsv.
"""

import csv
import gzip
from collections import Counter, defaultdict

from effort import RATES, SIZES, read_shares
from frame import OUT
from order import calc_effort
from sample_pilot import get_group, read_scores

PERIODS = ((1930, "before 1930"), (1960, "1930-1959"), (1990, "1960-1989"), (2010, "1990-2009"), (9999, "2010 on"))


def get_period(year: str) -> str:
    return next(name for end, name in PERIODS if int(year) < end) if year.isdigit() else "unknown"


def main() -> None:
    with gzip.open(OUT / "frame.tsv.gz", "rt", encoding="utf-8", newline="") as f:
        period = {r["imdb"]: get_period(r["year"]) for r in csv.DictReader(f, delimiter="\t")}
    rows, shares = read_scores(), read_shares()
    names = [name for _, name in PERIODS] + ["unknown"]
    lines = ["sample\tsize\t" + "\t".join(names)]
    for target, net, size in SIZES:
        rates = RATES[net]
        frame = [r for r in rows if get_group(r, net) in rates]
        result = calc_effort(net, shares[target], rates, size, frame)
        if "reached" in result:
            continue
        units = defaultdict(list)
        for r in frame:
            units[r["unit"]].append((get_group(r, net), r["kind"], period[r["imdb"]]))
        kept = Counter()
        for titles in units.values():
            p = min(1.0, result["place"] * max(rates[g] for g, _, _ in titles))
            total = sum(rates[g] for g, _, _ in titles)
            for g, kind, when in titles:
                kept[when] += p * rates[g] / total * shares[target][g, kind]
        lines.append(f"{target}\t{size}\t" + "\t".join(f"{kept[n]:.0f}" for n in names))
    text = "\n".join(lines) + "\n"
    (OUT / "pilot" / "periods.tsv").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
