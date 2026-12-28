"""A check of the facts measure: a being made as a soldier, a worker or spare parts is used even if no separate act of use was coded.
Wider use = used or confined by others, or made or changed for use or as a weapon. Also: what the facts and the warnings say of the same being.
Run: uv run runs/explore/technology_subject_and_fear/wider_use.py"""
import numpy as np
import pandas as pd
from common import SEED, contrast, read_beings, shares, write

rng = np.random.default_rng(SEED)
B, _ = read_beings()
B = B[B.subject != "microbe"].copy()
B["use_wide"] = B.use_facts | B["for: use"] | B["for: weapon"]
B["loss_not_endorsed"] = B.harms_verdicts.map(lambda s: s not in ("none", "endorsed")) | B.breaks_free_verdicts.map(lambda s: s not in ("none", "endorsed"))
B["use_condemned"] = B.used_verdicts.str.contains("condemned")
rows, con = [], []
for sample in ("v1", "batch7"):
    S = B[B["sample"] == sample]
    for o in ("loss_facts", "loss_not_endorsed", "use_facts", "use_condemned", "use_wide", "loss_neutral", "use_neutral"):
        for t in ("engineering", "cloning"):
            for s in ("human", "human mixed", "animal", "other"):
                for mode in ("any", "created"):
                    f = S[(S.technique == t) & (S.subject == s) & ((S["mode"] == mode) | (mode == "any"))]
                    rows.append({"sample": sample, "outcome": o, "technique": t, "subject": s, "mode": mode} | shares(f, o, rng))
        he, hu = S[S.subject.isin(["human", "animal"])], S[S.subject == "human"]
        for name, f, col, a, b, hold in (("animal less human", he, "subject", "human", "animal", ["technique", "making or changing"]), ("cloning less engineering, human beings", hu, "technique", "engineering", "cloning", ["making or changing"]), ("created less modified, human beings", hu, "mode", "modified", "created", ["technique"]), ("person less sentient", S, "standing", "sentient", "person", ["subject"])):
            if f[f[col].isin([a, b])].groupby(col).imdb_id.nunique().min() >= 8:
                for h in ([], hold):
                    con.append({"sample": sample, "outcome": o, "contrast": name, "holding": " + ".join(h) or "nothing"} | contrast(f, o, col, a, b, h, rng))
write(pd.DataFrame(rows), "wider_use_cells.csv")
write(pd.DataFrame(con), "wider_use_contrasts.csv")
