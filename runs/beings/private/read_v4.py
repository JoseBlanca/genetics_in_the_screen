"""Points 16 and 17 of after_the_results.md. Run: uv run runs/beings/private/read_v4.py mind|timing"""
import json
import sys

import pandas as pd
from agree import kappa
from check_v2 import HAPPENED, NS
from main_data import HERE, OUT, endorse, gap, make, read_settled

works = json.loads((HERE / "main_works.json").read_text(encoding="utf-8"))
s = read_settled()
a = make("c1", s)
a["ever"] = s.loc[a.index, "mind_ever_person"].astype(str) == "True"
a["endorsed"] = a.judge_breaking_away.map(endorse)
nw = lambda t: t.index.get_level_values(0).nunique()  # noqa: E731
title = lambda k: f"{works[k[0]]['title']}: {s.loc[k, 'name']}"  # noqa: E731


def read(run, sheet, coder):
    rows = [{"imdb_id": w["imdb_id"], "being": b["id"]} | b for p in sorted((HERE.parent / run / "agents").glob(f"{sheet}-b*-{coder}/answers/*.{sheet}.json")) for w in [json.loads(p.read_text(encoding="utf-8"))] for b in w["beings"]]
    return pd.DataFrame(rows).set_index(["imdb_id", "being"]).fillna("missing")


def agreement(one, two, fields):
    for f in fields:
        p = list(zip(one[f], two[f], strict=True))
        print(f"  {f}: n {len(p)}, same {kappa(p)[0]:.2f}, kappa {kappa(p)[1]:.2f}")


def mind():
    draw = json.loads((HERE / "mind_draw.json").read_text(encoding="utf-8"))
    one, two = read("mind", "mind", "c1"), read("mind", "mind", "c2").loc[lambda t: t.index]
    two = two.loc[one.index]
    agreement(one, two, ["mind", "changes"])
    group = {tuple(k): "asked" for k in draw["asked"]} | {tuple(k): g for g, v in draw["comparison"].items() for k in v}
    t = pd.DataFrame({"title": [title(k) for k in one.index], "group": [group[k] for k in one.index], "settled_first": s.loc[one.index, "mind"], "settled_ever_person": a.ever[one.index], "first": one.mind, "second": two.mind,
                      "first_changes": one.changes + " " + one.other_mind, "second_changes": two.changes + " " + two.other_mind, "breaks": a.breaks[one.index], "judged": a.judge_breaking_away[one.index]}, index=one.index)
    t["review"] = [x if x == y else "differ" for x, y in zip(t["first"], t.second, strict=True)]
    t.to_csv(OUT / "mind_review.csv", lineterminator="\n")
    print(pd.crosstab([t.group, t.settled_first, t.settled_ever_person], t.review).to_string())
    print(t[(t.group == "asked")][["title", "settled_first", "settled_ever_person", "first", "second", "breaks", "judged"]].to_string())
    new = {k: r == "person" if r not in {"differ", NS} else None for k, r in t.review.items()}
    a["reviewed"] = [new[k] if new.get(k) is not None else bool(a.ever[k]) for k in a.index]
    act = a[a.breaks]
    for name, m in (("first state (as reported)", act.person), ("ever a person", act.ever), ("after the review", act.reviewed)):
        for g, q in (("persons", act[m]), ("not persons", act[~m])):
            r = gap(q, "R1", "endorsed")
            print(f"{name}, {g}: recognised {r['sum_yes']} of {r['n_yes']} ({r['works_yes']} works) {r['share_yes']:.0%}; not {r['sum_no']} of {r['n_no']} ({r['works_no']}) {r['share_no']:.0%}; {r['difference']:.2f} ({r['low']:.2f} to {r['high']:.2f})")
    for name, q in (("recognised, not a person, after the review", act[(act.R1 == "yes") & ~act.reviewed]), ("person, not recognised, after the review", act[(act.R1 == "no") & act.reviewed])):
        print(name, len(q), nw(q), q.judge_breaking_away.value_counts().to_dict(), [title(k) for k in q.index])


def timing():
    one, two = read("timing", "timing", "c1"), read("timing", "timing", "c2")
    print("coded", len(one), "no act", int((one.which == "none").sum()), "; twice", len(two))
    k = [x for x in two.index if one.which[x] != "none" and two.which[x] != "none"]
    fields = ["danger_before", "danger_at", "harm_innocents", "harm_responsible", "harm_responsible_when", "view_at_the_time", "view_by_the_end"]
    agreement(one.loc[k], two.loc[k], fields)
    t = one[one.which != "none"].join(a[["R1", "judge_breaking_away"]])
    order = ["approved", "condemned", "divided", "no_side", NS]
    for f in fields[:5]:
        print(f"\n{f}: beings (works), by recognition and view of the act at the end")
        g = t[t.R1 != "unknown"].groupby(["R1", f, "view_by_the_end"]).apply(lambda x: f"{len(x)} ({nw(x)})").unstack().reindex(columns=order).fillna("0")
        print(g.to_string())
    rec = t[t.R1 == "yes"].copy()
    rec["endorsed"] = rec.judge_breaking_away.map(endorse)
    rec["weight"] = 1.0
    rows = []
    for f, yes in (("danger_before", {"yes"}), ("danger_at", {"yes"}), ("harm_innocents", HAPPENED), ("harm_responsible", HAPPENED)):
        rec["g"] = rec[f].map(lambda v, y=yes: "yes" if v in y else v)
        rows.append({"recognised beings, by": f} | gap(rec, "g", "endorsed"))
    out = pd.DataFrame(rows)
    out.to_csv(OUT / "timing_endorsed.csv", index=False, lineterminator="\n", float_format="%.3f")
    print("\n", out.round(2).to_string(index=False))
    print("\nview as it happens (rows) and from the end\n", pd.crosstab(t.view_at_the_time, t.view_by_the_end).to_string())
    print("recognised only\n", pd.crosstab(rec.view_at_the_time, rec.view_by_the_end).to_string())
    changed = t[(t.view_at_the_time != t.view_by_the_end) & (t.view_at_the_time != NS) & (t.view_by_the_end != NS)]
    for i, x in changed.iterrows():
        y = f"{two.view_at_the_time[i]} -> {two.view_by_the_end[i]}" if i in two.index and two.which[i] != "none" else "not coded twice"
        print("  ", title(i), "|", x.view_at_the_time, "->", x.view_by_the_end, "|", x.view_changes_with, "| second:", y)
    c2 = two[(two.which != "none")]
    only = [i for i in c2.index if i not in changed.index and c2.view_at_the_time[i] != c2.view_by_the_end[i] and NS not in {c2.view_at_the_time[i], c2.view_by_the_end[i]}]
    print("changes only for the second coder:", [(title(i), c2.view_at_the_time[i], c2.view_by_the_end[i]) for i in only])
    t.drop(columns=["evidence"]).to_csv(OUT / "timing.csv", lineterminator="\n")


if __name__ == "__main__":
    {"mind": mind, "timing": timing}[sys.argv[1]]()
