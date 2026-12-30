"""Like-for-like comparison of the four therapeutic samples (R006). Run: uv run python runs/explore/comparable_care/analyse.py
Writes works.csv, agreement.csv, ladder.csv, differences.csv, stratified.csv, outcome_domains.csv, payers.csv, supply.csv, precision_now.csv, sample_needed.csv.

What is compared is the verdict on the treatment acts themselves, the only judgement of the treatment that exists in all four fields. One work, one vote:
a work with several qualifying acts counts by their mean (the curator, 2026-12-30). Exploratory: R004's results were known when this was written."""
import json
import os
import random
from collections import Counter, defaultdict
from math import sqrt

from common import FIELDS, ROOT, VERDICTS, load, outcome, outcomes, payer, payers, recipients, rows, somebody, subjects, works, worst, write
import acts as r004

SEED, DRAWS = 20261251, 10000
Z = 1.959964
STEPS = ("helped, not harmed", "+ nobody else pays (coded)", "+ patient or guardian agreed", "+ coded as not experimental")


def wilson(p, n, z=Z):
    if not n:
        return 0.0, 1.0
    d, m, h = 1 + z * z / n, p + z * z / (2 * n), z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (m - h) / d), min(1.0, (m + h) / d)


def newcombe(p1, n1, p2, n2):
    """p1 - p2 with Newcombe's interval (method 10). Approximate when p is a mean of shares."""
    (l1, u1), (l2, u2) = wilson(p1, n1), wilson(p2, n2)
    d = p1 - p2
    return d, d - sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)


def pct(x):
    return f"{100 * x:.0f}"


def qualifies(a, step, clear, narrow=True):
    """Does this act meet the conditions up to `step`? All of them hold in the same act, except who pays, which is asked of the work's treatment as a whole."""
    if {v for _, v in outcomes(a)} != {"benefit"}:
        return False
    if step >= 1 and not clear:
        return False
    if step >= 2 and not {x["consent"] for x in recipients(a)} <= {"agreed", "proxy"}:
        return False
    return not (step >= 3 and a["experimental"] != "no")


def verdict(w, o):
    v = w["J"].get(o, "not_judged")  # An act without a judgement is absent from judgements.json.
    if v not in (*VERDICTS, "not_judged"):
        msg = f"{w['title']} act {o}: unknown verdict {v}"
        raise ValueError(msg)
    return v


def nobody_else(f, i, w, a, kinds):
    """Does nobody else pay for the treatment of the work, or for its part of the kinds asked about?"""
    return worst(payers([x for x in w["acts"] if kinds is None or w["orders"][x["order"]] & kinds], w["some"])) == "nobody_coded"


def shares(ws, step, kinds=None, keep=lambda f, i: True, clear_of=nobody_else, missing=None):
    """{field: {id: (share of each verdict)}} and {field: works that meet the conditions but were never judged}. `missing` counts the acts never judged."""
    got, silent = defaultdict(dict), Counter()
    for (f, i), w in sorted(ws.items()):
        if not keep(f, i):
            continue
        mine = [a["order"] for a in w["acts"] if qualifies(a, step, clear_of(f, i, w, a, kinds)) and (kinds is None or w["orders"][a["order"]] & kinds)]
        told = [v for o in mine if (v := verdict(w, o)) != "not_judged"]
        if missing is not None and mine:
            missing[f, "acts"] += len(mine)
            missing[f, "acts not judged"] += len(mine) - len(told)
            missing[f, "works judged only in part"] += 0 < len(told) < len(mine)
        if told:
            got[f][i] = tuple(told.count(v) / len(told) for v in VERDICTS)
        elif mine:
            silent[f] += 1
    return got, silent


def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs)


def stratified(cells, a, b):
    """Mantel-Haenszel difference a - b in the endorsed share over strata where both fields have works. cells: {stratum: {field: [shares]}}"""
    top = bottom = 0.0
    for c in cells.values():
        x, y = c.get(a, []), c.get(b, [])
        if x and y:
            w = len(x) * len(y) / (len(x) + len(y))
            top += w * (mean(x) - mean(y))
            bottom += w
    return top / bottom if bottom else None


def margin_testable(p, n1, n2):
    """Smallest margin that a test of equivalence passes with 80% power when the two shares are really equal (two one-sided tests at 5%)."""
    return (1.644854 + 1.281552) * sqrt(p * (1 - p) * (1 / n1 + 1 / n2))


def needed(p, margin):
    n = 2 * p * (1 - p) * ((1.644854 + 1.281552) / margin) ** 2
    return int(n) + (n > int(n))


def main():
    ws = works()
    series = {r["imdb_id"] for r in rows("runs/explore/genetic_therapy/settled.csv") if r["type"] == "series"}
    write("works.csv", ("field", "imdb_id", "title", "outcome", "payer_coded", "portrayal_of", "care_value", "imposed_care_value"),
          [(f, i, w["title"], outcome(w["acts"]) if w["acts"] else "no_treatment_act", payer(w) if w["acts"] else "not_applicable", "medicine as a whole" if f == "medicine" else "the treatment",
            w["values"].get("care", "not_shown"), w["values"].get("imposed_care", "not_applicable" if f in ("medicine", "genetics") else "not_shown")) for (f, i), w in sorted(ws.items())])

    # 1. How well the rule finds the outcome in genetics, where two blind coders gave it.
    same = {"helps": "helps", "harms": "harms", "both": "both", "no_effect": "none_coded", "not_told": "none_coded"}
    old = {"helps": "helps", "harms": "harms", "both": "both", "blocked": "none_coded", "failed": "none_coded", "not_told": "none_coded"}
    out = []
    for name, f in (("R004: everybody affected", lambda w: old[r004.outcome(w["acts"])]), ("R006: those meant to benefit", lambda w: outcome(w["acts"]))):
        c = Counter((same[w["coded"]], f(w)) for (g, _), w in ws.items() if g == "genetics")
        out += [(name, a, b, n, "yes" if a == b else "no") for (a, b), n in sorted(c.items())]
        print(name, sum(n for (a, b), n in c.items() if a == b), "of", sum(c.values()))
    write("agreement.csv", ("rule", "coded_directly", "derived", "works", "same"), out)

    # 2. The ladder and the differences.
    ladder, diffs = [], []
    views = (("all", None, lambda f, i: True), ("care only (without imposed care)", {"care"}, lambda f, i: True), ("without genetic series", None, lambda f, i: f != "genetics" or i not in series),
             ("only works whose whole treatment helps and harms no patient", None, lambda f, i: outcome(ws[f, i]["acts"]) == "helps"))
    for view, kinds, keep in views:
        for s, step in enumerate(STEPS):
            got, silent = shares(ws, s, kinds, keep)
            for f in FIELDS:
                g = got[f].values()
                n = len(g)
                p = [mean(x[k] for x in g) if n else 0 for k in range(4)]
                lo, hi = wilson(p[3], n)
                ladder.append((view, step, f, n, silent[f], *(pct(x) if n else "-" for x in p), f"{pct(lo)}-{pct(hi)}" if n else "-", sum(x[0] > 0 for x in g)))
            for f in FIELDS[:3]:
                a, b = [x[3] for x in got["genetics"].values()], [x[3] for x in got[f].values()]
                if a and b:
                    d, lo, hi = newcombe(mean(a), len(a), mean(b), len(b))
                    diffs.append((view, step, f"genetics - {f}", len(a), len(b), pct(d), pct(lo), pct(hi)))
    write("ladder.csv", ("view", "conditions", "field", "works", "works_never_judged", *(f"pct_{v}" for v in VERDICTS), "ci_endorsed_approx", "works_with_a_condemned_act"), ladder)
    write("differences.csv", ("view", "conditions", "comparison", "works_genetics", "works_other", "difference_endorsed", "low", "high"), diffs)

    # 2b. Three checks of the second step: who pays asked of each act alone; the blind reading of who pays (genetics only); and works never judged counted as not endorsed.
    blind = {r["imdb_id"]: r["blind_reading"] for r in rows("runs/payers/private/settled.csv")}
    out = []
    by_act, silent = shares(ws, 1, clear_of=lambda f, i, w, a, kinds: not payers([a], w["some"]))
    for f in FIELDS:
        out.append(("who pays asked of each act alone", f, len(by_act[f]), silent[f], *(f"{100 * x:.0f}" for x in (mean(v[3] for v in by_act[f].values()), *wilson(mean(v[3] for v in by_act[f].values()), len(by_act[f]))))))
    for name, want in (("blind reading: nobody pays", {"nobody"}), ("blind reading: nobody pays, or given freely", {"nobody", "given"}), ("blind reading: taken", {"taken"})):
        got, silent = shares(ws, 0, keep=lambda f, i, want=want: f == "genetics" and blind.get(i) in want)
        g = [x[3] for x in got["genetics"].values()]
        print(name, ": no helping act by the rule in", sum(v in want for v in blind.values()) - len(g) - silent["genetics"])
        out.append((name, "genetics", len(g), silent["genetics"], *(f"{100 * x:.0f}" for x in (mean(g), *wilson(mean(g), len(g))))))
    for s in (0, 1):
        got, silent = shares(ws, s)
        for f in FIELDS:
            g = [x[3] for x in got[f].values()]
            n = len(g) + silent[f]
            out.append((f"{STEPS[s]}; works never judged counted as not endorsed", f, n, 0, *(f"{100 * x:.0f}" for x in (sum(g) / n, *wilson(sum(g) / n, n)))))
    missing = Counter()
    shares(ws, 0, missing=missing)
    write("not_judged.csv", ("field", "counted", "n"), [(f, k, missing[f, k]) for f in FIELDS for k in ("acts", "acts not judged", "works judged only in part")])

    # 2c. How much the gap changes when works where somebody else pays are left out: whole works drawn again within each field.
    def gap(sample, s, f):
        x = [v[s] for g, v in sample if g == "genetics" and v[s] is not None]
        y = [v[s] for g, v in sample if g == f and v[s] is not None]
        return mean(x) - mean(y)
    rng = random.Random(SEED)
    change = []
    for view, _, keep in (views[0], views[3]):
        steps = [shares(ws, s, keep=keep)[0] for s in (0, 1)]
        for f in FIELDS[:3]:
            units = {g: [tuple(st[g][i][3] if i in st[g] else None for st in steps) for i in steps[0][g]] for g in ("genetics", f)}
            whole = [(g, v) for g, vs in units.items() for v in vs]
            real = gap(whole, 1, f) - gap(whole, 0, f)
            draws = []
            for _ in range(DRAWS):
                e = [(g, v) for g, vs in units.items() for v in rng.choices(vs, k=len(vs))]
                draws.append(gap(e, 1, f) - gap(e, 0, f))
            draws.sort()
            change.append((view, f"genetics - {f}", pct(real), pct(draws[int(.025 * DRAWS)]), pct(draws[int(.975 * DRAWS)])))
    write("gap_change.csv", ("view", "comparison", "change_when_nobody_else_pays", "low", "high"), change)
    write("checks.csv", ("check", "field", "works", "works_never_judged", "pct_endorsed", "low", "high"), out)

    # 3. The same, holding consent and payers equal by strata instead of discarding works.
    got, _ = shares(ws, 0)
    cells = defaultdict(lambda: defaultdict(list))
    for f in FIELDS:
        for i, x in got[f].items():
            w = ws[f, i]
            good = [a for a in w["acts"] if qualifies(a, 0, True) and w["J"].get(a["order"], "not_judged") in VERDICTS]
            agreed = all({q["consent"] for q in recipients(a)} <= {"agreed", "proxy"} for a in good)
            cells["agreed" if agreed else "not agreed or not stated", "nobody else pays" if payer(w) == "nobody_coded" else "somebody may pay"][f].append(x[3])
    out = [(*k, f, len(c.get(f, [])), pct(mean(c[f])) if c.get(f) else "-") for k, c in sorted(cells.items()) for f in FIELDS]
    rng = random.Random(SEED)
    for f in FIELDS[:3]:
        d = stratified(cells, "genetics", f)
        pool = {g: [(k, x) for k, c in sorted(cells.items()) for x in c.get(g, [])] for g in ("genetics", f)}
        draws = []
        for _ in range(DRAWS):
            e = defaultdict(lambda: defaultdict(list))
            for g, xs in pool.items():
                for k, x in rng.choices(xs, k=len(xs)):
                    e[k][g].append(x)
            draws.append(stratified(e, "genetics", f))
        draws.sort()
        used = [(len(c["genetics"]), len(c[f])) for c in cells.values() if c.get("genetics") and c.get(f)]
        raw = mean(x[3] for x in got["genetics"].values()) - mean(x[3] for x in got[f].values())
        out.append(("difference held equal", f"unadjusted {pct(raw)}", f"genetics - {f}", f"{sum(a for a, _ in used)} and {sum(b for _, b in used)}", f"{pct(d)} ({pct(draws[int(.025 * DRAWS)])} to {pct(draws[int(.975 * DRAWS)])})"))
    write("stratified.csv", ("consent", "who_pays", "field", "works", "pct_endorsed"), out)

    # 4. Benefits outside health, which the rule leaves out.
    out = []
    for f in FIELDS:
        for name, dom in (("health", r004.HEALTH), ("any", None)):
            n = sum(any(y["valence"] == "benefit" and (dom is None or y["domain"] in dom) for a in w["acts"] if a["success"] != "stopped" for x in recipients(a) for y in x["outcomes"]) for (g, _), w in ws.items() if g == f)
            out.append((f, name, n, sum(g == f for g, _ in ws)))
    write("outcome_domains.csv", ("field", "benefit_counted", "works_with_benefit", "works"), out)

    # 5. Who else bears a cost, by the same mechanical rule in the four fields, and the blind reading in genetics.
    out = []
    for f in FIELDS:
        for name, test in (("every work with a treatment", lambda w: bool(w["acts"])), ("patients helped, not harmed", lambda w: outcome(w["acts"]) == "helps")):
            mine = [w for (g, _), w in ws.items() if g == f and test(w)]
            c = Counter(payer(w) for w in mine)
            for k in ("nobody_coded", "given", "taken", "unclear"):
                lo, hi = wilson(c[k] / len(mine), len(mine))
                out.append(("coded facts", f, name, k, c[k], len(mine), pct(c[k] / len(mine)), f"{pct(lo)}-{pct(hi)}"))
    names = {"medical": "medicine", "psychological": "psychology", "psychiatric": "psychiatry", "genetic": "genetics"}
    c = defaultdict(Counter)
    for r in rows("runs/explore/why_research_negative/cases.csv"):
        if r["research_acts"] != "none":
            f, (facts, _) = names[r["field"]], load(names[r["field"]], r["imdb_id"])
            mine = {int(o) for o in r["research_acts"].split("|")}
            acts = [a for a in facts["actions"] if a["order"] in mine and a["success"] != "stopped"]
            if acts:
                c[f][worst(subjects(acts, somebody(facts)))] += 1
    for f in FIELDS:
        n = sum(c[f].values())
        for k in ("nobody_coded", "given", "taken", "unclear"):
            lo, hi = wilson(c[f][k] / n, n)
            out.append(("coded facts", f, "RESEARCH (R005): those it is done to", k, c[f][k], n, pct(c[f][k] / n), f"{pct(lo)}-{pct(hi)}"))
    c = Counter(blind.values())
    for k in ("nobody", "given", "taken", "unclear"):
        lo, hi = wilson(c[k] / len(blind), len(blind))
        out.append(("blind reading", "genetics", "coded directly as helped, not harmed", k, c[k], len(blind), pct(c[k] / len(blind)), f"{pct(lo)}-{pct(hi)}"))
    for (b, m), n in sorted(Counter((b, payer(ws["genetics", i])) for i, b in blind.items()).items()):
        out.append(("check: blind reading / coded facts", "genetics", b, m, n, len(blind), "-", "-"))
    write("payers.csv", ("source", "field", "group", "who_pays", "works", "of", "pct", "ci"), out)

    # 6. Works coded in passing for these fields, outside the drawn samples: what is left to enlarge the comparison without new facts.
    have = {(f, i) for f, i in ws} | {(f, r["imdb_id"]) for f in ("psychology", "psychiatry") for r in rows(f"runs/{f}_split/private/results/settled.csv")}
    out = Counter()
    for i in sorted(os.listdir(ROOT / "runs/shared/codings")):
        if not (ROOT / "runs/shared/codings" / i / "judgements.json").exists():
            continue
        facts, J = load("medicine", i)
        for f, tag in (("medicine", "medical"), ("psychology", "psychological"), ("psychiatry", "psychiatric")):
            acts = [a for a in facts["actions"] if tag in a["field"] and a["act"] in r004.TREATS and r004.AIMS & set(a["purpose"])]
            if (f, i) in have or not acts:
                continue
            judged = any(qualifies(a, 0, True) and a["order"] in J for a in acts)
            out[f, "1 with a treatment act"] += 1
            out[f, "2 with a judged act that helps and harms no patient"] += judged
            out[f, "3 and nobody else pays (coded)"] += judged and worst(payers(acts, somebody(facts))) == "nobody_coded"
    write("supply.csv", ("field", "works_outside_the_sample", "works"), [(*k, n) for k, n in sorted(out.items())])

    # 6b. The outcome by the rule against the two readers of the imposed care pilot, act by act.
    read = defaultdict(list)
    for p in sorted((ROOT / "runs/imposed_care/pilot/coders").glob("facts-*/tt*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for a in d["acts"]:
            read[d["imdb_id"], a["order"]].append(a["patient_outcome"])
    c = Counter()
    for (i, o), v in read.items():
        facts, _ = load("psychiatry", i)
        c[outcome([a for a in facts["actions"] if a["order"] == o]), *v] += 1
    write("pilot_check.csv", ("rule", "reader_1", "reader_2", "acts"), [(*k, n) for k, n in sorted(c.items())])

    # 7. What these numbers can show.
    now = []
    for s, step in enumerate(STEPS):
        got, _ = shares(ws, s)
        g = len(got["genetics"])
        for f in FIELDS[:3]:
            n = len(got[f])
            if g and n:
                for p in (0.8, 0.9):
                    now.append((step, f"genetics - {f}", g, n, pct(p), f"{100 * Z * sqrt(p * (1 - p) * (1 / g + 1 / n)):.0f}", f"{100 * margin_testable(p, g, n):.0f}"))
    for step in (0, 1):  # Genetics cannot grow without coding new works: the best that more works in the other field can do.
        got, _ = shares(ws, step)
        g = len(got["genetics"])
        for p in (0.8, 0.9):
            now.append((STEPS[step], "genetics - a field with unlimited works", g, "unlimited", pct(p), f"{100 * Z * sqrt(p * (1 - p) / g):.0f}", f"{100 * margin_testable(p, g, float('inf')):.0f}"))
    write("precision_now.csv", ("conditions", "comparison", "works_genetics", "works_other", "true_share_in_both", "half_width_95", "smallest_margin_80_power"), now)
    write("sample_needed.csv", ("margin_points", "true_share_in_both", "works_per_field"), [(m, pct(p), needed(p, m / 100)) for m in (5, 10, 15, 20, 25, 30) for p in (0.7, 0.8, 0.9)])


if __name__ == "__main__":
    main()
