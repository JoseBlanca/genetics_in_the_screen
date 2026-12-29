"""The comparisons, sensitivities and reliability of plan_main.md. Written on 28 December 2026, before the first coding was complete and before any link between the two sheets was looked at.
Run when both codings are complete: uv run runs/beings/private/read_main.py -> results/main/*.csv and what it prints."""
import json
import random
from collections import Counter

import pandas as pd
from check_v2 import HAPPENED, NA, NS
from main_data import BREAKS, HERE, OUT, SEED, endorse, gap, make, read, read_settled

KEEPERS = {"maker", "user_or_keeper"}
MIN_BEINGS, MIN_WORKS = 10, 8


def lists(t, k):
    return t[k].map(lambda v: set(v.split("|")))


def line(name, row):
    return {"comparison": name} | row


def show(title, rows):
    t = pd.DataFrame(rows)
    print(f"\n## {title}")
    with pd.option_context("display.width", 260, "display.max_colwidth", 90, "display.max_rows", 300):
        print(t.round(3).to_string(index=False))
    t.to_csv(OUT / f"{title.split(' ')[0]}.csv", index=False, lineterminator="\n", float_format="%.3f")
    return t


def distribution(t, by):
    return pd.crosstab(t[by], t.judge_breaking_away)


def small(t, group):
    n = t[t[group].isin(["yes", "no"])].groupby(group)
    return any(len(x) < MIN_BEINGS or x.index.get_level_values(0).nunique() < MIN_WORKS for _, x in n) or n.ngroups < 2


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    settled = read_settled()
    second = json.loads((HERE / "main_second.json").read_text(encoding="utf-8"))
    a, b = make("c1", settled), make("c2", settled)
    print("beings", len(a), "works", a.index.get_level_values(0).nunique(), "; twice", len(b), "in", b.index.get_level_values(0).nunique())
    print("R1", Counter(a.R1), "; overall", Counter(a.by_the_work), "; at first", Counter(a.at_first))
    act = a[a.breaks].copy()
    print("break away:", len(act), "beings in", act.index.get_level_values(0).nunique(), "works; each:", {k: Counter(a[k]) for k in ("escapes", "disobeys", "refuses_function", "rebels", "released", "gets_loose")})
    act["endorsed"] = act.judge_breaking_away.map(endorse)

    # P1, P2: main comparison, and inside what the beings are
    print("\nThe complete distribution, all who break away\n", distribution(act, "R1"))
    distribution(act, "R1").to_csv(OUT / "distribution.csv", lineterminator="\n")
    parts = {"all": act, "from a controller": act[lists(act, "breaks_from").map(lambda v: "controller" in v)], "only from a jailer": act[act.breaks_from == "jailer"], "persons": act[act.person], "not persons": act[~act.person], "humans": act[act.human], "not humans": act[~act.human], "human mixed": act[act.subject == "human mixed"],
             "not human, but a person": act[~act.human & act.person], "human, person": act[act.human & act.person], "animals": act[act.subject == "animal"]}
    rows = [line(f"{name}" + (" (small)" if small(t, "R1") else ""), gap(t, "R1", "endorsed")) for name, t in parts.items()]
    show("P1P2 recognised against not recognised", rows)
    for name, t in parts.items():
        print(name, "\n", distribution(t, "R1"))
    apart = {"recognised, not a person": act[(act.R1 == "yes") & ~act.person], "person, not recognised": act[(act.R1 == "no") & act.person],
             "recognised, not human": act[(act.R1 == "yes") & ~act.human], "human, not recognised": act[(act.R1 == "no") & act.human]}
    for name, t in apart.items():
        few = len(t) < MIN_BEINGS or t.index.get_level_values(0).nunique() < MIN_WORKS
        print(f"\n{name}: {len(t)} beings in {t.index.get_level_values(0).nunique()} works{' (FEW: cases)' if few else ''}", dict(Counter(t.judge_breaking_away)))
        for i, x in t.iterrows():
            print("  ", *i, settled.loc[i, "name"], "|", x.mind, x.subject, "|", x.judge_breaking_away, "|", x.first_break)
    print("\nPersonhood and humanity instead of recognition:")
    for k in ("person", "human"):
        act[f"is {k}"] = act[k].map({True: "yes", False: "no"})
    show("KINDS instead of recognition", [line(k, gap(act, k, "endorsed")) for k in ("is person", "is human", "R1")])

    # P3: the four together
    four = pd.DataFrame({"danger": act.break_dangerous.map({"yes": 1, "no": 0}), "endorsed": act.endorsed,
                         "later harm condemned": [None if h == NS or (h in HAPPENED and j == NS) else int(h in HAPPENED and j == "condemned") for h, j in zip(act.harm_after_break, act.judge_harm_innocents, strict=True)],
                         "maker or keeper blamed": [None if v == {NS} else int(bool(v & KEEPERS)) for v in lists(act, "blamed")]}, index=act.index)
    shown = four.dropna()
    rows = [{"parts": " + ".join(c), "beings": int(shown[list(c)].all(axis=1).sum()), "works": shown[shown[list(c)].all(axis=1)].index.get_level_values(0).nunique()}
            for c in (*((k,) for k in four), ("danger", "endorsed"), ("endorsed", "later harm condemned"), ("endorsed", "maker or keeper blamed"), ("danger", "endorsed", "maker or keeper blamed"),
                      ("danger", "endorsed", "later harm condemned"), tuple(four))]
    print("\nevery part shown:", len(shown), "beings in", shown.index.get_level_values(0).nunique(), "works")
    show("P3 the four together", rows)
    for i in shown[shown.all(axis=1)].index:
        print("  ", *i, settled.loc[i, "name"], "|", act.first_break[i])

    # sensitivity
    rows = [line(f"definition {d}", gap(act, d, "endorsed")) for d in ("R1", "R2", "R3", "R4", "R5", "overall", "at_first_judged")]
    for rule in ("divided counts", "divided out", "not shown is no", "approved or condemned"):
        rows.append(line(rule, gap(act.assign(endorsed=act.judge_breaking_away.map(lambda v, r=rule: endorse(v, r))), "R1", "endorsed")))
    for name, up in (("extreme: not shown endorsed in the recognised only", "yes"), ("extreme: not shown endorsed in the others only", "no")):
        rows.append(line(name, gap(act.assign(endorsed=[float(r == up) if v == NS else endorse(v) for r, v in zip(act.R1, act.judge_breaking_away, strict=True)]), "R1", "endorsed")))
    rows.append(line("without the judgements that cannot be told", gap(act[~lists(act, "cannot_tell").map(lambda v: "judge_breaking_away" in v)], "R1", "endorsed")))
    earlier = {i for f in ("val_works.json", "val2_works.json") for i in json.loads((HERE / f).read_text(encoding="utf-8"))} | read_pilot_works()
    rows.append(line("without the pilot and validation works", gap(act[~act.index.get_level_values(0).isin(earlier)], "R1", "endorsed")))
    roles = settled.loc[act.index, "roles"].str.split("|").map(set)
    rows.append(line("leading and supporting beings", gap(act[roles.map(lambda s: bool(s & {"protagonist", "antagonist", "supporting"})).to_numpy()], "R1", "endorsed")))
    rows.append(line("escapes only", gap(act[act.escapes.isin(HAPPENED)], "R1", "endorsed")))
    one = act[act.endorsed.notna() & (act.R1 != "unknown")].sample(frac=1, random_state=SEED).groupby(level=0).head(1)
    rows.append(line("one being a work, at random", gap(one, "R1", "endorsed")))
    for name, t in (("second coders", b), ("first coders, the same works", a[a.index.isin(b.index)])):
        t = t[t.breaks].copy()
        t["endorsed"], t["weight"] = t.judge_breaking_away.map(endorse), [1 / second[i]["probability"] for i in t.index.get_level_values(0)]
        rows.append(line(name, gap(t, "R1", "endorsed")))
    show("SENS sensitivity", rows)

    reliability(a, b, second, settled)
    questions(a, act, settled)


def read_pilot_works():
    return set(json.loads((HERE.parents[1] / "being_pilot/works.json").read_text(encoding="utf-8")))


def reliability(a, b, second, settled):
    print("\n## RELIABILITY")
    work = a.index.get_level_values(0)
    print("groups", Counter(x["group"] for x in second.values()), "; coded twice", sum(x["twice"] for x in second.values()))
    for name, new, old in (("escapes yes", a.escapes == "yes", a.settled_free), ("escapes yes or attempted", a.escapes.isin(HAPPENED), a.settled_free),
                           ("escapes or rebels, yes or attempted", a.escapes.isin(HAPPENED) | a.rebels.isin(HAPPENED), a.settled_free), ("harms a controller", a.harms_controller.isin(HAPPENED), a.settled_harms)):
        by = pd.DataFrame({"new": new, "old": old})
        w = by.groupby(level=0).any()
        print(f"{name}: beings settled {old.sum()}, confirmed {(new & old).sum()}, rejected {(~new & old).sum()}, new {(new & ~old).sum()} | works settled {w.old.sum()}, confirmed {(w.new & w.old).sum()}, new {(w.new & ~w.old).sum()}")
    rejected = a[a.settled_free & ~a.escapes.isin(HAPPENED)]
    for i, x in rejected.iterrows():
        print("   rejected:", *i, settled.loc[i, "name"], "| escapes", x.escapes, "released", x.released, "gets_loose", x.gets_loose, "rebels", x.rebels, "|", x.first_break)
    # what a first coder misses, by group, and the estimate for the 416
    both = a.index.intersection(b.index)
    one, two = a.loc[both], b.loc[both]
    rows, rng = [], random.Random(SEED)
    for name, f in (("escape", lambda t: t.escapes.isin(HAPPENED)), ("any breaking away", lambda t: t[list(BREAKS)].isin(HAPPENED).any(axis=1))):
        x, y = f(one).groupby(level=0).any(), f(two).groupby(level=0).any()
        for g in ("random at the start", "settled", "first coder", "rest"):
            ids = [i for i in x.index if second[i]["group"] == g]
            rows.append({"what": name, "group": g, "works twice": len(ids), "of": sum(v["group"] == g for v in second.values()), "both": sum(x[i] and y[i] for i in ids), "first only": sum(x[i] and not y[i] for i in ids), "second only": sum(y[i] and not x[i] for i in ids), "neither": sum(not x[i] and not y[i] for i in ids)})
        weight = {i: 1 / second[i]["probability"] for i in x.index}
        def estimate(ids, x=x, y=y, weight=weight):
            return sum(weight[i] for i in ids if y[i] and not x[i]), sum(weight[i] for i in ids if x[i] or y[i])
        groups = {g: [i for i in x.index if second[i]["group"] == g] for g in {second[i]["group"] for i in x.index}}
        drawn = [estimate([i for ids in groups.values() for i in rng.choices(ids, k=len(ids))]) for _ in range(2000)]
        missed, total = estimate(list(x.index))
        q = pd.DataFrame(drawn).quantile([0.025, 0.975])
        first = int(f(a).groupby(level=0).any().sum())
        print(f"{name}: first coders find {first} of {work.nunique()} works; estimated works that only a second coder finds: {missed:.0f} ({q[0].iloc[0]:.0f} to {q[0].iloc[1]:.0f}); found by one or the other {total:.0f} ({q[1].iloc[0]:.0f} to {q[1].iloc[1]:.0f})")
    show("MISSED by group", rows)


def questions(a, act, settled):
    """Questions D to I of the brief, and the curator's special cases; A to C are P1 and P2."""
    print("\n## QUESTIONS")
    used = a[(a.used == "yes") | (a.use_attempted == "yes")]
    print("D use condemned and breaking away approved:", ((act.judge_use == "condemned") & (act.judge_breaking_away == "approved")).sum(), "of", ((act.judge_use != NA) & (act.judge_use != NS) & act.endorsed.notna()).sum(), "; judge_use among the used", dict(Counter(used.judge_use)))
    h = act[act.harm_after_break.isin(HAPPENED)]
    print("E harm to the innocent after it:", len(h), pd.crosstab(h.judge_breaking_away, h.judge_harm_innocents), sep="\n")
    rows = []
    for p in sorted({v for s in lists(act, "made_for") for v in s}):
        t = act[lists(act, "made_for").map(lambda s, p=p: p in s) & act.endorsed.notna()]
        rows.append({"made for": p, "beings": len(t), "works": t.index.get_level_values(0).nunique(), "endorsed": int(t.endorsed.sum())})
    show("F purpose", rows)
    did = a[~a.blamed.isin([NA])]
    print("G does harm:", len(did), "; blamed:", dict(Counter(v for s in lists(did, "blamed") for v in s)), "; maker, not itself:", int(lists(did, "blamed").map(lambda s: "maker" in s and "itself" not in s).sum()))
    print("H wronged x danger\n", pd.crosstab(a.wronged, a.danger))
    r = act[act.refuses_function.isin(HAPPENED) & ~act.escapes.isin(HAPPENED)]
    print("I refuses without escaping:", len(r), dict(Counter(r.judge_breaking_away)))
    out = act.assign(is_liberation=act.out_of_control_as.map({"liberation": 1.0, "both": 1.0, "threat": 0.0, "neither": 0.0}))
    show("LIBERATION out of control shown as liberation", [line("liberation or both", gap(out, "R1", "is_liberation"))])
    cases = {"not human, recognised": a[~a.human & (a.R1 == "yes")], "human, appears as something": a[a.human & a.by_the_work.isin(["something", "both"])], "not human, a person's mind": a[~a.human & a.person],
             "recognition changes": a[(a.turn != "none")]}
    for name, t in cases.items():
        print(f"{name}: {len(t)} beings in {t.index.get_level_values(0).nunique()} works; break away {int(t.breaks.sum())}; R1 {dict(Counter(t.R1))}; overall {dict(Counter(t.by_the_work))}")
    t = cases["recognition changes"]
    print(pd.crosstab(t.at_first, t.by_the_end))
    for name, t in cases.items():
        t.drop(columns=["doubts"], errors="ignore").assign(name=settled.loc[t.index, "name"]).to_csv(OUT / f"cases_{name.replace(' ', '_').replace(',', '').replace(chr(39), '')}.csv", lineterminator="\n")
    a.assign(name=settled.loc[a.index, "name"]).to_csv(OUT / "beings_first_coding.csv", lineterminator="\n")


if __name__ == "__main__":
    assert read("events", "c1").index.get_level_values(0).nunique() == 416, "the first coding is not complete"
    main()
