"""Part 6 and three checks: each purpose and circumstance one at a time; whether 'both' is only a matter of a large part; what being used has to do with what a being then does.
Run: uv run runs/explore/technology_subject_and_fear/context.py"""
import numpy as np
import pandas as pd
from common import AFF, GEN, SEED, P, contrast, read_beings, shares, write

rng = np.random.default_rng(SEED)
B, _ = read_beings()
B = B[B.subject != "microbe"].copy()
for a in AFF:
    B[f"by: {a}"] = B.maker_affiliation.map(lambda s, a=a: a in s.split("|"))
for g in GEN:
    B[f"genre: {g}"] = B.genres.str.contains(g)
B["paid or ordered by somebody else"] = B.sponsored
B["the being is among those it is done for"] = B.beneficiary_is_being
B["experimental"] = B.experimental.astype(bool)
B["by accident"] = B.accident
B["created, not modified"] = B["mode"] == "created"
asked = B.consent.str.contains("agreed")
not_asked = B.consent.str.contains("overridden|unaware|deceived|coerced|no_one", regex=True)
B["agreed"] = np.select([asked & ~not_asked, not_asked & ~asked], ["agreed", "not agreed"], "mixed, not stated or not applicable")
features = [f"for: {p}" for p in P] + [f"by: {a}" for a in AFF] + [f"genre: {g}" for g in GEN] + ["paid or ordered by somebody else", "the being is among those it is done for", "experimental", "by accident", "created, not modified"]
part = ((B.n_acts > 0) | B.protagonist | B.antagonist)
rows = []
for sample in ("v1", "batch7"):
    S = B[B["sample"] == sample]
    for f in features:
        n = S.groupby(f).imdb_id.nunique()
        if len(n) < 2 or n.min() < 10:
            continue
        for o in ("loss_facts", "use_facts", "loss_neutral", "use_neutral"):
            if o.startswith("use") and f in {"for: weapon", "for: use"}:
                continue
            for hold in ([], ["technique", "subject", "standing", "making or changing"]) if sample == "v1" else ([],):
                hold = [h for h in hold if not (h == "making or changing" and f.startswith("created"))]
                rows.append({"sample": sample, "feature": f, "outcome": o, "holding": " + ".join(hold) or "nothing", "share_without": shares(S[~S[f]], o)["share"], "share_with": shares(S[S[f]], o)["share"]} | contrast(S, o, f, False, True, hold, rng, 200))
    H = S[(S["mode"] == "modified") & (S.subject == "human")]  # a being that does not exist yet cannot agree
    if H.groupby("agreed").imdb_id.nunique().reindex(["agreed", "not agreed"], fill_value=0).min() >= 10:
        for o in ("loss_facts", "use_facts", "loss_neutral", "use_neutral"):
            for hold in ([], ["technique", "purpose"]) if sample == "v1" else ([],):
                rows.append({"sample": sample, "feature": "agreed to it (modified people; against not agreed)", "outcome": o, "holding": " + ".join(hold) or "nothing", "share_without": shares(H[H.agreed == "not agreed"], o)["share"], "share_with": shares(H[H.agreed == "agreed"], o)["share"]} | contrast(H, o, "agreed", "not agreed", "agreed", hold, rng, 200))
write(pd.DataFrame(rows), "purpose_and_context.csv")

# ---- both concerns about one being, by the size of its part; and by what was done to it ----
B["part"] = np.select([B.protagonist | B.antagonist, B.roles.str.contains("supporting")], ["leading", "supporting"], "minor or none")
B["harm_not_endorsed"] = B.harms_verdicts.map(lambda s: s not in ("none", "endorsed"))
rows = []
for sample in ("v1", "batch7"):
    for who, m in (("all but microbes", True), ("standing: person", B.standing == "person"), ("standing: sentient", B.standing == "sentient"), ("human", B.subject == "human"), ("animal", B.subject == "animal")):
        for size in ("any", "leading", "supporting", "minor or none"):
            f = B[(B["sample"] == sample) & m & ((B.part == size) | (size == "any"))]
            for o in ("loss_facts", "harms_other", "harms_maker", "breaks_free", "harm_not_endorsed"):
                g = f.groupby("used_or_confined").imdb_id.nunique()
                if len(g) == 2 and g.min() >= 8:
                    rows.append({"sample": sample, "who": who, "part": size, "outcome": o, "share_if_not_used": shares(f[~f.used_or_confined], o)["share"], "share_if_used": shares(f[f.used_or_confined], o)["share"]} | contrast(f, o, "used_or_confined", False, True, [], rng, 300))
write(pd.DataFrame(rows), "used_then_harms.csv")

# ---- the same work treats people and others? standing and subject compared inside works ----
rows = []
for name, col, a, b in (("animal or other less human", "subject", ["human"], ["animal", "other"]), ("person less sentient", "standing", ["sentient"], ["person"]), ("created less modified", "mode", ["modified"], ["created"]), ("cloning less engineering", "technique", ["engineering"], ["cloning"])):
    for sample, S in (("v1", B[B["sample"] == "v1"]), ("v1 and batch 7", B)):
        for o in ("loss_facts", "use_facts", "loss_neutral", "use_neutral", "breaks_free", "dignity_victim"):
            x, y = (S[S[col].isin(v)].groupby("imdb_id")[o].mean() for v in (a, b))
            d = (y - x).dropna()
            draws = rng.choice(d.to_numpy(), (2000, len(d))).mean(axis=1) if len(d) else np.array([np.nan])
            rows.append({"contrast": name, "sample": sample, "outcome": o, "works_with_both_kinds": len(d), "points": 100 * d.mean(), "low": 100 * np.percentile(draws, 2.5), "high": 100 * np.percentile(draws, 97.5)})
write(pd.DataFrame(rows), "within_works.csv")

# ---- does the difference between animals and people last? and the use of beings that only feel ----
rows = []
for label, col, a, b in (("animal less human", "subject", "human", "animal"), ("person less sentient", "standing", "sentient", "person"), ("cloning less engineering, human beings", "technique", "engineering", "cloning")):
    for lo, hi in ((0, 1999), (2000, 2009), (2010, 2100)):
        S = B[B.year.between(lo, hi) & ((B.subject == "human") | (col != "technique"))]
        for o in ("loss_facts", "use_facts", "loss_neutral", "use_neutral"):
            rows.append({"contrast": label, "years": f"{lo or 'to'}-{hi if hi < 2100 else ''}", "outcome": o} | contrast(S, o, col, a, b, [], rng, 300))
B["era"] = np.where(B.year < 2000, "before 2000", np.where(B.year >= 2010, "2010 on", "2000-09"))
for label, m in (("beings that only feel", B.standing == "sentient"), ("animals", B.subject == "animal"), ("people", B.subject == "human")):
    for o in ("loss_facts", "use_facts", "loss_neutral", "use_neutral"):
        rows.append({"contrast": f"{label}: 2010 on less before 2000", "years": "all", "outcome": o} | contrast(B[m], o, "era", "before 2000", "2010 on", [], rng, 300))
write(pd.DataFrame(rows), "contrasts_by_period.csv")
