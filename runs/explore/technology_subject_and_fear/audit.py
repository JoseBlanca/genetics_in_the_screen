"""Part 1: is "dangers differ more between technologies than between periods" right? Reproduction, intervals, works with
several technologies, the same work compared with itself, batch 7. Writes audit_fst.csv, audit_profiles.csv.
Run: uv run runs/explore/technology_subject_and_fear/audit.py"""
import numpy as np
import pandas as pd
from common import OUT, PREVIOUS, SEED, fst, write

rng = np.random.default_rng(SEED)
works = pd.read_csv(PREVIOUS / "works_table.csv", keep_default_na=False)
long = pd.read_csv(PREVIOUS / "works_long.csv", keep_default_na=False)
links = pd.read_csv(PREVIOUS / "links.csv", keep_default_na=False)
C = pd.read_csv(PREVIOUS / "concerns.csv")
TECHS = [t for t in pd.read_csv(PREVIOUS / "technologies.csv").technology if t != "Method not named"]
CONCERNS = [c for c in dict.fromkeys(C.concern) if c != "Fear turned on science"]
free = set(C[C.tied_to_technology == "no"].warning)
# Codes whose sheet fixes the subject or the product too: A1 (creatures), A2-A4 (germs), A5 A9 (people), A10, B4, B7, C2.
subject_free = free - {"B4"}
decade = np.where(works.year < 1970, -1, works.year // 10 - 197)
held = links[links.stance != "rejected"]


def wide(kind, values):
    x = long[long["set"] == kind].assign(v=1).pivot_table(index="imdb_id", columns="value", values="v", fill_value=0)
    return x.reindex(index=works.imdb_id, columns=values, fill_value=0).fillna(0).to_numpy(float)


def tied(codes=None):
    """Rows: a work and one of its technologies; columns: the dangers traced to that technology."""
    k = held[held.warning.isin(codes)] if codes else held
    seen = set(zip(k.imdb_id, k.technology, k.concern))
    return np.array([[(i, t, c) in seen for c in CONCERNS] for i, t in ROWS], float)


T = wide("technology", TECHS)
ROWS = [(works.imdb_id[i], TECHS[j]) for i in range(len(works)) for j in np.flatnonzero(T[i])]
row_work = np.array([i for i in range(len(works)) for _ in np.flatnonzero(T[i])])
row_tech = np.array([j for i in range(len(works)) for j in np.flatnonzero(T[i])])
per_work = T.sum(axis=1)
concern_all, goods = wide("concern", CONCERNS), wide("good", ["welfare", "freedom", "dignity", "possession", "belonging", "security", "received_order", "knowledge", "esteem", "integrity"])
tens = wide("tension", sorted(long[long["set"] == "tension"].value.unique()))
only_free = np.array([[bool(set(held[(held.imdb_id == i)].warning) & free & set(C[C.concern == c].warning)) for c in CONCERNS] for i in works.imdb_id], float)


def relabel(g):
    return np.unique(g, return_inverse=True)[1]


def analyse(name, x, g, cluster, w=None, within=None, perm=500, boot=300):
    g = relabel(g)
    k = g.max() + 1
    w = np.ones(len(x)) if w is None else w
    v = fst(x, g, k, w, cluster)
    ids = np.unique(cluster)
    where = {i: np.flatnonzero(cluster == i) for i in ids}
    draws = []
    for _ in range(boot):
        pick = rng.choice(ids, len(ids))
        i = np.concatenate([where[p] for p in pick])
        cl = np.concatenate([np.full(len(where[p]), n) for n, p in enumerate(pick)])
        if len(np.unique(g[i])) == k:
            draws.append(fst(x[i], g[i], k, w[i], cl))
    draws = np.array(draws) - np.mean(draws) + v
    null = []
    for _ in range(perm):
        h = g.copy()
        if within is None:
            h = g[rng.permutation(len(g))]
        else:
            for i in ids:
                h[where[i]] = g[rng.permutation(where[i])]
        null.append(fst(x, h, k, w, cluster))
    return {"comparison": name, "rows": len(x), "works": len(ids), "groups": int(k), "smallest_group": int(np.bincount(g).min()), "fst": v, "low": np.percentile(draws, 2.5), "high": np.percentile(draws, 97.5), "chance_95": np.percentile(null, 95), "p": (1 + np.sum(np.array(null) >= v)) / (perm + 1)}


v1 = (works["sample"] == "v1").to_numpy()
ok = v1 & (decade >= 0)
solo = ok & (per_work == 1)
gt = T[solo].argmax(axis=1)
use = np.isin(gt, np.flatnonzero(np.bincount(gt, minlength=12) >= 8))
idx = np.flatnonzero(solo)[use]
rows = []
for name, x in (("12 dangers", concern_all), ("dangers, only warnings not naming a technology", only_free), ("goods harmed", goods), ("tensions", tens)):
    rows += [analyse(f"works with one technology, {name}: by technology", x[idx], gt[use], idx), analyse(f"works with one technology, {name}: by decade", x[idx], decade[idx], idx)]
r = np.isin(row_work, np.flatnonzero(ok))
W = 1 / per_work[row_work[r]]
for name, x in (("dangers traced to the technology", tied()), ("traced, only warnings not naming a technology", tied(free)), ("traced, nor the subject", tied(subject_free))):
    rows += [analyse(f"all works, {name}: by technology", x[r], row_tech[r], row_work[r], W), analyse(f"all works, {name}: by decade", x[r], decade[row_work[r]], row_work[r], W)]
    m = r & (per_work[row_work] >= 2)
    rows.append(analyse(f"works with several technologies, {name}: by technology, years and works held (labels shuffled inside each work)", x[m], row_tech[m], row_work[m], 1 / per_work[row_work[m]], within=True))
for name, x in (("all the dangers of the work", concern_all), ("goods harmed", goods), ("tensions", tens)):
    rows += [analyse(f"all works, {name}, not traced: by technology", x[row_work[r]], row_tech[r], row_work[r], W), analyse(f"all works, {name}, not traced: by decade", x[row_work[r]], decade[row_work[r]], row_work[r], W)]
b7 = np.isin(row_work, np.flatnonzero(~v1))
big = b7 & np.isin(row_tech, np.flatnonzero(np.bincount(row_tech[b7], minlength=12) >= 8))
for name, x in (("dangers traced to the technology", tied()), ("traced, only warnings not naming a technology", tied(free))):
    rows += [analyse(f"BATCH 7, {name}: by technology", x[big], row_tech[big], row_work[big], 1 / per_work[row_work[big]]), analyse(f"BATCH 7, {name}: by decade", x[big], decade[row_work[big]], row_work[big], 1 / per_work[row_work[big]])]
table = pd.DataFrame(rows)
write(table, "audit_fst.csv")

# The profiles themselves: does batch 7 show the same dangers for the same technology?
prof = []
for name, x in (("12 dangers", tied()), ("not naming a technology", tied(free)), ("nor the subject", tied(subject_free))):
    both = [t for t in range(12) if (big & (row_tech == t)).sum() >= 8]
    a, b = (np.array([x[s & (row_tech == t)].mean(axis=0) for t in both]) for s in (r, big))
    da, db = a - a.mean(axis=0), b - b.mean(axis=0)  # what is peculiar to the technology
    v = np.corrcoef(da.ravel(), db.ravel())[0, 1]
    null = [np.corrcoef(da.ravel(), db[rng.permutation(len(both))].ravel())[0, 1] for _ in range(5000)]
    prof.append({"warnings": name, "technologies": len(both), "correlation_of_deviations_v1_batch7": v, "p_technologies_shuffled": np.mean(np.array(null) >= v)})
write(pd.DataFrame(prof), "audit_profiles.csv")
print(table.round(3).to_string(), pd.DataFrame(prof).round(4).to_string(), sep="\n")
