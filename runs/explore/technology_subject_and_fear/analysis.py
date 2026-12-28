"""Parts 2 to 8: technique, subject, standing, purpose and the two concerns; what happens when a being breaks free; models.
Main measure of the concerns: the coded facts (definitions.md). Run: uv run runs/explore/technology_subject_and_fear/analysis.py"""
from itertools import combinations
from math import factorial

import numpy as np
import pandas as pd
from common import BROAD, SEED, P, blocks, contrast, logit_fit, predict, read_beings, shares, weights, write

rng = np.random.default_rng(SEED)
B, WORKS = read_beings()
B["weapon_or_use"] = B.purposes.str.contains(r"weapon|use", regex=True)
V, H = B[B["sample"] == "v1"], B[B["sample"] == "batch7"]
SUBJECTS = ["human", "human mixed", "animal", "plant", "microbe", "other"]
OUTCOMES = ["loss_facts", "use_facts", "loss_neutral", "use_neutral", "loss_narrow", "use_narrow", "loss_broad", "use_broad", "harms_other", "harms_maker", "breaks_free", "used", "confined", "dignity_victim",
            "turns_A7", "creature_A1", "monster_A5", "powers_A9", "weapon_B3", "taken_B6"]
PURE = ["engineering", "cloning"]

# ---- cells: technique by subject (and mode) ----
rows = []
for sample, S in (("v1", V), ("batch 7", H)):
    for tech in ["engineering", "cloning", "engineering and cloning", "mutagenesis", "other or not named", "any"]:
        for sub in [*SUBJECTS, "not human (animal, other)"]:
            for mode in ("any", "created", "modified"):
                m = (S.technique == tech) if tech != "any" else np.ones(len(S), bool)
                m = m & (S.subject.isin(["animal", "other"]) if sub.startswith("not") else S.subject == sub) & ((S["mode"] == mode) if mode != "any" else True)
                f = S[m]
                if f.empty:
                    continue
                for o in OUTCOMES if mode == "any" else ["loss_facts", "use_facts", "loss_neutral", "use_neutral"]:
                    rows.append({"sample": sample, "technique": tech, "subject": sub, "mode": mode, "outcome": o} | shares(f, o, rng))
cells = pd.DataFrame(rows)
write(cells, "cells.csv")

# ---- neither, one, or both, about the same being ----
rows = []


def four(f, a, b):
    out = {"neither": ~f[a] & ~f[b], "loss of control alone": f[a] & ~f[b], "instrumentalisation alone": ~f[a] & f[b], "both": f[a] & f[b]}
    return pd.DataFrame(out).assign(imdb_id=f.imdb_id.to_numpy())


for sample, S in (("v1", V), ("batch 7", H)):
    for measure, a, b in (("facts", "loss_facts", "use_facts"), ("warnings, neutral", "loss_neutral", "use_neutral"), ("warnings, narrow", "loss_narrow", "use_narrow")):
        groups = [(t, s, S[(S.technique == t) & (S.subject == s)]) for t in PURE for s in SUBJECTS] + [("any", s, S[S.subject == s]) for s in SUBJECTS] + [("any", f"standing: {x}", S[(S.standing == x) & (S.subject != "microbe")]) for x in ("person", "sentient", "non-sentient")] + [("any", "all but microbes", S[S.subject != "microbe"])]
        for t, s, f in groups:
            if f.imdb_id.nunique() < 5:
                continue
            q = four(f, a, b)
            p = q.groupby("imdb_id").mean().mean()
            bw = f.groupby("imdb_id")[[a, b]].any()
            r = {"sample": sample, "measure": measure, "technique": t, "subject": s, "beings": len(f), "works": len(bw)}
            r |= {f"n_{k}": int(q[k].sum()) for k in p.index} | {k: v for k, v in p.items()}
            exp = f.groupby("imdb_id")[a].mean().mean() * f.groupby("imdb_id")[b].mean().mean()
            both_work = (bw[a] & bw[b]).sum()
            rows.append(r | {"both_if_independent": exp, "works_with_both": int(both_work), "of_them_same_being": int((f[a] & f[b]).groupby(f.imdb_id).any().sum())})
write(pd.DataFrame(rows), "four_states.csv")

# ---- standing: biological humanity against mind ----
rows = []
for sample, S in (("v1", V), ("batch 7", H)):
    for sub in ["human", "human mixed", "animal", "other", "not human (animal, other)", "any but microbe"]:
        for st in ["person", "sentient", "non-sentient"]:
            m = (S.subject.isin(["animal", "other"]) if sub.startswith("not") else (S.subject != "microbe") if sub.startswith("any") else S.subject == sub) & (S.standing == st)
            for o in ["loss_facts", "use_facts", "loss_neutral", "use_neutral", "dignity_victim", "harms_other", "harms_maker", "breaks_free", "used", "confined"]:
                if m.any():
                    rows.append({"sample": sample, "subject": sub, "standing": st, "outcome": o} | shares(S[m], o, rng))
write(pd.DataFrame(rows), "standing.csv")
B["work_sees_person"] = B.verdict.isin(["endorsed", "contested"]) | B.verdict_later.str.contains("endorsed|contested") | B.protagonist | B.account_person
V, H = B[B["sample"] == "v1"], B[B["sample"] == "batch7"]
rows = []
for sub in ["human", "human mixed", "animal", "other"]:
    for st in ["person", "sentient", "non-sentient", "unclear"]:
        f = V[(V.subject == sub) & (V.standing == st)]
        if len(f):
            rows.append({"subject": sub, "mind": st, "beings": len(f), "works": f.imdb_id.nunique()} | {k: f[k].mean() for k in ("own_aims", "speaks", "bonds", "work_sees_person", "protagonist", "antagonist", "denied_by_characters", "account_person")})
write(pd.DataFrame(rows), "standing_evidence.csv")
print("person-or-thing accounts about a being:", int((V.account_person | V.denied_by_characters).sum()), "of them denied and shown a person:", int((V.account_person & V.denied_by_characters).sum()))

# ---- whose loss of control? ----
rows = []


def split(col):
    return col.map(lambda s: "endorsed" if "endorsed" in s and "condemned" not in s else "condemned" if "condemned" in s and "endorsed" not in s else "contested, both or unmarked" if s not in ("none", "not_judged") else s)


for name, flag, col in (("breaks free", "breaks_free", "breaks_free_verdicts"), ("turns on its maker", "harms_maker", "harms_maker_verdicts"), ("harms anybody", "harms_other", "harms_verdicts"), ("freed by others", "freed_by_others", "freed_verdicts"), ("used or confined by others", "used_or_confined", "used_verdicts")):
    for sample, S in (("v1", V), ("batch 7", H)):
        for who, m in [("all but microbes", S.subject != "microbe")] + [(s, S.subject == s) for s in ("human", "human mixed", "animal", "other")] + [(f"standing: {x}", (S.standing == x) & (S.subject != "microbe")) for x in ("person", "sentient", "non-sentient")]:
            f = S[m & S[flag]]
            if f.empty:
                continue
            d = pd.get_dummies(split(f[col])).reindex(columns=["endorsed", "condemned", "contested, both or unmarked", "not_judged"], fill_value=False)
            p = d.groupby(f.imdb_id).mean().mean()
            rows.append({"sample": sample, "event": name, "who": who, "beings": len(f), "works": f.imdb_id.nunique()} | {f"n_{k}": int(v) for k, v in d.sum().items()} | p.to_dict() | {"also_used_or_confined": f.used_or_confined.mean(), "maker_condemned": f.maker_condemned.mean()})
write(pd.DataFrame(rows), "whose_loss_of_control.csv")


def role(S):
    victim = S.victim_of_wrong | S.fate_just.str.split("|").map(lambda x: "no" in x)
    bad = S.harms_verdicts.map(lambda s: s != "none" and s != "endorsed")
    return np.select([victim & bad, victim, bad], ["victim and threat", "victim only", "threat only"], "neither")


rows = []
for sample, S in (("v1", V), ("batch 7", H)):
    S = S.assign(role=role(S))
    for who, m in [("all but microbes", S.subject != "microbe")] + [(s, S.subject == s) for s in SUBJECTS] + [(f"standing: {x}", (S.standing == x) & (S.subject != "microbe")) for x in ("person", "sentient", "non-sentient")] + [(f"{t}, {s}", (S.technique == t) & (S.subject == s)) for t in PURE for s in ("human", "human mixed", "animal")]:
        f = S[m]
        if f.imdb_id.nunique() < 5:
            continue
        d = pd.get_dummies(f.role).reindex(columns=["victim and threat", "victim only", "threat only", "neither"], fill_value=False)
        rows.append({"sample": sample, "who": who, "beings": len(f), "works": f.imdb_id.nunique()} | {f"n_{k}": int(v) for k, v in d.sum().items()} | d.groupby(f.imdb_id).mean().mean().to_dict())
write(pd.DataFrame(rows), "victim_or_threat.csv")

# ---- overlap: which purposes, techniques and subjects can be compared ----
V, H = B[B["sample"] == "v1"], B[B["sample"] == "batch7"]
rows = [{"technique": t, "subject": s, "mode": m, "purpose": p, "beings": len(f), "works": f.imdb_id.nunique()} | {f"{k}_{o}": shares(f, o)[k] for o in ("loss_facts", "use_facts") for k in ("share",)}
        for t in PURE for s in ("human", "human mixed", "animal") for m in ("any", "created", "modified") for p in P for f in [V[(V.technique == t) & (V.subject == s) & V[f"for: {p}"] & ((V["mode"] == m) | (m == "any"))]] if len(f)]
write(pd.DataFrame(rows), "overlap_by_purpose.csv")

# ---- models: every being but the microbes; each work has one vote ----
NAMES = ["technique", "subject", "standing", "purpose", "making or changing", "who does it", "period", "genre and format"]


def deviance(y, p, w):
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return -2 * w * (y * np.log(p) + (1 - y) * np.log(1 - p))


def explained(S, outcome, repeats=3, folds=10):
    """Out-of-sample deviance explained by every set of blocks (whole works held out), and each being's own share."""
    X, y, w = blocks(S, outcome), S[outcome].to_numpy(float), weights(S)
    ids = S.imdb_id.unique()
    sets = [c for n in range(len(NAMES) + 1) for c in combinations(range(len(NAMES)), n)]
    loss = {c: np.zeros(len(S)) for c in sets}
    for _ in range(repeats):
        fold = S.imdb_id.map(dict(zip(ids, rng.permutation(len(ids)) % folds))).to_numpy()
        for f in range(folds):
            tr, te = fold != f, fold == f
            for c in sets:
                x = np.column_stack([X[NAMES[i]] for i in c]) if c else np.zeros((len(S), 1))
                loss[c][te] += deviance(y[te], predict(logit_fit(x[tr], y[tr], w[tr], 2.0), x[te]), w[te]) / repeats
    return loss, w


def summarise(loss, S):
    base = loss[()]
    n = len(NAMES)
    d2 = lambda c, i=slice(None): 1 - loss[c][i].sum() / base[i].sum()  # noqa: E731
    full = tuple(range(n))
    where = [np.flatnonzero(S.imdb_id.to_numpy() == i) for i in S.imdb_id.unique()]
    picks = [np.concatenate([where[k] for k in rng.integers(0, len(where), len(where))]) for _ in range(300)]
    ci = lambda f: tuple(np.percentile([f(i) for i in picks], [2.5, 97.5]))  # noqa: E731
    out = [{"block": "all together", "alone": d2(full), "alone_low": ci(lambda i: d2(full, i))[0], "alone_high": ci(lambda i: d2(full, i))[1], "added_last": np.nan, "added_low": np.nan, "added_high": np.nan, "average_over_orders": d2(full)}]
    for j, name in enumerate(NAMES):
        rest = tuple(i for i in full if i != j)
        shap = sum(factorial(len(c)) * factorial(n - len(c) - 1) / factorial(n) * (d2(tuple(sorted((*c, j)))) - d2(c)) for c in loss if j not in c)
        a, z = ci(lambda i, j=j: d2((j,), i)), ci(lambda i, rest=rest: d2(full, i) - d2(rest, i))
        out.append({"block": name, "alone": d2((j,)), "alone_low": a[0], "alone_high": a[1], "added_last": d2(full) - d2(rest), "added_low": z[0], "added_high": z[1], "average_over_orders": shap})
    return out


rows = []
M, MH = V[V.subject != "microbe"], H[H.subject != "microbe"]
for o in ("loss_facts", "use_facts", "loss_neutral", "use_neutral"):
    loss, _ = explained(M, o)
    X, XH, y, yh, w, wh = blocks(M, o), blocks(MH, o), M[o].to_numpy(float), MH[o].to_numpy(float), weights(M), weights(MH)
    null = deviance(yh, np.full(len(yh), np.average(y, weights=w)), wh).sum()
    for r in summarise(loss, M):
        use = NAMES if r["block"] == "all together" else [r["block"]]
        ph = predict(logit_fit(np.column_stack([X[k] for k in use]), y, w, 2.0), np.column_stack([XH[k] for k in use]))
        rows.append({"outcome": o, "beings": len(M), "works": M.imdb_id.nunique()} | r | {"batch7_alone": 1 - deviance(yh, ph, wh).sum() / null, "batch7_beings": len(MH)})
imp = pd.DataFrame(rows)
write(imp, "what_explains.csv")

# ---- contrasts: as they are, then holding other things equal ----


rows = []
ctx = ["who does it", "period", "genre and format"]
for sample, S in (("v1", V), ("batch 7", H)):
    S = S[S.subject != "microbe"]
    he = S.subject.isin(["human", "animal"])
    plans = [
        ("H1 technique: cloning less engineering, human beings", S[S.subject == "human"], "technique", "engineering", "cloning", [[], ["making or changing"], ["standing", "making or changing", "purpose"], ["standing", "making or changing", "purpose", *ctx]]),
        ("H1 technique: cloning less engineering, human beings created", S[(S.subject == "human") & (S["mode"] == "created")], "technique", "engineering", "cloning", [[], ["purpose"], ["standing", "purpose", *ctx]]),
        ("H1 technique: cloning less engineering, animals", S[S.subject == "animal"], "technique", "engineering", "cloning", [[], ["making or changing"], ["standing", "making or changing", "purpose"]]),
        ("H2 subject: animal less human", S[he], "subject", "human", "animal", [[], ["technique"], ["technique", "making or changing", "purpose"], ["technique", "making or changing", "purpose", *ctx], ["technique", "making or changing", "purpose", "standing", *ctx]]),
        ("H2 subject: animal less human, created only", S[he & (S["mode"] == "created")], "subject", "human", "animal", [[], ["technique", "purpose"], ["technique", "purpose", "standing", *ctx]]),
        ("H2 subject: animal less human, both persons", S[he & (S.standing == "person")], "subject", "human", "animal", [[], ["technique", "making or changing", "purpose"]]),
        ("H2 subject: mixed less human", S[S.subject.isin(["human", "human mixed"])], "subject", "human", "human mixed", [[], ["technique", "making or changing", "purpose"], ["technique", "making or changing", "purpose", "standing", *ctx]]),
        ("H3 standing: person less sentient, not human", S[S.subject.isin(["animal", "other"])], "standing", "sentient", "person", [[], ["technique", "making or changing", "purpose"], ["subject", "technique", "making or changing", "purpose", *ctx]]),
        ("H3 standing: person less sentient, animals", S[S.subject == "animal"], "standing", "sentient", "person", [[], ["technique", "making or changing", "purpose"]]),
        ("H3 standing: person less sentient, all but plants", S[S.subject != "plant"], "standing", "sentient", "person", [[], ["subject"], ["subject", "technique", "making or changing", "purpose", *ctx]]),
        ("H5 creation: created less modified, human beings", S[S.subject == "human"], "mode", "modified", "created", [[], ["technique"], ["technique", "standing", "purpose"], ["technique", "standing", "purpose", *ctx]]),
        ("H5 creation: created less modified, animals", S[S.subject == "animal"], "mode", "modified", "created", [[], ["technique", "standing", "purpose"]]),
        ("H5 creation: created less modified, engineering of humans", S[(S.subject == "human") & (S.technique == "engineering")], "mode", "modified", "created", [[], ["purpose"], ["standing", "purpose", *ctx]]),
    ]
    for name, f, col, a, b, adj in plans:
        n = f[f[col].isin([a, b])].groupby(col).imdb_id.nunique()
        if len(n) < 2 or n.min() < 8:
            continue
        for o in ("loss_facts", "use_facts", "loss_neutral", "use_neutral"):
            for extra in adj if sample == "v1" else adj[:1]:
                rows.append({"sample": sample, "contrast": name, "outcome": o, "holding": " + ".join(extra) or "nothing"} | contrast(f, o, col, a, b, extra, rng))
con = pd.DataFrame(rows)
write(con, "contrasts.csv")

# ---- sensitivity of the two main cells and contrasts ----
rows = []
alt = {"all": V, "beings with a part of their own (not minor, or act)": V[(V.n_acts > 0) | V.protagonist | V.antagonist], "single beings, no groups": V[V.collectivity == "single"], "films": V[V.type == "film"], "genetics central": V[V.relevance == "central"],
       "from 1990": V[V.year >= 1990], "without horror": V[~V.genres.str.contains("Horror")], "persons only": V[V.standing == "person"], "not changed by accident": V[~V.accident], "not changing themselves": V[~V.self_made], "batch 7": H, "v1 and batch 7": B}
for name, S in alt.items():
    for t, s in (("engineering", "human"), ("cloning", "human"), ("engineering", "animal"), ("cloning", "animal")):
        for o in ("loss_facts", "use_facts"):
            rows.append({"variant": name, "technique": t, "subject": s, "outcome": o} | shares(S[(S.technique == t) & (S.subject == s)], o, rng))
write(pd.DataFrame(rows), "cells_sensitivity.csv")

# ---- does it last? ----
rows = []
for name, m in (("engineering, human", (B.technique == "engineering") & (B.subject == "human")), ("cloning, human", (B.technique == "cloning") & (B.subject == "human")), ("engineering or cloning, animal", B.technique.isin(PURE) & (B.subject == "animal")), ("human mixed", B.subject == "human mixed"),
                ("standing: person", (B.standing == "person") & (B.subject != "microbe")), ("standing: sentient", (B.standing == "sentient") & (B.subject != "microbe"))):
    for sample, s in (("v1", B["sample"] == "v1"), ("v1 and batch 7", True)):
        for p in BROAD:
            for o in ("loss_facts", "use_facts", "loss_neutral", "use_neutral"):
                rows.append({"group": name, "sample": sample, "period": p, "outcome": o} | shares(B[m & s & (B.period == p)], o, rng))
write(pd.DataFrame(rows), "by_period.csv")
mix = [{"what": k, "value": v, "period": p, "share_of_beings_one_vote_per_work": shares(V[(V.subject != "microbe") & (V.period == p)].assign(z=lambda f, k=k, v=v: f[k] == v), "z")["share"]} for k, vs in (("subject", ["human", "human mixed", "animal", "other"]), ("mode", ["created"]), ("standing", ["person"]), ("technique", PURE)) for v in vs for p in BROAD]
mix += [{"what": "purpose", "value": q, "period": p, "share_of_beings_one_vote_per_work": shares(V[(V.subject != "microbe") & (V.period == p)], f"for: {q}")["share"]} for q in P for p in BROAD]
write(pd.DataFrame(mix), "mix_by_period.csv")
print("done", len(V), len(H))
