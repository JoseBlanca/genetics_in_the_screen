"""Is the contrast between fields one of prominence, medium, period, genre, or of works in several samples? Writes composition.csv, subsets.csv, adjusted.csv, genre.csv, weighted.csv.
Run: uv run python runs/explore/cross_field/composition.py"""
import math, warnings
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, statsmodels.api as sm
from common import *
SEED, BOOT = 20261229, 1000
d = pd.DataFrame([r for r in rows(HERE/"field_works.csv") if r["drawn"] == "yes"])
d["neg"] = (d.portrayal == "negative").astype(int); d["pos"] = (d.portrayal == "positive").astype(int); d["y"] = d.year.str[:4].astype(int)
d["period"] = pd.cut(d.y, [0, 1959, 1989, 2009, 2100], labels=["before 1960","1960-1989","1990-2009","2010 on"]).astype(str)
for g in ("Sci-Fi","Horror","Comedy","Drama","Thriller","Action","Animation","Romance","Documentary","Adventure","Crime"): d[g] = d.genres.str.split("|").apply(lambda x, g=g: g in x).astype(int)
d["fantastic"] = ((d["Sci-Fi"] + d["Horror"]) > 0).astype(int)
FIELDS = ["nature_study","nature_practice","medical","medical_research","psychiatric","genetic_research","genetic_application","genetics"]
def wilson(k, n, z=1.96):
    if not n: return (float("nan"),)*3
    p = k/n; m = (p + z*z/(2*n))/(1+z*z/n); h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/(1+z*z/n); return p, m-h, m+h
# Each field against genetics as a whole, holding the rest equal: the average difference in the chance of a negative portrayal (points), works redrawn whole.
# Logistic with a very small ridge (RIDGE), fitted by Newton's method; checked once against statsmodels without the ridge.
RIDGE = 1e-3
def design(x, base, genre):
    c = [(x.relevance == "central"), (x.medium == "film")] + [(x.period == p) for p in ("before 1960","1960-1989","2010 on")]
    if genre: c += [x[g] for g in ("Sci-Fi","Horror","Comedy","Drama","Animation","Thriller","Action")]
    return np.column_stack([np.ones(len(x)), (x.field != base), *c]).astype(float)
def fit(X, y):
    b = np.zeros(X.shape[1]); R = RIDGE*len(y)*np.eye(X.shape[1])/10; R[0, 0] = 0
    for _ in range(50):
        p = 1/(1+np.exp(-np.clip(X@b, -30, 30))); s = np.linalg.solve(X.T@(X*(p*(1-p))[:, None]) + R + 1e-9*np.eye(len(b)), X.T@(y-p) - R@b); b = b + s
        if np.abs(s).max() < 1e-7: break
    return b
def gap(X, y):
    b = fit(X, y); A, B = X.copy(), X.copy(); A[:, 1] = 1; B[:, 1] = 0; e = lambda M: 1/(1+np.exp(-M@b)); return (e(A)-e(B)).mean()
def compare(job):
    base, f = job; rng = np.random.default_rng([SEED, FIELDS.index(base), FIELDS.index(f)])
    x = d[d.field.isin([f, base]) & d.relevance.isin(["central","relevant"])].reset_index(drop=True); y = x.neg.to_numpy(float)
    row = [f, base, len(x), f"{100*(x[x.field == f].neg.mean() - x[x.field == base].neg.mean()):.0f}"]
    codes = pd.factorize(x.imdb_id)[0]; where = [np.flatnonzero(codes == k) for k in range(codes.max()+1)]
    for genre in (False, True):
        X = design(x, base, genre); bs = []
        for _ in range(BOOT):
            z = np.concatenate([where[k] for k in rng.integers(len(where), size=len(where))]); bs.append(gap(X[z], y[z]))
        row += [f"{100*gap(X, y):.0f}", f"{100*np.quantile(bs,.025):.0f}", f"{100*np.quantile(bs,.975):.0f}"]
    return row
if __name__ == "__main__":
    x = d[d.field.isin(["medical_research","genetics"]) & d.relevance.isin(["central","relevant"])]; X = design(x, "genetics", False)
    print("field coefficient, statsmodels and ours:", sm.GLM(x.neg.to_numpy(float), X, family=sm.families.Binomial()).fit().params[1].round(3), fit(X, x.neg.to_numpy(float))[1].round(3))
    with ProcessPoolExecutor(5) as pool: adj = list(pool.map(compare, [(b, f) for b in ("genetics","genetic_research","genetic_application") for f in FIELDS[:5]]))
    [print(r) for r in adj]
    write("adjusted.csv", ("field","against","works","raw_points","prominence_medium_period","low","high","and_genre","low_genre","high_genre"), adj)
    out = [(f, len(x), f"{(x.relevance=='central').mean():.2f}", f"{(x.relevance=='relevant').mean():.2f}", f"{(x.medium=='film').mean():.2f}", *(f"{(x.period==p).mean():.2f}" for p in ("before 1960","1960-1989","1990-2009","2010 on")),
            *(f"{x[g].mean():.2f}" for g in ("Sci-Fi","Horror","Comedy","Drama","Animation"))) for f in FIELDS for x in [d[d.field == f]]]
    write("composition.csv", ("field","works","central","relevant","film","before_1960","1960_1989","1990_2009","2010_on","sci_fi","horror","comedy","drama","animation"), out); [print(o) for o in out]
    multi = {i for i, n in d[~d.field.isin(["genetic_research","genetic_application"])].groupby("imdb_id").field.nunique().items() if n > 1}
    sub = {"all": d.index == d.index, "central": d.relevance == "central", "relevant": d.relevance == "relevant", "film": d.medium == "film", "television": d.medium == "tv", "before 1990": d.y < 1990, "1990-2009": d.period == "1990-2009", "2010 on": d.period == "2010 on",
           "science fiction or horror": d.fantastic == 1, "neither": d.fantastic == 0, "no animation": d.Animation == 0, "in one sample only": ~d.imdb_id.isin(multi)}
    s = []
    for name, m in sub.items():
        for f in FIELDS:
            x = d[m & (d.field == f)]; n = len(x); a, b = wilson(x.neg.sum(), n), wilson(x.pos.sum(), n)
            s.append((name, f, n, x.neg.sum(), *(f"{v:.2f}" for v in a), x.pos.sum(), *(f"{v:.2f}" for v in b)))
    write("subsets.csv", ("subset","field","works","negative","share","low","high","positive","share_positive","low_positive","high_positive"), s)
    for name in sub: print(name, {r[1]: (r[2], r[4], r[8]) for r in s if r[0] == name})
    print("in several samples", len(multi))
    w = []
    for f in ("nature_study","nature_practice","medical","medical_research","psychiatric"):
        x = d[(d.field == f) & (d.weight != "not_applicable")]
        if f == "nature_practice" and not len(x): w.append((f, 0, 0, *("-",)*8)); continue
        v = x.weight.astype(float); w.append((f, len(x), f"{v.sum()**2/(v**2).sum():.1f}", *(f"{(x.portrayal==p).mean():.2f}" for p in VALUES), *(f"{v[x.portrayal==p].sum()/v.sum():.2f}" for p in VALUES)))
    write("weighted.csv", ("field","works_with_weight","effective_works",*(f"plain_{v}" for v in VALUES),*(f"weighted_{v}" for v in VALUES)), w); [print(r) for r in w]
