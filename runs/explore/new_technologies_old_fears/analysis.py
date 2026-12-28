"""Do the technologies of genetics fiction change more over time than its moral concerns? Every table (see README.md).

Reads what prepare.py writes. Run: uv run runs/explore/new_technologies_old_fears/analysis.py
Change between periods is Hudson's F_ST over yes/no categories: for two periods, the squared difference of the shares
less what the sample sizes alone give, over the total variation; sums over categories and pairs of periods, then the ratio.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment

OUT = Path(__file__).parent
SEED, BOOT, PERM = 20261228, 1000, 1000
rng = np.random.default_rng(SEED)
works = pd.read_csv(OUT / "works_table.csv", dtype=str, keep_default_na=False)
works["year"] = works.year.astype(int)
long = pd.read_csv(OUT / "works_long.csv", dtype=str, keep_default_na=False)
links = pd.read_csv(OUT / "links.csv", dtype=str, keep_default_na=False)
GROUP = pd.read_csv(OUT / "technologies.csv").set_index("technology").group.to_dict()
CONCERN = pd.read_csv(OUT / "concerns.csv").set_index("warning").concern.to_dict()
TECHS = [t for t in GROUP if t != "Method not named"]
CONCERNS = [c for c in dict.fromkeys(CONCERN.values()) if c != "Fear turned on science"]
WARNINGS = list(CONCERN)
FEARS = {"bad science": ("A6", "A2", "B5", "B6", "B4", "A10"), "oppression": ("B1", "B2", "B9", "C3", "B10", "C1", "B7", "D1", "D2", "A8"), "weapons": ("A3", "A4", "B3"),
         "altered nature": ("A5", "C2", "C4"), "creation rebels": ("A1", "A7", "A9"), "defying death": ("C5",)}  # the curator's, fear_wheel.py
TIED = set(pd.read_csv(OUT / "concerns.csv").query("tied_to_technology != 'no'").warning)
GOODS = ["welfare", "freedom", "dignity", "possession", "belonging", "security", "received_order", "knowledge", "esteem", "integrity"]
DECADES = ["before 1970", "1970s", "1980s", "1990s", "2000s", "2010s", "2020s"]
BROAD = ["before 1980", "1980-99", "2000-09", "2010 on"]


def decade(y):
    return DECADES[0] if y < 1970 else f"{y // 10 * 10}s"


def broad(y):
    return BROAD[0] if y < 1980 else BROAD[1] if y < 2000 else BROAD[2] if y < 2010 else BROAD[3]


works["decade"], works["broad"] = works.year.map(decade), works.year.map(broad)


def write(table, name):
    table.to_csv(OUT / name, index=False, lineterminator="\n", float_format="%.4f")


def matrix(kind, values):
    """Works by categories, yes or no, in the order of `works`."""
    x = long[long["set"] == kind].assign(v=1).pivot_table(index="imdb_id", columns="value", values="v", fill_value=0)
    return x.reindex(index=works.imdb_id, columns=values, fill_value=0).fillna(0).to_numpy(float)


def merge(x, names, group_of, order):
    return np.column_stack([x[:, [i for i, n in enumerate(names) if group_of.get(n) == g]].max(axis=1) for g in order])


T, C, W, G = matrix("technology", TECHS), matrix("concern", CONCERNS), matrix("warning", WARNINGS), matrix("good", GOODS)


def wilson(k, n):
    if n == 0:
        return np.nan, np.nan
    z, p = 1.959964, k / n
    mid, half = (p + z * z / (2 * n)) / (1 + z * z / n), z / (1 + z * z / n) * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, mid - half), min(1.0, mid + half)


# ---- change between periods ----


def parts(x, g, k, w=None):
    """Per category: summed over pairs of periods, the variation between them (corrected) and the total."""
    w = np.ones(len(x)) if w is None else w
    onehot = np.zeros((k, len(x)))
    onehot[g, np.arange(len(x))] = w
    total = onehot.sum(axis=1)
    p = onehot @ x / total[:, None]
    n = total**2 / (onehot**2).sum(axis=1)
    within = p * (1 - p) / (n[:, None] - 1)
    num, den = np.zeros(x.shape[1]), np.zeros(x.shape[1])
    for a in range(k):
        for b in range(a + 1, k):
            num += (p[a] - p[b]) ** 2 - within[a] - within[b]
            den += p[a] * (1 - p[b]) + p[b] * (1 - p[a])
    return num, den


def fst(x, g, k, w=None):
    num, den = parts(x, g, k, w)
    return num.sum() / den.sum()


def points(x, g, k, w=None):
    """The typical (root mean square) difference between two periods in a category, in points, corrected."""
    num, _ = parts(x, g, k, w)
    return 100 * np.sqrt(max(0.0, num.mean() / (k * (k - 1) / 2)))


def jsd(x, g, k):
    """Jensen-Shannon divergence (bits) between the periods' mixes; a work's mentions share one vote."""
    keep = x.sum(axis=1) > 0
    y, h = x[keep] / x[keep].sum(axis=1, keepdims=True), g[keep]
    m = np.array([y[h == a].mean(axis=0) for a in range(k)])
    ent = lambda q: -(q[q > 0] * np.log2(q[q > 0])).sum()  # noqa: E731
    return ent(m.mean(axis=0)) - np.mean([ent(q) for q in m])


def resample(g, k):
    return np.concatenate([rng.choice(i, len(i)) for i in (np.flatnonzero(g == a) for a in range(k))])


def interval(draws, value):
    """Basic interval of a bootstrap, centred on the estimate: redrawing adds noise that the correction leaves in."""
    draws = np.asarray(draws) - np.mean(draws) + value
    return np.percentile(draws, 2.5), np.percentile(draws, 97.5)


def compare(name, a, b, keep, period, order, w=None, boot=BOOT, labels=("technologies", "concerns")):
    """One row: how much each of two sets of categories changes, and the difference."""
    ok = keep & period.isin(order).to_numpy()
    g = period[ok].map({p: i for i, p in enumerate(order)}).to_numpy(int)
    k, a, b = len(order), a[ok], b[ok]
    w = None if w is None else w[ok]
    fa, fb = fst(a, g, k, w), fst(b, g, k, w)
    da, db = [], []
    for _ in range(boot):
        i = resample(g, k)
        wi = None if w is None else w[i]
        da.append(fst(a[i], g[i], k, wi)), db.append(fst(b[i], g[i], k, wi))
    da, db = np.array(da), np.array(db)
    null = np.array([(fst(a[i], g, k, w if w is None else w[i]), fst(b[i], g, k, w if w is None else w[i])) for i in (rng.permutation(len(g)) for _ in range(300))])
    lo, hi = interval(da - db, fa - fb)
    return {"variant": name, "works": int(ok.sum()), "smallest_period": int(np.bincount(g, minlength=k).min()), "periods": k, "first_set": labels[0], "second_set": labels[1],
            "n_first": a.shape[1], "n_second": b.shape[1], "fst_first": fa, "first_low": interval(da, fa)[0], "first_high": interval(da, fa)[1],
            "fst_second": fb, "second_low": interval(db, fb)[0], "second_high": interval(db, fb)[1], "difference": fa - fb, "difference_low": lo, "difference_high": hi,
            "points_first": points(a, g, k, w), "points_second": points(b, g, k, w),
            "chance_first_95": np.percentile(null[:, 0], 95), "chance_second_95": np.percentile(null[:, 1], 95),
            "p_first": (1 + (null[:, 0] >= fa).sum()) / 301, "p_second": (1 + (null[:, 1] >= fb).sum()) / 301}


v1 = (works["sample"] == "v1").to_numpy()
FROM70, FROM80 = DECADES[1:], DECADES[2:]
D = works.decade
all_ = np.ones(len(works), bool)
central, films = (works.relevance == "central").to_numpy(), (works.type == "film").to_numpy()
boosted = works.groups.map(lambda s: bool(set(s.split("|")) & {"eugenics", "nature_nurture"})).to_numpy()

# Weights: each coded work stands for the catalogue works of its broad period and draw group (as attention_and_warnings).
pop = pd.read_csv(OUT.parents[2] / "results/why_they_fear_us/v1/inputs/population.csv", dtype=str, keep_default_na=False)
pop = pop[(pop.documentary == "no") & ((pop.groups.str.contains("eugenics|nature_nurture")) | (pop.groups.str.contains("genetics") & (pop.prominence == "plot_theme")))]
cell = [f"{broad(int(y))}|{bool(set(s.split('|')) & {'eugenics', 'nature_nurture'})}" for y, s in zip(pop.year, pop.groups)]
target = pd.Series(cell).value_counts()
mine = pd.Series([f"{b}|{x}" for b, x in zip(works.broad, boosted)])
have = mine[v1].value_counts()
weight = mine.map(target / have).fillna(0).to_numpy(float)

T5 = merge(T, TECHS, GROUP, list(dict.fromkeys(GROUP[t] for t in TECHS)))
F6 = np.column_stack([W[:, [WARNINGS.index(c) for c in codes]].max(axis=1) for codes in FEARS.values()])
free = [c for c in WARNINGS if c not in TIED]
Cfree = merge(W[:, [WARNINGS.index(c) for c in free]], free, CONCERN, [c for c in CONCERNS if any(CONCERN[x] == c for x in free)])
Cend = merge(matrix("warning_endorsed", WARNINGS), WARNINGS, CONCERN, CONCERNS)
Ccen = merge(matrix("warning_central", WARNINGS), WARNINGS, CONCERN, CONCERNS)
T13 = matrix("technology", list(GROUP))
SUFF = matrix("sufferers", ["humanity", "population", "made_beings", "subjects", "family", "individuals"])
TENS = matrix("tension", sorted(long[long["set"] == "tension"].value.unique()))
no_germs = [i for i, t in enumerate(TECHS) if t != "Made or weaponised germs"]
no_breeding = [i for i, t in enumerate(TECHS) if t != "Breeding and sterilisation"]

rows = [
    compare("MAIN: 12 technologies, 12 concerns, decades from 1970", T, C, v1, D, FROM70),
    compare("technologies in 6 groups, the curator's 6 fears", T5, F6, v1, D, FROM70),
    compare("the 28 warnings one by one", T, W, v1, D, FROM70, labels=("technologies", "warnings")),
    compare("the goods harmed (10), coded without the list of warnings", T, G, v1, D, FROM70, labels=("technologies", "goods harmed")),
    compare("the tensions staged", T, TENS, v1, D, FROM70, labels=("technologies", "tensions")),
    compare("who suffers (6 sizes)", T5, SUFF, v1, D, FROM70, labels=("technology groups", "sufferers")),
    compare("only warnings not tied to a technology by their wording", T, Cfree, v1, D, FROM70),
    compare("only warnings the work endorses", T, Cend, v1, D, FROM70),
    compare("only central warnings", T, Ccen, v1, D, FROM70),
    compare("with 'method not named' as a technology", T13, C, v1, D, FROM70),
    compare("without breeding and sterilisation", T[:, no_breeding], C, v1, D, FROM70),
    compare("without made germs", T[:, no_germs], C, v1, D, FROM70),
    compare("with before 1970 as a period", T, C, v1, D, DECADES),
    compare("from 1980", T, C, v1, D, FROM80),
    compare("from 1990", T, C, v1, D, DECADES[3:]),
    compare("four broad periods", T, C, v1, works.broad, BROAD),
    compare("two periods: 1970-1999, 2000 on", T, C, v1, works.year.map(lambda y: "a" if 1970 <= y < 2000 else "b" if y >= 2000 else "x"), ["a", "b"]),
    compare("the ends only: 1970-1989, 2010 on", T, C, v1, works.year.map(lambda y: "a" if 1970 <= y < 1990 else "b" if y >= 2010 else "x"), ["a", "b"]),
    compare("the ends only, goods harmed", T, G, v1, works.year.map(lambda y: "a" if 1970 <= y < 1990 else "b" if y >= 2010 else "x"), ["a", "b"], labels=("technologies", "goods harmed")),
    compare("the ends only, v1 and batch 7", T, C, all_, works.year.map(lambda y: "a" if 1970 <= y < 1990 else "b" if y >= 2010 else "x"), ["a", "b"]),
    compare("films only", T, C, v1 & films, D, FROM70),
    compare("without series", T, C, v1 & (works.type != "series").to_numpy(), D, FROM70),
    compare("genetics central", T, C, v1 & central, D, FROM70),
    compare("without the eugenics and nature-nurture draws", T, C, v1 & ~boosted, D, FROM70),
    compare("weighted by the draws", T, C, v1, D, FROM70, weight),
    compare("v1 and batch 7 together", T, C, all_, D, FROM70),
    compare("batch 7 alone (1990s to 2020s)", T, C, ~v1, D, DECADES[3:]),
    compare("batch 7 alone, two periods: 1990-2009, 2010 on", T, C, ~v1, works.year.map(lambda y: "a" if 1990 <= y < 2010 else "b" if y >= 2010 else "x"), ["a", "b"]),
]
variants = pd.DataFrame(rows)
write(variants, "change_variants.csv")

# ---- shares per period ----
rows = []
for kind, names, x in (("technology", list(GROUP), T13), ("concern", CONCERNS + ["Fear turned on science", "Outside the list"], matrix("concern", CONCERNS + ["Fear turned on science", "Outside the list"])),
                       ("good harmed", GOODS, G), ("warning", WARNINGS, W), ("word", ["word: genome editing", "word: artificial womb", "word: test tube or in vitro", "word: insemination"],
                        matrix("word", ["word: genome editing", "word: artificial womb", "word: test tube or in vitro", "word: insemination"]))):
    for scheme, col, order in (("decade", D, DECADES), ("broad", works.broad, BROAD)):
        for p in order:
            m = v1 & (col == p).to_numpy()
            for j, name in enumerate(names):
                k, n = int(x[m, j].sum()), int(m.sum())
                lo, hi = wilson(k, n)
                rows.append({"kind": kind, "category": name, "scheme": scheme, "period": p, "works_with": k, "works": n, "share": k / n, "low": lo, "high": hi,
                             "weighted_share": (x[m, j] * weight[m]).sum() / weight[m].sum()})
shares = pd.DataFrame(rows)
write(shares, "shares_by_period.csv")

# ---- each category: how much it changes, and how sure we are ----
ok70 = v1 & D.isin(FROM70).to_numpy()
g70 = D[ok70].map({p: i for i, p in enumerate(FROM70)}).to_numpy(int)


def bh(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty(len(p))
    out[o] = np.minimum(q, 1)
    return out


early, late = v1 & works.year.between(1970, 1989).to_numpy(), v1 & (works.year >= 2010).to_numpy()
rows = []
perms = [rng.permutation(ok70.sum()) for _ in range(PERM)]
for kind, names, x in (("technology", TECHS, T), ("concern", CONCERNS, C), ("warning", WARNINGS, W), ("good harmed", GOODS, G)):
    num, den = parts(x[ok70], g70, 6)
    null = np.array([parts(x[ok70][i], g70, 6)[0] for i in perms])
    for j, name in enumerate(names):
        a, b = x[early, j], x[late, j]
        d, se = b.mean() - a.mean(), np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
        dec = [x[ok70][g70 == i, j].mean() for i in range(6)]
        rows.append({"kind": kind, "category": name, "share_all": x[ok70, j].mean(), "share_1970_89": a.mean(), "share_2010_on": b.mean(), "difference": d, "low": d - 1.96 * se, "high": d + 1.96 * se,
                     "within_15_points": bool(d - 1.96 * se > -0.15 and d + 1.96 * se < 0.15), "largest_less_smallest_decade": max(dec) - min(dec), "fst": num[j] / den[j] if den[j] else np.nan, "p": (1 + (null[:, j] >= num[j]).sum()) / (PERM + 1)})
cat = pd.DataFrame(rows)
cat["q"] = cat.groupby("kind").p.transform(bh)
write(cat, "change_by_category.csv")

# ---- is it only that the concerns are broader? ----
xW, xT = W[ok70], T[ok70]
fT = fst(xT, g70, 6)
rows = []
sizes = pd.Series([CONCERN[w] for w in WARNINGS if CONCERN[w] in CONCERNS]).value_counts().to_numpy()
idx = [i for i, w in enumerate(WARNINGS) if CONCERN[w] in CONCERNS]
f_random = []
for _ in range(1000):
    o, cut = rng.permutation(idx), np.cumsum(sizes)[:-1]
    f_random.append(fst(np.column_stack([xW[:, s].max(axis=1) for s in np.split(o, cut)]), g70, 6))
rows.append({"check": "the 27 warnings thrown at random into 12 groups of the same sizes", "compared_with": "12 technologies", "value": np.median(f_random), "low": np.percentile(f_random, 2.5), "high": np.percentile(f_random, 97.5),
             "reference": fT, "share_of_draws_below_reference": np.mean(np.array(f_random) < fT)})
for k in (3, 4, 5, 6, 8):
    ft, fw = [], []
    for _ in range(500):
        a = np.array_split(rng.permutation(12), k)
        b = np.array_split(rng.permutation(12), k)
        ft.append(fst(np.column_stack([xT[:, s].max(axis=1) for s in a]), g70, 6))
        fw.append(fst(np.column_stack([C[ok70][:, s].max(axis=1) for s in b]), g70, 6))
    rows.append({"check": f"both thrown at random into {k} groups", "compared_with": f"technologies in {k} random groups", "value": np.median(fw), "low": np.percentile(fw, 2.5), "high": np.percentile(fw, 97.5),
                 "reference": np.median(ft), "share_of_draws_below_reference": np.mean(np.array(fw) < np.array(ft))})
for name, x, names in (("warnings", xW, WARNINGS), ("concerns", C[ok70], CONCERNS)):
    cost = np.abs(np.arcsin(np.sqrt(xT.mean(axis=0)))[:, None] - np.arcsin(np.sqrt(x.mean(axis=0)))[None, :])
    i, j = linear_sum_assignment(cost)
    a, b = xT[:, i], x[:, j]
    ds = []
    for _ in range(BOOT):
        s = resample(g70, 6)
        ds.append(fst(a[s], g70[s], 6) - fst(b[s], g70[s], 6))
    lo, hi = interval(ds, fst(a, g70, 6) - fst(b, g70, 6))
    rows.append({"check": f"each technology paired with the {name[:-1]} of nearest frequency (mean gap {100 * np.abs(a.mean(axis=0) - b.mean(axis=0)).mean():.1f} points)", "compared_with": "difference technologies less " + name,
                 "value": fst(b, g70, 6), "low": lo, "high": hi, "reference": fst(a, g70, 6), "share_of_draws_below_reference": np.nan})
write(pd.DataFrame(rows), "granularity_checks.csv")

# ---- the mix, and the ranks ----
rows = []
for name, x in (("12 technologies", xT), ("12 concerns", C[ok70]), ("27 warnings", xW[:, idx]), ("10 goods harmed", G[ok70])):
    null = [jsd(x[i], g70, 6) for i in perms[:500]]
    v = jsd(x, g70, 6)
    e, l_ = x[np.isin(g70, [0, 1])].mean(axis=0), x[np.isin(g70, [4, 5])].mean(axis=0)
    rows.append({"set": name, "jsd_bits": v, "jsd_expected_by_chance": np.mean(null), "jsd_beyond_chance": v - np.mean(null), "p": (1 + np.sum(np.array(null) >= v)) / 501,
                 "rank_correlation_1970_89_with_2010_on": pd.Series(e).corr(pd.Series(l_), method="spearman"),
                 "top_4_kept": len(set(np.argsort(-e)[:4]) & set(np.argsort(-l_)[:4]))})
write(pd.DataFrame(rows), "mix_and_ranks.csv")

# ---- anything new? what was already there before 1980 ----
rows = []
old = np.flatnonzero(v1 & (works.year < 1980).to_numpy())
new = np.flatnonzero(v1 & (works.year >= 2000).to_numpy())
for kind, names, x in (("technology", TECHS, T), ("concern", CONCERNS, C), ("warning", WARNINGS, W)):
    draws = [(x[rng.choice(new, len(old), replace=False)].sum(axis=0) > 0).sum() for _ in range(2000)]
    absent = [n for j, n in enumerate(names) if x[old, j].sum() == 0]
    rows.append({"kind": kind, "categories": len(names), "works_before_1980": len(old), "present_before_1980": len(names) - len(absent), "present_in_as_many_works_from_2000_median": np.median(draws),
                 "low": np.percentile(draws, 2.5), "high": np.percentile(draws, 97.5), "absent_before_1980": "; ".join(absent)})
write(pd.DataFrame(rows), "novelty.csv")
first = [{"kind": kind, "category": n, "first_year": int(works.year[x[:, j] > 0].min()), "first_title": works.title[(works.year == works.year[x[:, j] > 0].min()) & (x[:, j] > 0)].iloc[0],
          "third_work_year": int(works.year[x[:, j] > 0].sort_values().iloc[2])} for kind, names, x in (("technology", TECHS, T), ("warning", WARNINGS, W)) for j, n in enumerate(names)]
write(pd.DataFrame(first), "first_appearances.csv")

# ---- do the concerns move only as the technologies do? ----


def fit(x, y, ridge=1.0):
    """Logistic regression with a small ridge penalty (Newton); returns the fitted chances."""
    z = np.column_stack([np.ones(len(x)), x])
    b, pen = np.zeros(z.shape[1]), np.diag([1e-6] + [ridge] * x.shape[1])
    for _ in range(30):
        p = 1 / (1 + np.exp(-z @ b))
        b = b + np.linalg.solve((z * (p * (1 - p))[:, None]).T @ z + pen, z.T @ (y - p) - pen @ b)
    return 1 / (1 + np.exp(-z @ b))


def predicted_change(t, c, g):
    """Points: the change of the concerns that the change of technologies alone would bring, what was seen, and what is
    left once the technologies are held constant (all corrected for the sample sizes)."""
    hat = np.column_stack([fit(t, c[:, j]) for j in range(c.shape[1])])
    k = g.max() + 1
    n = np.bincount(g)
    mean = lambda m: np.array([m[g == a].mean(axis=0) for a in range(k)])  # noqa: E731
    mh, res = mean(hat), mean(c - hat)
    vh = np.array([hat[g == a].var(axis=0, ddof=1) / n[a] for a in range(k)])
    vr = np.array([(c - hat)[g == a].var(axis=0, ddof=1) / n[a] for a in range(k)])
    pairs = [(a, b) for a in range(k) for b in range(a + 1, k)]
    size = lambda m, v: 100 * np.sqrt(max(0.0, np.mean([((m[a] - m[b]) ** 2 - v[a] - v[b]).mean() for a, b in pairs])))  # noqa: E731
    return size(mh, vh), points(c, g, k), size(res, vr)


xt = T13[ok70]
rows = []
for name, x in (("12 concerns", C[ok70]), ("27 warnings", xW[:, idx]), ("10 goods harmed", G[ok70])):
    est = predicted_change(xt, x, g70)
    boots = np.array([predicted_change(xt[i], x[i], g70[i]) for i in (resample(g70, 6) for _ in range(200))])
    null = [points(x[i], g70, 6) for i in perms[:200]]
    for lab, v, b in zip(("expected from the technologies alone", "observed", "left with the technologies held constant"), est, boots.T):
        lo, hi = interval(b, v)
        rows.append({"set": name, "change": lab, "points": v, "low": max(0, lo), "high": hi, "chance_95": np.percentile(null, 95) if lab == "observed" else np.nan})
write(pd.DataFrame(rows), "concerns_given_technologies.csv")

# ---- technologies and concerns together ----
held = links[(links.stance != "rejected") & (links.technology != "none")]
tied = {(r.imdb_id, r.concern, r.technology) for r in held.itertuples()}
row_of = {i: n for n, i in enumerate(works.imdb_id)}
TIE = np.zeros((len(works), len(CONCERNS), len(TECHS)))
for i, c, t in tied:
    if c in CONCERNS and t in TECHS:
        TIE[row_of[i], CONCERNS.index(c), TECHS.index(t)] = 1
idxs = {p: np.flatnonzero(v1 & (works.broad == p).to_numpy()) for p in BROAD}
rows = []
for ci, c in enumerate(CONCERNS):
    for ti, t in enumerate(TECHS):
        for p in BROAD:
            m = idxs[p]
            has_t, has_c, both = T[m, ti] > 0, C[m, ci] > 0, TIE[m, ci, ti] > 0
            lo, hi = wilson(both.sum(), has_t.sum())
            rows.append({"concern": c, "technology": t, "period": p, "works": len(m), "works_with_technology": int(has_t.sum()), "works_with_concern": int(has_c.sum()), "works_where_tied": int(both.sum()),
                         "share_of_technology_works": both.sum() / has_t.sum() if has_t.sum() else np.nan, "low": lo, "high": hi, "share_of_concern_works": both.sum() / has_c.sum() if has_c.sum() else np.nan,
                         "share_of_all_works": both.mean()})
assoc = pd.DataFrame(rows)
write(assoc, "associations.csv")

# Trend of each pair: does the concern fall or rise among the technology's works? Permutation of the years within them.
rows = []
yr = works.year.to_numpy(float)
for ti, t in enumerate(TECHS):
    for ci, c in enumerate(CONCERNS):
        for sample, m in (("v1", v1 & (yr >= 1970)), ("batch 7", ~v1)):
            m = m & (T[:, ti] > 0)
            y, x = TIE[m, ci, ti], (yr[m] - 2000) / 10
            if len(y) < (30 if sample == "v1" else 10) or not (5 if sample == "v1" else 2) <= y.sum() <= len(y) - (5 if sample == "v1" else 2):
                continue
            s = np.polyfit(x, y, 1)[0]
            null = np.array([np.polyfit(rng.permutation(x), y, 1)[0] for _ in range(1000)]) if sample == "v1" else np.array([0.0])
            rows.append({"technology": t, "concern": c, "sample": sample, "technology_works": len(y), "tied": int(y.sum()), "points_per_decade": 100 * s, "p": (1 + (abs(null) >= abs(s)).sum()) / 1001 if sample == "v1" else np.nan})
trend = pd.DataFrame(rows)
is1 = trend["sample"] == "v1"
trend.loc[is1, "q"] = bh(trend.loc[is1, "p"])
write(trend.sort_values(["sample", "p"], ascending=[False, True]), "association_trends.csv")

# Vehicles: among the works with a concern, the technologies it is tied to; more works on the technology, or a closer tie?
rows = []
for a, b in (("1980-99", "2010 on"), ("before 1980", "2010 on")):
    for ci, c in enumerate(CONCERNS):
        for ti, t in enumerate(TECHS):
            pa, pb = T[idxs[a], ti].mean(), T[idxs[b], ti].mean()
            qa, qb = (TIE[idxs[z], ci, ti].sum() / max(T[idxs[z], ti].sum(), 1) for z in (a, b))
            va, vb = (TIE[idxs[z], ci, ti].sum() / max(C[idxs[z], ci].sum(), 1) for z in (a, b))
            na, nb = C[idxs[a], ci].sum(), C[idxs[b], ci].sum()
            if na < 10 or nb < 10:
                continue
            se = np.sqrt(va * (1 - va) / na + vb * (1 - vb) / nb)
            rows.append({"from": a, "to": b, "concern": c, "technology": t, "concern_works_from": int(na), "concern_works_to": int(nb), "vehicle_share_from": va, "vehicle_share_to": vb, "change": vb - va, "se": se,
                         "joint_change": pb * qb - pa * qa, "from_popularity": (pb - pa) * (qa + qb) / 2, "from_association": (qb - qa) * (pa + pb) / 2})
write(pd.DataFrame(rows), "vehicles.csv")

# How much do vehicles change within a concern, against concerns within a technology?
rows = []
gb = {p: i for i, p in enumerate(BROAD)}
B = works.broad.map(gb).to_numpy()
for kind, names, sel, inner in (("vehicles of the concern", CONCERNS, C, lambda i: TIE[:, i, :]), ("concerns tied to the technology", TECHS, T, lambda i: TIE[:, :, i])):
    for i, n in enumerate(names):
        m = v1 & (sel[:, i] > 0) & (B >= 1)
        if np.bincount(B[m], minlength=4)[1:].min() < 10:
            continue
        x, g = inner(i)[m], B[m] - 1
        x = x[:, x.sum(axis=0) > 0]
        v = fst(x, g, 3)
        null = [fst(x[rng.permutation(len(x))], g, 3) for _ in range(500)]
        rows.append({"what": kind, "of": n, "works": int(m.sum()), "periods": "1980-99, 2000-09, 2010 on", "fst": v, "chance_95": np.percentile(null, 95), "p": (1 + np.sum(np.array(null) >= v)) / 501})
prof = pd.DataFrame(rows)
prof["q"] = prof.groupby("what").p.transform(bh)
write(prof, "profile_change.csv")

# Concerns by technology against concerns by period: which matters more?
solo = v1 & (T.sum(axis=1) == 1) & (yr >= 1970)
gt = T[solo].argmax(axis=1)
use = np.isin(gt, np.flatnonzero(np.bincount(gt, minlength=12) >= 8))
_, gt2 = np.unique(gt[use], return_inverse=True)
gp = D[solo].map({p: i for i, p in enumerate(FROM70)}).to_numpy(int)[use]
xs = C[solo][use]
write(pd.DataFrame([{"grouping": "by technology", "works": len(xs), "groups": gt2.max() + 1, "fst_of_concerns": fst(xs, gt2, gt2.max() + 1)},
                    {"grouping": "by technology, only warnings not tied to one by their wording", "works": len(xs), "groups": gt2.max() + 1, "fst_of_concerns": fst(Cfree[solo][use], gt2, gt2.max() + 1)},
                    {"grouping": "by technology, goods harmed", "works": len(xs), "groups": gt2.max() + 1, "fst_of_concerns": fst(G[solo][use], gt2, gt2.max() + 1)},
                    {"grouping": "by decade", "works": len(xs), "groups": 6, "fst_of_concerns": fst(xs, gp, 6)}]), "technology_or_decade.csv")

# ---- does a technology lose its fears as it ages? ----
rows = []
rated = works.overall_portrayal.isin(["positive", "negative", "mixed", "neutral"]).to_numpy()
neg = (works.overall_portrayal == "negative").to_numpy(float)
for ti, t in enumerate(TECHS):
    for label, y, extra in (("tied to any concern", (TIE[:, :, ti].sum(axis=1) > 0).astype(float), all_), ("concerns tied, mean number", TIE[:, :, ti].sum(axis=1), all_), ("genetics shown negatively", neg, rated)):
        m = v1 & (T[:, ti] > 0) & extra & (yr >= 1970)
        if m.sum() < 30:
            continue
        s = np.polyfit((yr[m] - 2000) / 10, y[m], 1)[0]
        boots = []
        for _ in range(500):
            i = rng.choice(np.flatnonzero(m), m.sum())
            boots.append(np.polyfit((yr[i] - 2000) / 10, y[i], 1)[0])
        r = {"technology": t, "measure": label, "works": int(m.sum()), "change_per_decade": s, "low": np.percentile(boots, 2.5), "high": np.percentile(boots, 97.5)}
        for p in BROAD:
            q = v1 & (T[:, ti] > 0) & extra & (works.broad == p).to_numpy()
            r |= {f"{p}": y[q].mean() if q.any() else np.nan, f"{p} works": int(q.sum())}
        rows.append(r)
write(pd.DataFrame(rows), "ageing.csv")
# ---- the technologies in the whole catalogue (its own tags), where there are more works ----
sys.path.insert(0, str(OUT.parents[2] / "code/analysis"))
import themes_over_time as TH  # noqa: E402

catalogue = TH.make_works(TH.select_in_scope(TH.read_population(OUT.parents[2] / "results/why_they_fear_us/v1/inputs/population.csv"))[0])
tags = ["cloning", "dna_identification", "donor_conception", "engineered_pathogens", "gene_therapy", "genetic_engineering", "genetic_testing", "gmo", "mutants", "eugenics"]
xc = np.array([[t in th for t in tags] for th in catalogue.themes], float)
gc = catalogue.year.map(decade)
rows = []
for name, order in (("decades from 1970", FROM70), ("from 1980", FROM80), ("from 1990", DECADES[3:])):
    m = gc.isin(order).to_numpy()
    g = gc[m].map({p: i for i, p in enumerate(order)}).to_numpy(int)
    v, k = fst(xc[m], g, len(order)), len(order)
    lo, hi = interval([fst(xc[m][i], g[i], k) for i in (resample(g, k) for _ in range(500))], v)
    rows.append({"set": "10 technology tags of the catalogue", "periods": name, "works": int(m.sum()), "fst": v, "low": lo, "high": hi, "points": points(xc[m], g, k)})
write(pd.DataFrame(rows), "catalogue_check.csv")
print(pd.DataFrame(rows).round(4).to_string(), pd.read_csv(OUT / "technology_or_decade.csv").round(3).to_string(), sep="\n")
print(variants[["variant", "works", "smallest_period", "fst_first", "fst_second", "difference", "difference_low", "difference_high", "points_first", "points_second", "p_first", "p_second"]].round(3).to_string())
