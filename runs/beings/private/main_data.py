"""The answers of the main run as tables, and the measures fixed in plan_main.md. Used by agree_main.py and read_main.py. Written on 28 December 2026 before any answer beyond the first coders' notes was read."""
import json
import random
from pathlib import Path

import pandas as pd
from check_v2 import EVENT_LISTS, EVENT_SHEET, HAPPENED, NA, NS, SIGNS, STANDING

HERE = Path(__file__).resolve().parent
AGENTS = HERE.parent / "main/agents"
OUT = HERE.parent / "results/main"
SETTLED = HERE.parents[1] / "explore/technology_subject_and_fear/beings.csv"
SEED, DRAWS = 20270120, 4000
BREAKS = ("escapes", "disobeys", "refuses_function", "rebels")
FIELDS = {"standing": [*STANDING, "appears_as", "by_characters"], "events": [*EVENT_SHEET, *EVENT_LISTS, "break_dangerous", "harm_after_break", "blamed_after_break", "breaks_from"]}
FIELDS["standing"] = list(dict.fromkeys(FIELDS["standing"]))


def read(sheet, coder):
    """One row per being: the answers of the coder, lists as sorted text joined by |, `applies` no included."""
    rows = []
    for folder in sorted(AGENTS.glob(f"{sheet}-b*-{coder}")):
        for path in sorted((folder / "answers").glob(f"*.{sheet}.json")):
            w = json.loads(path.read_text(encoding="utf-8"))
            for b in w["beings"]:
                rows.append({"imdb_id": w["imdb_id"], "being": b["id"], "batch": folder.name.split("-")[1]} | {k: "|".join(sorted(v)) if isinstance(v, list) else v for k, v in b.items() if k not in {"id", "evidence"}})
    table = pd.DataFrame(rows).set_index(["imdb_id", "being"])
    assert table.index.is_unique, (sheet, coder)
    return table


def any_of(b, signs):
    said = [b[s] for s in signs]
    return "yes" if "yes" in said else "no" if "no" in said else "unknown"


def recognise(b):
    n_yes, n_no = (sum(b[s] == x for s in SIGNS) for x in ("yes", "no"))
    return {"R1": any_of(b, SIGNS), "R2": "yes" if n_yes > 1 else "no" if n_no else "unknown", "R3": "yes" if n_yes > n_no else "no" if n_no else "unknown", "R4": any_of(b, SIGNS[:4]),
            "R5": any_of(b, ("perspective", "suffering")), "overall": {"somebody": "yes", "both": "yes", "something": "no"}.get(b["by_the_work"], "unknown"),
            "at_first_judged": {"somebody": "yes", "both": "yes", "something": "no"}.get(b["at_first"], "unknown")}


def make(coder, settled):
    """The beings answered as made or changed by both sheets' coders of this number, with the measures and what the settled coding says they are."""
    s, e = read("standing", coder), read("events", coder)
    both = s.index.intersection(e.index)
    s, e = s.loc[both], e.loc[both]
    keep = (s.applies == "yes") & (e.applies == "yes")
    s, e = s[keep], e[keep]
    t = e.join(s.drop(columns=["applies", "batch", "doubts"], errors="ignore"), validate="1:1")
    t = t.join(pd.DataFrame([recognise(b) for _, b in s.iterrows()], index=s.index), validate="1:1")
    t["breaks"] = t[list(BREAKS)].isin(HAPPENED).any(axis=1)
    t["escaped"] = t.escapes == "yes"
    t["person"] = settled.loc[t.index, "mind"] == "person"
    t["mind"] = settled.loc[t.index, "mind"]
    t["human"] = settled.loc[t.index, "subject"] == "human"
    t["subject"] = settled.loc[t.index, "subject"]
    t["settled_free"] = settled.loc[t.index, "breaks_free"].astype(bool)
    t["settled_harms"] = settled.loc[t.index, "harms_maker"].astype(bool)
    return t


def read_settled():
    return pd.read_csv(SETTLED, keep_default_na=False).query("sample == 'v1'").set_index(["imdb_id", "being"])


def share(t, outcome):
    """Beings averaged inside each work, then works (weighted by `weight` if there is one)."""
    if t.empty:
        return float("nan")
    works = t.groupby("imdb_id").agg(x=(outcome, "mean"), w=("weight", "first"))
    return (works.x * works.w).sum() / works.w.sum()


def gap(t, group, outcome):
    """Share of `outcome` among those `group` marks yes, less among those it marks no, and an interval that redraws works."""
    t = t[t[group].isin(["yes", "no"]) & t[outcome].notna()].reset_index()
    t = t.assign(weight=t["weight"] if "weight" in t else 1.0)
    t[outcome] = t[outcome].astype(float)
    yes, no = t[t[group] == "yes"], t[t[group] == "no"]
    row = {"n_yes": len(yes), "works_yes": yes.imdb_id.nunique(), "sum_yes": int(yes[outcome].sum()), "share_yes": share(yes, outcome), "n_no": len(no), "works_no": no.imdb_id.nunique(),
           "sum_no": int(no[outcome].sum()), "share_no": share(no, outcome)}
    row["difference"] = row["share_yes"] - row["share_no"]
    if min(len(yes), len(no)) == 0:
        return row | {"low": float("nan"), "high": float("nan")}
    # per work: mean in each group and weight, redrawn by work
    per = {}
    for (work, g), x in t.groupby(["imdb_id", group]):
        per.setdefault(work, {"w": x["weight"].iloc[0]})[g] = x[outcome].mean()
    works, rng, drawn = sorted(per), random.Random(SEED), []
    for _ in range(DRAWS):
        total = {"yes": [0.0, 0.0], "no": [0.0, 0.0]}
        for work in rng.choices(works, k=len(works)):
            for g in ("yes", "no"):
                if g in per[work]:
                    total[g][0] += per[work][g] * per[work]["w"]
                    total[g][1] += per[work]["w"]
        if total["yes"][1] and total["no"][1]:
            drawn.append(total["yes"][0] / total["yes"][1] - total["no"][0] / total["no"][1])
    q = pd.Series(drawn).quantile([0.025, 0.975])
    return row | {"low": q.iloc[0], "high": q.iloc[1]}


def endorse(v, rule="main"):
    """1, 0 or None for the judgement of the breaking away."""
    if v == NA:
        return None
    match rule:
        case "main":
            return None if v == NS else float(v == "approved")
        case "divided counts":
            return None if v == NS else float(v in {"approved", "divided"})
        case "divided out":
            return None if v in {NS, "divided"} else float(v == "approved")
        case "not shown is no":
            return float(v == "approved")
        case "approved or condemned":
            return float(v == "approved") if v in {"approved", "condemned"} else None
    raise ValueError(rule)
