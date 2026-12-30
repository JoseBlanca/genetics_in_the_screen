"""How far the two coders agree, and the third readers' folders for the works where a value differs. Launches nothing.
Writes <round>/compare.csv. A difference in the sorting alone is recorded but does not call a third reader.
Run: uv run runs/psychology_split/agree.py pilot|main"""

import csv
import json
import shutil
import sys
from collections import Counter

from build import HERE, make_batches, read_works, render
from check import KINDS


def calc_kappa(pairs):
    n = len(pairs)
    observed = sum(a == b for a, b in pairs) / n
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    expected = sum(first[k] * second[k] for k in first) / n**2
    return (observed - expected) / (1 - expected) if expected < 1 else 1.0


def sort_of(answer):
    kinds = {}
    for kind, orders in answer["acts"].items():
        for order in orders:
            kinds.setdefault(order, set()).add(kind)
    return kinds


def main():
    run = HERE / sys.argv[1]
    assert not list((run / "coders").glob("split-t*")), "third readers already made"
    works = {w["imdb_id"]: w for w in read_works()}
    batches = json.loads((run / "batches.json").read_text(encoding="utf-8"))
    rows, pairs, differ, sorting = [], {k: [] for k in KINDS}, {}, []
    for batch, ids in batches.items():
        for i in ids:
            x = [json.loads((run / f"coders/split-{batch}-c{c}/{i}.json").read_text(encoding="utf-8")) for c in "12"]
            kinds = [sort_of(y) for y in x]
            sorting += [kinds[0].get(o) == kinds[1].get(o) for o in sorted(set(kinds[0]) | set(kinds[1]))]
            values = [[y[k]["value"] for k in KINDS] for y in x]
            for k, a, b in zip(KINDS, *values, strict=True):
                pairs[k].append((a, b))
            wrong = [k for k, a, b in zip(KINDS, *values, strict=True) if a != b]
            if wrong:
                differ[i] = batch
            rows.append((i, batch, *values[0], *values[1], "|".join(wrong) or "none"))
    with (run / "compare.csv").open("w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(("imdb_id", "batch", *(f"{k}_{c}" for c in "12" for k in KINDS), "differ"))
        out.writerows(rows)
    print(len(rows), "works; acts sorted alike", sum(sorting), "of", len(sorting))
    for k, p in pairs.items():
        shown = [(a, b) for a, b in p if "not_shown" not in (a, b)]
        there = sum((a == "not_shown") == (b == "not_shown") for a, b in p)
        print(f"  {k}: same in {sum(a == b for a, b in p)} (kappa {calc_kappa(p):.2f}); agree on whether it is there in {there}; both judged it in {len(shown)}, same value in {sum(a == b for a, b in shown)}")
    size = {i: sum(f.stat().st_size for f in (run / "packets" / i).rglob("*") if f.is_file()) / 1000 for i in differ}
    for n, ids in enumerate(make_batches(list(differ), size), 1):
        agent = f"split-t{n:02d}"
        render(run, agent, ids, works, "prompt_third.md")
        for i in ids:
            for c in "12":
                shutil.copy(run / f"coders/split-{differ[i]}-c{c}/{i}.json", run / f"coders/{agent}/{i}.coder{c}.json")
        print(agent, ids)


if __name__ == "__main__":
    main()
