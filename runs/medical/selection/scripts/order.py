"""The reading order of a random selection, and the chance of every work to be selected. Nothing is drawn here.

    uv run runs/medical/selection/scripts/order.py --test      # checks the method on made-up works

The method (to be run by a draw script once the curator has approved the plan):
1. Every score group has a rate between 0 and 1: how much more often its titles are looked at than others.
2. A film is one unit, with the rate of its score group. A series is one unit whatever its length: one of its
   episodes is chosen at random, with chances in proportion to the rates of the episodes' groups, and the
   series takes the highest rate among its episodes.
3. Every unit gets a random number between 0 and 1 (seeded). Its place in the order is that number divided by
   its rate, smallest first. Titles are read in this order, and those that qualify are kept, until the
   sample is complete.
4. If the first unit left out (the one that would have been next to qualify) has place T, the chance of a kept
   film was min(1, rate x T); of an episode, that of its series times the chance of the episode within it.
The first 100 kept are a sample of the same kind, with a smaller T, so work can stop at any point.
"""

import argparse
import random
from collections import Counter, defaultdict

from sample_pilot import CUTS, get_group, read_scores

type Rates = dict[int, float]


def choose_episode(groups: list[int], rates: Rates, rng: random.Random) -> tuple[int, float]:
    """The position of one episode, and its chance within the series."""
    weights = [rates[g] for g in groups]
    i = rng.choices(range(len(groups)), weights=weights)[0]
    return i, weights[i] / sum(weights)


def make_order(units: dict[str, list[int]], rates: Rates, rng: random.Random) -> list[tuple[float, str, int, float, float]]:
    """(place, unit, position of the title in the unit, rate of the unit, chance within the unit), first to read first."""
    order = []
    for unit in sorted(units):
        i, within = choose_episode(units[unit], rates, rng)
        rate = max(rates[g] for g in units[unit])
        order.append((rng.random() / rate, unit, i, rate, within))
    return sorted(order)


def select(order: list, qualifies: dict[tuple[str, int], bool], n: int) -> tuple[list, float]:
    """The first n that qualify, and the place T of the next one that does."""
    kept = [o for o in order if qualifies[o[1], o[2]]]
    return kept[:n], kept[n][0]


def test() -> None:
    """The weighted totals of many draws from made-up works must match the true totals."""
    rng = random.Random(1)
    rates = {1: 1.0, 2: 0.4, 3: 0.1}
    share = {1: 0.8, 2: 0.3, 3: 0.05}
    units = {f"film{i}": [rng.choice([1, 2, 3, 3, 3])] for i in range(600)}
    units |= {f"series{i}": [rng.choice([1, 2, 3, 3]) for _ in range(rng.randint(2, 60))] for i in range(80)}
    qualifies = {(u, i): rng.random() < share[g] for u, groups in units.items() for i, g in enumerate(groups)}
    truth = Counter()
    for (u, _), yes in qualifies.items():
        truth["films" if u.startswith("film") else "episodes"] += yes
    n_draws = 4000
    totals, half = Counter(), Counter()
    for _ in range(n_draws):
        order = make_order(units, rates, rng)
        for n, target in ((60, totals), (30, half)):
            kept, place = select(order, qualifies, n)
            for _, u, _, rate, within in kept:
                target["films" if u.startswith("film") else "episodes"] += 1 / (min(1.0, rate * place) * within) / n_draws
    for name in truth:
        print(f"{name}: true {truth[name]}, mean estimate with 60 works {totals[name]:.1f}, with the first 30 {half[name]:.1f}")
        assert abs(totals[name] / truth[name] - 1) < 0.03
        assert abs(half[name] / truth[name] - 1) < 0.05


def calc_effort(net: str, shares: dict[tuple[int, str], float], rates: Rates, n: int, rows: list[dict]) -> dict:
    """Expected titles to read, by score group, for n works that qualify; and how many of them are films."""
    units = defaultdict(Counter)
    kinds = {}
    for row in rows:
        units[row["unit"]][get_group(row, net)] += 1
        kinds[row["unit"]] = row["kind"]
    patterns = Counter((kinds[u], tuple(sorted(c.items()))) for u, c in units.items())

    def expect(place: float) -> tuple[Counter, Counter]:
        read, kept = Counter(), Counter()
        for (kind, pattern), n_units in patterns.items():
            p = min(1.0, place * max(rates[g] for g, _ in pattern))
            total = sum(rates[g] * k for g, k in pattern)
            for g, k in pattern:
                x = n_units * p * rates[g] * k / total
                read[g, kind] += x
                kept[g, kind] += x * shares[g, kind]
        return read, kept
    low, high = 0.0, 1 / min(rates.values())
    if sum(expect(high)[1].values()) < n:
        return {"reached": sum(expect(high)[1].values())}
    for _ in range(50):
        middle = (low + high) / 2
        low, high = (middle, high) if sum(expect(middle)[1].values()) < n else (low, middle)
    read, kept = expect(high)
    return {"place": high, "read": read, "kept": kept}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        test()
