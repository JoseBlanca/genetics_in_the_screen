"""Shared by the scripts of this folder: the tables, shares with one vote per work, change measures, a small logistic model."""
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).parent
PREVIOUS = OUT.parent / "new_technologies_old_fears"
SEED = 20261228
BROAD = ["before 1980", "1980-99", "2000-09", "2010 on"]

P = ["heal or protect", "know", "child or bond", "enhance", "weapon", "use", "copy", "mastery", "not stated or other"]
GEN = ["Horror", "Sci-Fi", "Drama", "Comedy", "Action", "Animation", "Crime"]
AFF = ["corporation", "military", "civil_government", "medical_institution", "academia", "independent", "criminal"]


def broad(y):
    return BROAD[0] if y < 1980 else BROAD[1] if y < 2000 else BROAD[2] if y < 2010 else BROAD[3]


def write(table, name):
    table.to_csv(OUT / name, index=False, lineterminator="\n", float_format="%.4f")


def read_beings():
    works = pd.read_csv(OUT / "works.csv", keep_default_na=False)
    b = pd.read_csv(OUT / "beings.csv", keep_default_na=False).merge(works[["imdb_id", "title", "year", "type", "genres", "relevance"]], on="imdb_id", validate="many_to_one")
    has = lambda col, v: b[col].map(lambda s: v in s.split("|"))  # noqa: E731
    eng, clo = has("techniques", "engineering"), has("techniques", "cloning")
    b["technique"] = np.select([eng & clo, clo, eng, has("techniques", "mutagenesis")], ["engineering and cloning", "cloning", "engineering", "mutagenesis"], "other or not named")
    b["standing"] = np.where(b.mind.str.contains("person"), "person", np.where(b.mind == "sentient", "sentient", np.where(b.mind == "non_sentient", "non-sentient", "unclear")))
    b["period"] = b.year.map(broad)
    for p in P:
        b[f"for: {p}"] = b.purposes.map(lambda s, p=p: p in s.split("|"))
    return b, works


def shares(frame, outcome, rng=None, boot=1000):
    """The share of an outcome with one vote per work, its interval (works redrawn), and the counts behind it."""
    if frame.empty:
        return {"beings": 0, "works": 0, "with_it": 0, "share": np.nan, "low": np.nan, "high": np.nan}
    per = frame.groupby("imdb_id")[outcome].mean().to_numpy(float)
    out = {"beings": len(frame), "works": len(per), "with_it": int(frame[outcome].sum()), "works_with_it": int((per > 0).sum()), "share": per.mean()}
    if rng is not None:
        n = len(per)  # two extra pseudo-works, half with it, keep an interval when all agree
        d = (rng.choice(per, (boot, n)).sum(axis=1) + rng.binomial(2, 0.5, boot)) / (n + 2)
        d = d - d.mean() + (per.sum() + 1) / (n + 2)
        out |= {"low": max(0, np.percentile(d, 2.5)), "high": min(1, np.percentile(d, 97.5))}
    return out


def fst(x, g, k, w=None, cluster=None):
    """Hudson's F_ST over yes/no columns between groups; the correction counts works (cluster), not rows."""
    w = np.ones(len(x)) if w is None else w
    num = den = 0.0
    p, v = np.zeros((k, x.shape[1])), np.zeros((k, x.shape[1]))
    for a in range(k):
        m = g == a
        wa, xa = w[m], x[m]
        p[a] = wa @ xa / wa.sum()
        r = wa[:, None] * (xa - p[a]) / wa.sum()  # variance of a weighted mean, rows of a work summed first
        if cluster is not None:
            _, c = np.unique(cluster[m], return_inverse=True)
            s = np.zeros((c.max() + 1, x.shape[1]))
            np.add.at(s, c, r)
            r = s
        v[a] = (r**2).sum(axis=0) * len(r) / max(len(r) - 1, 1)
    for a in range(k):
        for b in range(a + 1, k):
            num += ((p[a] - p[b]) ** 2 - v[a] - v[b]).sum()
            den += (p[a] * (1 - p[b]) + p[b] * (1 - p[a])).sum()
    return num / den


def logit_fit(x, y, w, ridge=1.0):
    z = np.column_stack([np.ones(len(x)), x])
    b, pen = np.zeros(z.shape[1]), np.diag([1e-6] + [ridge] * x.shape[1])
    for _ in range(12):
        p = 1 / (1 + np.exp(-np.clip(z @ b, -30, 30)))
        step = np.linalg.solve((z * (w * p * (1 - p))[:, None]).T @ z + pen, z.T @ (w * (y - p)) - pen @ b)
        b = b + step
        if abs(step).max() < 1e-5:
            break
    return b


def predict(b, x):
    return 1 / (1 + np.exp(-np.clip(b[0] + x @ b[1:], -30, 30)))


def blocks(S, outcome):
    use_like = outcome.startswith("use") or outcome in {"used", "confined"}
    col = lambda *xs: np.column_stack([np.asarray(x, float) for x in xs])  # noqa: E731
    aff = S.maker_affiliation.str.split("|")
    return {"technique": col(S.techniques.str.contains("engineering"), S.techniques.str.contains("cloning"), S.techniques.str.contains("mutagenesis"), S.techniques.str.contains("contagion|biologic")),
            "subject": col(S.subject == "human mixed", S.subject == "animal", S.subject == "plant", S.subject == "other"),
            "standing": col(S.standing == "sentient", S.standing == "non-sentient", S.standing == "unclear"),
            # to be a weapon or a tool is part of what instrumentalisation means: not explanatory for it
            "purpose": col(*[S[f"for: {p}"] for p in P if not (use_like and p in {"weapon", "use"})]),
            "making or changing": col(S["mode"] == "created"),
            "who does it": col(*[aff.map(lambda x, a=a: a in x) for a in AFF]),
            "period": col(*[S.period == p for p in BROAD[1:]]),
            "genre and format": col(*[S.genres.str.contains(g) for g in GEN], S.type == "film", S.type == "series")}


def weights(S):
    return (1 / S.groupby("imdb_id").imdb_id.transform("size")).to_numpy(float)


def contrast(S, outcome, column, a, b, adjust, rng, boot=300):
    """Points: the mean predicted chance if every being had b, less if every being had a, the rest as it is."""
    S = S[S[column].isin([a, b])]
    X = blocks(S, outcome)
    parts = [X[k] for k in adjust]
    z = (S[column] == b).to_numpy(float)
    x = np.column_stack([z, *parts])
    y, w = S[outcome].to_numpy(float), weights(S)

    def effect(i):
        coef = logit_fit(x[i], y[i], w[i], 0.5)
        hi, lo = x[i].copy(), x[i].copy()
        hi[:, 0], lo[:, 0] = 1, 0
        return 100 * np.average(predict(coef, hi) - predict(coef, lo), weights=w[i])

    where = [np.flatnonzero(S.imdb_id.to_numpy() == i) for i in S.imdb_id.unique()]
    est = effect(np.arange(len(S)))
    d = np.array([effect(np.concatenate([where[k] for k in rng.integers(0, len(where), len(where))])) for _ in range(boot)])
    return {"beings_a": int((z == 0).sum()), "beings_b": int(z.sum()), "works_a": S[z == 0].imdb_id.nunique(), "works_b": S[z == 1].imdb_id.nunique(), "points": est, "low": np.percentile(d, 2.5), "high": np.percentile(d, 97.5)}
