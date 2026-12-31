"""A fast interval for a weighted ratio, by resampling clusters. The frozen retrieval.py has the slow one."""

from collections import Counter, defaultdict
from collections.abc import Sequence

import numpy as np

from retrieval import Observation

N_DRAWS = 1000


def calc_cluster_interval(rows: Sequence[Observation], seed: int) -> tuple[float, float]:
    """95% interval of the weighted ratio, drawing whole clusters again.

    Clusters with the same two totals are interchangeable, so how many of each kind come up is one multinomial draw.
    """
    above: defaultdict[str, float] = defaultdict(float)
    below: defaultdict[str, float] = defaultdict(float)
    for row in rows:
        if row.denominator:
            below[row.cluster] += row.weight
            above[row.cluster] += row.weight * row.numerator
    kinds = Counter((round(above[c], 9), round(below[c], 9)) for c in below)
    totals = np.array(sorted(kinds), dtype=float)
    n_of_kind = np.array([kinds[key] for key in sorted(kinds)], dtype=float)
    n_clusters = int(n_of_kind.sum())
    draws = np.random.default_rng(seed).multinomial(n_clusters, n_of_kind / n_clusters, size=N_DRAWS)
    sums = draws @ totals
    low, high = np.quantile(sums[:, 0] / sums[:, 1], [0.025, 0.975])
    return float(low), float(high)
