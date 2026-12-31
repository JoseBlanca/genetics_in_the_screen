"""Second round: psychiatry with 48 works. Writes results/psych_*.csv. Run: uv run runs/portrayals/private/analyse_psych.py"""
from collections import Counter
import numpy as np
from analyse import HERE, V, count, full_estimate, interval, read_answers, table, write
from posthoc import weighted
SEED, DRAWS = 20261236, 4_000
def main():
    works = [r for r in table(HERE/"baseline/field_works.csv") if r["drawn"] == "yes"]; full = {f: [r["portrayal"] for r in works if r["field"] == f] for f in ("psychiatric","genetics")}; settled = {r["imdb_id"]: r["portrayal"] for r in works if r["field"] == "psychiatric"}
    A, B, new = read_answers("psych", "a"), read_answers("psych", "b"), []
    for r in table(HERE/"sample_psych.csv"):
        a, b = A[r["unit"]], B.get(r["unit"])
        new.append({"unit": r["unit"], "title": r["title"], "round": "second", "settled": settled[r["imdb_id"]], "common": a[2]["value"], "lenient": a[2]["without_unblamed_harm"], "original_again": b[2]["value"] if b else "not_applicable", "coder1": a[0]["value"], "coder2": a[1]["value"],
            "harm": a[2]["harm"], "benefit": a[2]["benefit"], "against_will": a[2]["against_will"], "reason": a[2]["reason"]})
    old = table(HERE/"results/units.csv"); first = [{k: "first" if k == "round" else u[k] for k in new[0]} for u in old if u["part"] == "field" and u["field"] == "psychiatric"]; units = first + new
    if len(units) != 48 or any("cannot_tell" in (u["common"], u["lenient"], u["original_again"]) for u in units): raise ValueError("expected 48 works, all with a value")
    write("psych_units.csv", units); gen = [u for u in old if u["part"] == "field" and u["field"] == "genetics"]; rng = np.random.default_rng(SEED); est = []
    for name, X in (("first 16", first), ("new 32", new), ("all 48", units)):
        print("\n", name, "settled", count(u["settled"] for u in X))
        for rule in ("common","lenient"):
            c = Counter((u["settled"], u[rule]) for u in X); print("  ", rule, count(u[rule] for u in X), "same", sum(u["settled"] == u[rule] for u in X), {f"{a}>{b}": n for (a, b), n in c.items() if a != b})
            for level in ("negative","positive"):
                p, g = [(u["settled"], u[rule]) for u in X], [(u["settled"], u[rule]) for u in gen]; P, G = full["psychiatric"], full["genetics"]; re = lambda x: [x[i] for i in rng.integers(0, len(x), len(x))]
                bp = np.array([weighted(re(P), re(p), level) for _ in range(DRAWS)]); bg = np.array([weighted(re(G), re(g), level) for _ in range(DRAWS)]); e, eg = weighted(P, p, level), weighted(G, g, level); lo, hi = interval(bp); dlo, dhi = interval(bg-bp)
                est.append({"works": name, "rule": rule, "level": level, "settled_percent": f"{100*P.count(level)/len(P):.0f}", "weighted": f"{100*e:.0f}", "low": f"{100*lo:.0f}", "high": f"{100*hi:.0f}", "difference_estimator": f"{100*full_estimate(P, [a for a, _ in p], [b for _, b in p], level):.0f}",
                    "genetics_minus_psychiatry": f"{100*(eg-e):.0f}", "gap_low": f"{100*dlo:.0f}", "gap_high": f"{100*dhi:.0f}"}); print("     ", est[-1])
    write("psych_estimates.csv", est); two = []
    for name, X in (("first", first), ("second", new), ("both", units)):
        Y = [u for u in X if u["original_again"] != "not_applicable"]
        two.append({"round": name, "works": len(Y), **{f"{k}_negative": sum(u[k] == "negative" for u in Y) for k in ("settled","original_again","common","lenient")}, "settled_equals_original_again": sum(u["settled"] == u["original_again"] for u in Y), "settled_equals_common": sum(u["settled"] == u["common"] for u in Y),
            "original_again_equals_common": sum(u["original_again"] == u["common"] for u in Y), "negative_only_with_common": sum(u["common"] == "negative" != u["original_again"] for u in Y), "negative_only_with_original_again": sum(u["common"] != "negative" == u["original_again"] for u in Y)}); print(two[-1])
    write("psych_rule_or_coder.csv", two)
    print("\nchanged:"); [print("  ", u["round"], u["title"], u["settled"], ">", u["common"], "| lenient", u["lenient"], "| original again", u["original_again"], "| coders", u["coder1"], u["coder2"]) for u in units if u["settled"] != u["common"]]
if __name__ == "__main__": main()
