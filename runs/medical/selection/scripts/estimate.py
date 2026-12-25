"""Shares that qualify per score group, and the estimated number of qualifying works in the corpus.

    uv run runs/medical/selection/scripts/estimate.py [--clear]

Reads pilot/groups.tsv, the pilot samples, qwen_*.jsonl and reviewed.tsv (the labels after the second reader went over
the model's answers; a title that is not there keeps the model's label). Writes pilot/estimates.tsv.

For films, the estimate is the sum over score groups of (films in the group) x (share of the pilot films that qualify). For
series, one work per series counts: with the same shares taken as chances, the expected number of series with at
least one qualifying episode, treating the episodes of a series as independent. Episodes of one series are alike,
so that number is too high for series, and is given as an upper guide. The low and high columns are the 90% limits
of a bootstrap over the pilot titles, seeded; the lowest groups have few titles, so they say little about rare cases.
"""

import argparse
import csv
import json
import random
from collections import Counter, defaultdict

from frame import OUT
from sample_pilot import CUTS, get_group, read_scores

SEED = 20261228
N_BOOTSTRAP = 2000
PILOT = OUT / "pilot"
# group of works -> (net whose score groups are used, test on the set of labels of a title)
TARGETS = {
    "medicine": ("medicine", lambda k: "medical" in k),
    "psychiatry": ("mind", lambda k: "psychiatric" in k),
    "psychology": ("mind", lambda k: "psychological" in k),
    "mind, profession not stated": ("mind", lambda k: "mind_not_stated" in k and not k & {"psychiatric", "psychological"}),
    "any act on the mind": ("mind", lambda k: bool(k & {"psychiatric", "psychological", "mind_not_stated"})),
    "profiler": ("mind", lambda k: "profiler" in k),
    "vets": ("animals", lambda k: "veterinary" in k),
    "animal experiments, not genetic": ("animals", lambda k: "animal_experiment" in k),
    "assisted reproduction only": ("medicine", lambda k: "assisted_reproduction" in k and "medical" not in k),
    "genetic only": ("medicine", lambda k: "genetic" in k and "medical" not in k),
    "dead bodies only": ("medicine", lambda k: "dead_bodies" in k and "medical" not in k),
    "DNA, no other genetics": ("dna", lambda k: "plot_point" in k and "genetics_none" in k),
    "DNA, other genetics at most a remark": ("dna", lambda k: "plot_point" in k and "genetics_plot" not in k),
    "DNA, any": ("dna", lambda k: "plot_point" in k),
}


def read_labels() -> tuple[dict, set]:
    """The labels of each (title, task), and the titles a second reader found borderline."""
    labels, borderline = {}, set()
    for name in ("acts", "dna"):
        for line in (PILOT / f"qwen_{name}.jsonl").read_text(encoding="utf-8").splitlines():
            a = json.loads(line)
            kinds = a["driving_kinds"] if name == "acts" else [a["identification"], f"genetics_{a['other_genetics']}"]
            labels[a["imdb"], name] = frozenset(kinds) if a["is_fiction"] else frozenset(["not_fiction"])
    path = PILOT / "reviewed.tsv"
    if path.exists():
        with open(path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                labels[row["imdb"], row["task"]] = frozenset(row["labels"].split("|")) - {"none"}
                if row["borderline"] == "yes":
                    borderline.add((row["imdb"], row["task"]))
    return labels, borderline


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--clear", action="store_true", help="count borderline titles as not qualifying")
    args = parser.parse_args()
    labels, borderline = read_labels()
    if args.clear:
        labels |= dict.fromkeys(borderline, frozenset())
    pilot = defaultdict(list)  # (net, group, kind) -> labels of its pilot titles
    missing = Counter()
    for name in ("acts", "dna"):
        with open(PILOT / f"sample_{name}.tsv", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                if (row["imdb"], name) in labels:
                    pilot[row["net"], int(row["group"]), row["kind"]].append(labels[row["imdb"], name])
                else:
                    missing[row["net"]] += 1
    print("pilot titles without an answer:", dict(missing))
    n_files = Counter()
    episodes = defaultdict(lambda: defaultdict(Counter))  # net -> series -> score group -> episodes
    for row in read_scores():
        for net in CUTS:
            g = get_group(row, net)
            n_files[net, g, row["kind"]] += 1
            if row["kind"] == "series":
                episodes[net][row["unit"]][g] += 1
    # series with the same numbers of episodes per group are counted once, for speed
    patterns = {net: Counter(tuple(sorted(c.items())) for c in series.values()) for net, series in episodes.items()}
    rng = random.Random(SEED)
    out = ["works\tkind\t" + "\t".join(f"group {g}" for g in range(1, 7)) + "\testimate\tlow\thigh"]
    for target, (net, test) in TARGETS.items():
        groups = range(1, len(CUTS[net]) + 1)
        cells = {(g, k): [test(x) for x in pilot[net, g, k]] for g in groups for k in ("film", "series")}

        def films(share: dict) -> float:
            return sum(n_files[net, g, "film"] * share[g, "film"] for g in groups)

        def series(share: dict) -> float:
            total = 0.0
            for pattern, n in patterns[net].items():
                none = 1.0
                for g, n_episodes in pattern:
                    none *= (1 - share[g, "series"]) ** n_episodes
                total += n * (1 - none)
            return total
        share = {c: sum(v) / len(v) if v else 0.0 for c, v in cells.items()}
        draws = []
        for _ in range(N_BOOTSTRAP if any(any(v) for v in cells.values()) else 1):
            draws.append({c: sum(rng.choices(v, k=len(v))) / len(v) if v else 0.0 for c, v in cells.items()})
        for kind, calc in (("film", films), ("series", series)):
            values = sorted(calc(d) for d in (draws if kind == "film" else draws[:200]))
            shown = [f"{sum(cells[g, kind])}/{len(cells[g, kind])}" if g in groups else "" for g in range(1, 7)]
            low, high = values[int(0.05 * len(values))], values[int(0.95 * len(values))]
            out.append(f"{target}\t{kind}\t" + "\t".join(shown) + f"\t{calc(share):.0f}\t{low:.0f}\t{high:.0f}")
    text = "\n".join(out) + "\n"
    (PILOT / ("estimates_clear.tsv" if args.clear else "estimates.tsv")).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
