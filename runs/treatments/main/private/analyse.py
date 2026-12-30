"""The comparison of the four fields, as fixed in plan.md. Reads settled/, the coders' files and the packets of the run; writes the tables of results/.
Corrected after the review (README.md of the run says what); the version written before the portrayals were read is in as_run/.
Run, when the round has ended: uv run runs/treatments/main/private/analyse.py

One work, one vote: the mean over its qualifying treatments. Intervals: whole works drawn again within each field; the work of two fields is drawn once for both."""
import csv
import sys
from collections import Counter, defaultdict
from math import sqrt
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RUN, ROOT = HERE.parent, HERE.parents[3]
sys.path.append(str(HERE.parents[1] / "round"))
from answers import DECIDE, DESCRIBE, is_listed, others_pay, pair, read_json, same  # noqa: E402
from build import find_two, read_works  # noqa: E402

FIELDS = ("medicine", "psychology", "psychiatry", "genetics")
PAIRS = (("genetics", "medicine"), ("genetics", "psychology"), ("genetics", "psychiatry"), ("medicine", "psychology"), ("medicine", "psychiatry"), ("psychology", "psychiatry"))
CARE = {"medicine": "medical", "psychology": "psychological", "psychiatry": "psychiatric", "genetics": "genetic"}
VALUES = ("positive", "mixed", "neutral", "negative", "cannot_tell")
SCORE = {"positive": 1.0, "mixed": 0.5, "neutral": 0.5, "negative": 0.0}
STEPS = ("helped", "+ no harm shown", "+ nobody else pays")
SEED, DRAWS, BAR = 20261256, 10000, 0.8

NOTES = """# Tables of the main round

Written by `analyse.py` (`after_*.csv` by `after.py`, `earlier.csv` by `earlier.py`) from the settled answers, the coders' files, `works.csv`, `field_acts.json` and `title_types.csv`. Seed {seed}, {draws} draws.

- Values, limits and differences are per cent or percentage points. `value` is a mean over works (one work, one vote); `positive` to `cannot_tell` count treatments. In "worst treatment" and "mean score" the value is another measure.
- `low` and `high`: 95%, whole works drawn again, as planned; too narrow in small groups near 0 or 100, so read them beside `low_newcombe` and `high_newcombe` (levels: Wilson). A draw without works in a small cell is left out.
- `works` leaves out those that nobody could judge, counted beside it.
- Side B looks for harm among the treatments of the field (in the two views that take in more treatments, among those), not among all those of the work. There the first two steps are the same by construction.
- Agreement is before settling. A treatment with acts never pairs with one listed without any, so "listed by both" is a little too low.
- The work of two fields appears under both.
- **`after_*.csv` were chosen after seeing the results.** In `after_payers.csv` the categories count the answer named in `judged`.
- `earlier.csv`: `before` is the mean share of acts called endorsed among those judged, `now` the mean share of treatments called positive. Some works in `only_now` met the conditions before too, but none of their acts had been judged.
"""


# What a treatment is

def is_harmful(t, *, carer=True):
    return t["harm"] == "yes" and (carer or t["harm_from"] != "carer")


def qualifies(t, step=2, *, carer=True, crimes=True, mindless=True):
    """In comparable circumstances up to `step`. carer: harm by the carer counts; crimes: they count as a cost to others; mindless: so do bodies without a mind."""
    if t["given"] != "yes" or t["benefit"] != "yes" or step >= 1 and is_harmful(t, carer=carer):
        return False
    return step < 2 or others_pay(t, crimes=crimes) == "nobody" or not mindless and "mindless_only" in t["pay_note"]


def belongs(t, field, acts, pool="listed"):
    """listed: holds an act that brought the work into the field; care: or is of the field by its kind of care; all: every treatment of the work."""
    return pool == "all" or is_listed(t, acts) or pool == "care" and CARE[field] in t["care"]


def is_death_asked(t):
    return t["died"] == "yes" and t["death_meant"] == "asked"


# One value per work

def value_of(ts, how="share", key="value"):
    """The value of a work from its qualifying treatments, or None when none of them could be judged."""
    told = [t[key] for t in ts if t[key] != "cannot_tell"]
    if not told:
        return None
    if how == "worst":
        return float(all(v == "positive" for v in told))
    if how == "score":
        return sum(SCORE[v] for v in told) / len(told)
    return sum(v == "positive" for v in told) / len(told)


def select(works, *, step=2, pool="listed", how="share", key="value", own="settled", both=False, harmless_work=False, keep=lambda w, t: True, keep_work=lambda w: True, **conditions):
    """({(field, id): value}, {(field, id): qualifying treatments}, works per field with qualifying treatments that nobody could judge).
    own: whose facts, "settled" or those of coder 0 or 1. both: the two facts coders must also find it comparable up to the same step."""
    got, used, silent = {}, {}, Counter()
    for (field, i), w in works.items():
        mine = [t for t in w["treatments"] if belongs(t, field, w["acts"], pool)]
        if own != "settled":  # A treatment that this coder did not list is left out; which ones are of the field stays as settled.
            mine = [t | {s: t["own"][own][s] for s in (*DECIDE, *DESCRIBE, "pay_note")} for t in mine if t["own"][own] != "not_listed"]
        if not keep_work(w) or harmless_work and any(is_harmful(t, carer=conditions.get("carer", True)) for t in mine):
            continue
        good = [t for t in mine if qualifies(t, step, **conditions) and keep(w, t) and not (both and any(x == "not_listed" or not qualifies(x, step) for x in t["own"]))]
        if not good:
            continue
        v = value_of(good, how, key)
        if v is None:
            silent[field] += 1
        else:
            got[field, i], used[field, i] = v, good
    return got, used, silent


VIEWS = {
    "main": {},
    "films and episodes only": {"keep_work": lambda w: not w["series"]},
    "main treatment only": {"keep": lambda _w, t: t["weight"] == "main"},
    "worst treatment": {"how": "worst"},
    "mean score": {"how": "score"},
    "harm by the remedy only": {"carer": False},
    "shown unharmed, for both coders": {"keep": lambda _w, t: t["signs"] == ("unharmed", "unharmed")},
    "without requested deaths": {"keep": lambda _w, t: not is_death_asked(t)},
    "without punishment, discipline, abuse or control": {"keep": lambda _w, t: not t["other_end"]},
    "crimes left out of what others pay": {"crimes": False},
    "bodies without a mind left out": {"mindless": False},
    "without unmentioned donors": {"keep": lambda _w, t: "implied_donor" not in t["pay_note"]},
    "patient or guardian agreed": {"keep": lambda _w, t: t["stance"] in {"agreed", "guardian_agreed"}},
    "with treatments of the field missing from the earlier list": {"pool": "care"},
    "all treatments of the work": {"pool": "all"},
    "both facts coders find it comparable": {"both": True},
    "portrayal by coder 1": {"key": "value_1"},
    "portrayal by coder 2": {"key": "value_2"},
    "facts and portrayal by the first coders": {"own": 0, "key": "value_1"},
    "facts and portrayal by the second coders": {"own": 1, "key": "value_2"},
}


# Intervals

def draw_weights(keys, draws=DRAWS, seed=SEED):
    """How often each work enters each draw. keys: every (field, id). Works are drawn again among those of the same field or fields."""
    fields = defaultdict(set)
    for f, i in keys:
        fields[i].add(f)
    strata = defaultdict(list)
    for i in sorted(fields):
        strata[tuple(sorted(fields[i]))].append(i)
    rng, out = np.random.default_rng(seed), {}
    for name in sorted(strata):
        ids = strata[name]
        n = rng.multinomial(len(ids), [1 / len(ids)] * len(ids), size=draws)
        out |= {i: n[:, k] for k, i in enumerate(ids)}
    return out


def draw_means(got, field, weights):
    """The mean of the field in every draw; not a number where no qualifying work was drawn."""
    mine = [(i, v) for (f, i), v in sorted(got.items()) if f == field]
    if not mine:
        return np.full(len(next(iter(weights.values()))), np.nan)
    w = np.array([weights[i] for i, _ in mine], dtype=float)
    n = w.sum(axis=0)
    return np.divide(np.array([v for _, v in mine]) @ w, n, out=np.full(len(n), np.nan), where=n > 0)


def limits(draws):
    ok = draws[~np.isnan(draws)]
    return (float(np.quantile(ok, 0.025)), float(np.quantile(ok, 0.975))) if len(ok) else (float("nan"), float("nan"))


def wilson(p, n, z=1.959964):
    d, m, h = 1 + z * z / n, p + z * z / (2 * n), z * sqrt(max(0.0, p * (1 - p)) / n + z * z / (4 * n * n))
    return max(0.0, (m - h) / d), min(1.0, (m + h) / d)


def newcombe(p1, n1, p2, n2):
    """Interval of p1 - p2. Beside the resampling, which gives no width at 0% or 100%. Approximate: the values are means of shares."""
    (l1, u1), (l2, u2) = wilson(p1, n1), wilson(p2, n2)
    d = p1 - p2
    return d - sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)


def mean_of(got, field):
    x = [v for (f, _), v in sorted(got.items()) if f == field]
    return (sum(x) / len(x), len(x)) if x else (float("nan"), 0)


def pct(x):
    return "-" if x != x else str(round(100 * x))


# Tables

def describe_levels(name, step, side, got, used, silent, weights, key="value"):
    out = []
    for f in FIELDS:
        p, n = mean_of(got, f)
        lo, hi = limits(draw_means(got, f, weights))
        c = Counter(t[key] for (g, _), ts in used.items() if g == f for t in ts)
        w_lo, w_hi = wilson(p, n) if n else (float("nan"), float("nan"))
        out.append((name, step, side, f, n, silent[f], sum(c.values()), *(c[v] for v in VALUES), pct(p), pct(lo), pct(hi), pct(w_lo), pct(w_hi)))
    return out


def describe_differences(name, step, side, got, weights):
    out = []
    for a, b in PAIRS:
        (p, n), (q, m) = mean_of(got, a), mean_of(got, b)
        if n and m:
            out.append((name, step, side, f"{a} - {b}", n, m, pct(p - q), *map(pct, limits(draw_means(got, a, weights) - draw_means(got, b, weights))), *map(pct, newcombe(p, n, q, m))))
    return out


def describe_change(name, side, before, after, weights):
    """How much each gap moves when what somebody else pays for is left out: by treatments, or every work that has one."""
    out = []
    for a, b in PAIRS:
        if min(mean_of(x, f)[1] for x in (before, after) for f in (a, b)):
            real = mean_of(after, a)[0] - mean_of(after, b)[0] - mean_of(before, a)[0] + mean_of(before, b)[0]
            d = draw_means(after, a, weights) - draw_means(after, b, weights) - draw_means(before, a, weights) + draw_means(before, b, weights)
            out.append((name, side, f"{a} - {b}", pct(real), *map(pct, limits(d))))
    return out


def describe_agreement(works):
    """Before settling, by field. A work of two fields counts in both."""
    out = []
    for f, group in ((f, group) for group in ("all of the work", "of the field") for f in FIELDS):
        mine = [w for (g, _), w in works.items() if g == f]
        found = [(w, *pair(*w["facts"])[:2]) for w in mine]
        every = group == "all of the work"
        pairs = [(a, b) for w, ps, _ in found for a, b in ps if every or is_listed(a, w["acts"]) or is_listed(b, w["acts"])]
        alone = sum(every or is_listed(x, w["acts"]) for w, _, xs in found for x in xs)
        views = [(a, next(b for b in w["views"][1] if b["id"] == a["id"])) for w in mine for a in w["views"][0] if every or any(t["id"] == a["id"] and is_listed(t, w["acts"]) for t in w["treatments"])]
        n = len(pairs)
        got = [("listed by both", n, n + alone), ("benefit", sum(same(a, b, "benefit") for a, b in pairs), n), ("harm", sum(same(a, b, "harm") for a, b in pairs), n),
               ("others pay", sum(others_pay(a) == others_pay(b) for a, b in pairs), n), ("portrayal", sum(a["value"] == b["value"] for a, b in views), len(views)),
               ("harm found by either: by both", sum(is_harmful(a) and is_harmful(b) for a, b in pairs), sum(is_harmful(a) or is_harmful(b) for a, b in pairs)),
               ("a payer found by either: by both", sum("nobody" not in (others_pay(a), others_pay(b)) for a, b in pairs), sum((others_pay(a), others_pay(b)) != ("nobody", "nobody") for a, b in pairs)),
               ("comparable for either: for both", sum(qualifies(a) and qualifies(b) for a, b in pairs), sum(qualifies(a) or qualifies(b) for a, b in pairs))]
        got += [(s, sum(same(a, b, s) for a, b in pairs), n) for s in (*DECIDE, *DESCRIBE) if s not in {"benefit", "harm"}]
        out += [(f, group, m, k, of, pct(k / of) if of else "-", "criterion" if x < 5 else "", "below the bar" if x < 5 and (not of or k < BAR * of) else "") for x, (m, k, of) in enumerate(got)]
    return out


def describe_silence(works):
    """With no harm shown: is the patient shown unharmed, or does the story say nothing? The share is over the treatments with one of these two answers."""
    out = []
    for f in FIELDS:
        mine = [t for (g, _), w in works.items() if g == f for t in w["treatments"] if belongs(t, f, w["acts"]) and t["harm"] == "not_shown"]
        for group, ts in (("all, no harm shown", mine), ("given, no harm shown", [t for t in mine if t["given"] == "yes"]), ("comparable", [t for t in mine if qualifies(t)])):
            for who, sign in (("coder 1", lambda t: t["signs"][0]), ("coder 2", lambda t: t["signs"][1]), ("settled", lambda t: t["no_harm_sign"])):
                c = Counter(sign(t) for t in ts)
                told = c["unharmed"] + c["silent"]
                out.append((f, group, who, len(ts), c["unharmed"], c["silent"], c["not_settled"], c["not_listed"], c["not_applicable"], pct(c["silent"] / told) if told else "-"))
    return out


def describe_counts(works):
    """What was found in the treatments of each field, and the special cases, counted by treatment and by work."""
    tests = {
        "of the field": lambda t: True, "given": lambda t: t["given"] == "yes", "refused": lambda t: t["given"] == "refused", "stopped": lambda t: t["given"] == "stopped", "not told whether given": lambda t: t["given"] == "not_told",
        "given, benefit": lambda t: qualifies(t, 0), "given, benefit, no harm shown": lambda t: qualifies(t, 1), "comparable": qualifies, "harm": is_harmful, "harm by the carer": lambda t: t["harm_from"] in {"carer", "both"},
        "breach of trust, no harm shown": lambda t: t["breach"] == "yes" and not is_harmful(t), "death asked for": is_death_asked, "death asked for, comparable": lambda t: is_death_asked(t) and qualifies(t),
        "death meant, not asked or not told": lambda t: t["death_meant"] in {"not_asked", "not_told"}, "punishment, discipline, abuse or control": lambda t: bool(t["other_end"]),
        "the same, comparable": lambda t: bool(t["other_end"]) and qualifies(t), "unmentioned donor": lambda t: "implied_donor" in t["pay_note"], "only bodies without a mind pay": lambda t: "mindless_only" in t["pay_note"],
        **{f"others pay: {k}": (lambda t, k=k: others_pay(t) == k) for k in ("nobody", "given", "unclear", "taken")}, **{f"others pay by a crime: {k}": (lambda t, k=k: t["pay_crime"] == k) for k in ("given", "unclear", "taken")},
        **{f"what payers knew: {k}": (lambda t, k=k: t["pay_risk"] == k) for k in ("accepted", "unknown_to_all", "not_understood", "deceived", "not_told", "not_settled")},
        **{f"what patients knew: {k}": (lambda t, k=k: t["risk"] == k) for k in ("accepted", "unknown_to_all", "not_understood", "deceived", "not_told", "not_settled")},
    }
    out = []
    for f in FIELDS:
        rows = [(i, t) for (g, i), w in works.items() if g == f for t in w["treatments"] if belongs(t, f, w["acts"])]
        missed = [(i, t) for (g, i), w in works.items() if g == f for t in w["treatments"] if belongs(t, f, w["acts"], "care") and not belongs(t, f, w["acts"])]
        n = sum(g == f for g, _ in works)
        out.append((f, "works", "-", n))
        out.append((f, "works without any act on the earlier list", "-", sum(not w["acts"] for (g, _), w in works.items() if g == f)))
        out.append((f, "works with no treatment at all", "-", sum(not w["treatments"] for (g, _), w in works.items() if g == f)))
        out.append((f, "works with treatments, whose listed acts were left out of them", "-", sum(bool(w["acts"] and w["treatments"]) and not any(is_listed(t, w["acts"]) for t in w["treatments"]) for (g, _), w in works.items() if g == f)))
        out += [(f, name, sum(test(t) for _, t in rows), len({i for i, t in rows if test(t)})) for name, test in tests.items()]
        out.append((f, "of the field by its care, missing from the earlier list", len(missed), len({i for i, _ in missed})))
    return out


# Reading

def read_run():
    """{(field, id): {...}} with, in every settled treatment, what each coder said that a sensitivity analysis needs."""
    acts, works = read_json(HERE / "field_acts.json"), {}
    with (HERE / "title_types.csv").open(encoding="utf-8") as h:
        types = {r["imdb_id"]: r["imdb_type"] for r in csv.DictReader(h)}
    for r in read_works(RUN):
        i = r["imdb_id"]
        d = read_json(RUN / f"settled/{i}.json")
        views = find_two(RUN, "view", i) if d["treatments"] else [[], []]
        if any("value" not in t for t in d["treatments"]):
            sys.exit(f"settled/{i}.json has no portrayal: the round has not finished")
        works[r["field"], i] = {"title": r["title"], "acts": acts[i][r["field"]], "series": is_series(i, types[i]), "treatments": add_coders(d["treatments"], find_two(RUN, "facts", i), views),
                                "facts": find_two(RUN, "facts", i), "views": views, "facts_by": d["facts_by"], "view_by": d.get("view_by", "nobody")}
    return works


def is_series(i, imdb_type):
    """The project's own type where the work has an entry, IMDb's (title_types.csv, from cache/imdb/title.basics.tsv.gz) where it has none."""
    path = ROOT / f"works/entries/{i}.json"
    if not path.exists():
        return imdb_type in {"tvSeries", "tvMiniSeries"}
    kind = read_json(path)["type"]
    return (kind["value"] if isinstance(kind, dict) else kind) == "series"


def add_coders(ts, facts, views):
    """Each settled treatment is matched to those of the two facts coders by the rule of the round."""
    match = [{b["id"]: a for a, b in pair(c, ts)[0]} for c in facts]
    seen = [{t["id"]: t["value"] for t in v} for v in views]
    out = []
    for t in ts:
        mine = tuple(m.get(t["id"], "not_listed") for m in match)
        out.append(t | {"signs": tuple(x if x == "not_listed" else x["no_harm_sign"] for x in mine), "own": mine, "value_1": seen[0][t["id"]], "value_2": seen[1][t["id"]]})
    return out


def write(name, header, rows):
    (HERE / "results").mkdir(exist_ok=True)
    with (HERE / "results" / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    works = read_run()
    weights = draw_weights(works)
    levels, differences, change = [], [], []
    for side, harmless in (("A: may also have a harmful treatment", False), ("B: without works that also have one", True)):
        steps = []
        for name, options in VIEWS.items():
            for step, label in enumerate(STEPS):
                got, used, silent = select(works, step=step, harmless_work=harmless, **options)
                levels += describe_levels(name, label, side, got, used, silent, weights, options.get("key", "value"))
                differences += describe_differences(name, label, side, got, weights)
                if name == "main":
                    steps.append(got)
        change += describe_change("treatments somebody else pays for left out", side, steps[1], steps[2], weights)
        no_payer = {k: v for k, v in steps[2].items() if not any(others_pay(t) != "nobody" for t in works[k]["treatments"] if belongs(t, k[0], works[k]["acts"]))}
        change += describe_change("works with any such treatment left out", side, steps[1], no_payer, weights)
        differences += describe_differences("main, without any work that has a treatment somebody else pays for", STEPS[2], side, no_payer, weights)
    write("levels.csv", ("view", "circumstances", "works_with_harm", "field", "works", "works_nobody_could_judge", "treatments", *VALUES, "value", "low", "high", "low_wilson", "high_wilson"), levels)
    write("differences.csv", ("view", "circumstances", "works_with_harm", "comparison", "works_1", "works_2", "difference", "low", "high", "low_newcombe", "high_newcombe"), differences)
    write("change.csv", ("left_out", "works_with_harm", "comparison", "change_when_nobody_else_pays", "low", "high"), change)
    write("agreement.csv", ("field", "treatments", "measure", "agree", "of", "pct", "kind", "bar"), describe_agreement(works))
    write("silence.csv", ("field", "treatments", "read_by", "n", "unharmed", "silent", "not_settled", "not_listed_by_this_coder", "harm_for_this_coder", "pct_silent_of_the_two"), describe_silence(works))
    write("counts.csv", ("field", "what", "treatments", "works"), describe_counts(works))
    slots = ("given", "benefit", "harm", "harm_from", "died", "death_meant", "no_harm_sign", "breach", "lasts", "stance", "risk", "familiar", "pay_supply", "pay_test", "pay_crime", "pay_risk", "weight", "value", "without_cost_to_others", "value_1", "value_2")
    write("treatments.csv", ("field", "imdb_id", "title", "series", "facts_by", "view_by", "id", "remedy", "listed", "comparable", "others_pay", "care", "other_end", "pay_note", *slots),
          [(f, i, w["title"], "yes" if w["series"] else "no", w["facts_by"], w["view_by"], t["id"], t["remedy"], "yes" if belongs(t, f, w["acts"]) else "no", "yes" if qualifies(t) else "no", others_pay(t),
            "|".join(t["care"]), "|".join(t["other_end"]) or "none", "|".join(t["pay_note"]) or "none", *(t[s] for s in slots)) for (f, i), w in sorted(works.items()) for t in w["treatments"]])
    (HERE / "results/README.md").write_text(NOTES.format(seed=SEED, draws=DRAWS), encoding="utf-8")
    print(len(works), "rows of field and work,", len({i for _, i in works}), "works; seed", SEED, "and", DRAWS, "draws; tables in", HERE / "results")


if __name__ == "__main__":
    main()
