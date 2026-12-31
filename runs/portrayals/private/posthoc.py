"""Added after the results were seen (method review, 2026-12-29): the change projected to each field by the works' settled value, since the samples do not hold
the settled values in the field's proportions. A settled value with no work in the sample is taken as unchanged, and counted. Writes results/weighted.csv.
Run: uv run runs/portrayals/private/posthoc.py"""
import numpy as np
from analyse import DRAWS, FIELDS, HERE, V, interval, table, write
SEED = 20261234
def weighted(full, pairs, level):
    """Share of `level` in the field if its works of each settled value moved as the sampled works of that value did."""
    out = 0.0
    for v in V:
        moved = [new == level for old, new in pairs if old == v]
        out += full.count(v)/len(full)*(np.mean(moved) if moved else float(v == level))
    return out
if __name__ == "__main__":
    # the case of a hand count: field 5 negative, 5 positive; sampled: negative stays, one positive of two turns negative: .5 + .5*.5
    assert np.isclose(weighted(["negative"]*5+["positive"]*5, [("negative","negative"),("positive","negative"),("positive","positive")], "negative"), 0.75)
    units = [u for u in table(HERE/"results/units.csv") if u["part"] == "field"]; works = [r for r in table(HERE/"baseline/field_works.csv") if r["drawn"] == "yes"]; rng = np.random.default_rng(SEED); rows = []
    for level in ("negative","positive"):
        for new in ("common","lenient"):
            e, b = {}, {}
            for f in FIELDS:
                full = [r["portrayal"] for r in works if r["field"] == f]; pairs = [(u["settled"], u[new]) for u in units if u["field"] == f]; e[f] = weighted(full, pairs, level)
                b[f] = np.array([weighted([full[i] for i in rng.integers(0, len(full), len(full))], [pairs[i] for i in rng.integers(0, len(pairs), len(pairs))], level) for _ in range(DRAWS//5)])
                rows.append({"level": level, "rule": new, "field": f, "settled_percent": f"{100*full.count(level)/len(full):.0f}", "percent": f"{100*e[f]:.0f}", "low": f"{100*interval(b[f])[0]:.0f}", "high": f"{100*interval(b[f])[1]:.0f}", "field_works_of_values_not_sampled": sum(full.count(v) for v in V if v not in {p[0] for p in pairs})})
            for r in rows[-len(FIELDS):]: d = b["genetics"]-b[r["field"]]; r |= {"genetics_minus_field": f"{100*(e['genetics']-e[r['field']]):.0f}", "gap_low": f"{100*interval(d)[0]:.0f}", "gap_high": f"{100*interval(d)[1]:.0f}"}
    write("weighted.csv", rows); [print(*r.values()) for r in rows]
