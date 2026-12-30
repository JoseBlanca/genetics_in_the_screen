"""Not in the plan: chosen after seeing the results, to read them. Run: uv run runs/treatments/main/private/after.py. Writes results/after_*.csv."""
import importlib.util
import sys
from collections import Counter

import analyse as N

spec = importlib.util.spec_from_file_location("earlier_analysis", N.ROOT / "runs/explore/comparable_care/analyse.py")
KINDS = {"nobody": {"nobody"}, "somebody": {"given", "unclear", "taken"}, "taken": {"taken"}, "given or unclear": {"given", "unclear"}}

FEW = 10  # Guessed: with fewer works the resampling says too little.


def main():
    works = N.read_run()
    weights = N.draw_weights(works)
    paid, gaps, got = [], [], {}
    for name, kinds in KINDS.items():
        for key in ("value", "without_cost_to_others"):
            view = {k: w | {"treatments": [t | {"without_cost_to_others": t["value"] if t["without_cost_to_others"] == "not_applicable" else t["without_cost_to_others"]} for t in w["treatments"]]} for k, w in works.items()}
            got[name, key], used, silent = N.select(view, step=1, key=key, keep=lambda _w, t, kinds=kinds: N.others_pay(t) in kinds)
            paid += [(key, *r[1:]) for r in N.describe_levels("after", name, "A", got[name, key], used, silent, weights, key)]
            gaps += [(key, *r[1:]) for r in N.describe_differences("after", name, "A", got[name, key], weights)]
    for f in N.FIELDS:  # Within a field: nobody pays minus somebody pays. Some works have both kinds, so no Newcombe interval; no interval at all under ten works.
        a, b = got["nobody", "value"], got["somebody", "value"]
        if N.mean_of(b, f)[1]:
            gaps.append(("value", "nobody pays - somebody pays", "A", f, N.mean_of(a, f)[1], N.mean_of(b, f)[1], N.pct(N.mean_of(a, f)[0] - N.mean_of(b, f)[0]), *(map(N.pct, N.limits(N.draw_means(a, f, weights) - N.draw_means(b, f, weights))) if N.mean_of(b, f)[1] >= FEW else ("-", "-")), "-", "-"))
    # What the main gap rests on: neutral counted with positive, and what others lose left out of the judgement.
    more = []
    told = lambda v: "positive" if v in {"positive", "neutral"} else v  # noqa: E731
    lenient = {k: w | {"treatments": [t | {"value": told(t["value"])} for t in w["treatments"]]} for k, w in works.items()}
    for side, harmless in (("A", False), ("B", True)):
        for name, ws, step, key in (("positive or neutral, comparable", lenient, 2, "value"), ("cost to others left out of the judgement, no harm shown, whoever pays", view, 1, "without_cost_to_others")):
            x = N.select(ws, step=step, key=key, harmless_work=harmless)[0]
            more += [(name, side, f, N.mean_of(x, f)[1], "-", N.pct(N.mean_of(x, f)[0]), "-", "-", "-", "-") for f in N.FIELDS]
            more += [(name, side, *r[3:]) for r in N.describe_differences(name, "-", side, x, weights)]
    N.write("after_choices.csv", ("choice", "works_with_harm", "field_or_comparison", "works_1", "works_2", "value_or_difference", "low", "high", "low_newcombe", "high_newcombe"), more)
    N.write("after_payers.csv", ("judged", "others_pay", "works_with_harm", "field", "works", "works_nobody_could_judge", "treatments", *N.VALUES, "value", "low", "high", "low_wilson", "high_wilson"), paid)
    N.write("after_gaps.csv", ("judged", "others_pay", "works_with_harm", "comparison", "works_1", "works_2", "difference", "low", "high", "low_newcombe", "high_newcombe"), gaps)
    for f in N.FIELDS:
        ts = [(i, t) for (g, i), w in works.items() if g == f for t in w["treatments"] if N.belongs(t, f, w["acts"]) and N.qualifies(t, 1)]
        p = [x for x in ts if N.others_pay(x[1]) != "nobody"]
        print(f, "helped, no harm:", len(ts), "treatments in", len({i for i, _ in ts}), "works; somebody pays:", len(p), "in", len({i for i, _ in p}), Counter(N.others_pay(t) for _, t in p), "| not positive, comparable:", Counter((t["value"], t["weight"], t["lasts"]) for _, t in ts if N.qualifies(t) and t["value"] != "positive").most_common(6))
    compare_verdicts(works)


def compare_verdicts(works):
    """The same acts under both codings: the earlier verdict against the present value."""
    old = importlib.util.module_from_spec(spec)
    sys.path.append(str(N.ROOT / "runs/explore/comparable_care"))
    spec.loader.exec_module(old)
    ws = old.works()
    for f in N.FIELDS:
        c = Counter()
        for (g, i), w in works.items():
            for t in w["treatments"] if g == f else ():
                if N.belongs(t, f, w["acts"]) and N.qualifies(t):
                    for o in set(t["orders"]) & set(w["acts"]):
                        c[old.verdict(ws[f, i], o), t["value"]] += 1
        print(f, "acts: earlier verdict, present value", dict(c.most_common()))


if __name__ == "__main__":
    main()
