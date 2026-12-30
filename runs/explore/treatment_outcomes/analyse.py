"""Tables for R004 from works.csv, acts.csv and the two files read by hand (cases.csv, cases_other_fields.csv). Run after acts.py and runs/payers/private/results.py:
uv run python runs/explore/treatment_outcomes/analyse.py
Writes outcomes.csv, act_outcomes.csv, matched.csv, matched_without_novelty.csv, payers.csv (first reading, superseded), payers_blind.csv, reasons_table.csv, imposed_force.csv, frame.csv. One work, one vote; 95% Wilson intervals."""
import csv
import json
from collections import Counter, defaultdict
from math import sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
V = ("negative", "mixed", "neutral", "positive")
VERDICTS = ("condemned", "contested", "unmarked", "endorsed")
FIELDS = ("medicine", "psychology", "psychiatry", "genetics")
AGAINST = {"overridden", "deceived", "unaware", "coerced", "proxy_deceived", "no_one"}


def rows(path):
    with (ROOT / path).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def mine(name):
    return rows(HERE.relative_to(ROOT) / name)


def write(name, header, data):
    with (HERE / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)
    print("\n" + name)
    for d in data:
        print("  ", *d, sep=" | ")


def ci(k, n, z=1.959964):
    if not n:
        return "-", "-"
    p = k / n
    d = 1 + z * z / n
    m = p + z * z / (2 * n)
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return f"{100 * k / n:.0f}", f"{100 * (m - h) / d:.0f}-{100 * (m + h) / d:.0f}"


def line(values):
    c = Counter(values)
    n = sum(c.values())
    assert set(c) <= set(V)
    return (n, *(c[v] for v in V), *ci(c["negative"], n), *ci(c["positive"], n))


works = mine("works.csv")
acts = mine("acts.csv")
types = {r["imdb_id"]: r["type"] for r in rows("runs/explore/genetic_therapy/settled.csv")}

# 1. Portrayal by patient outcome.
order = ("helps", "both", "harms", "failed", "blocked", "not_told", "no_treatment_act")
coded = ("helps", "both", "harms", "no_effect", "not_told")
out = []
for f in FIELDS:
    for kind in ("care", "imposed_care"):
        w = [x for x in works if x["field"] == f and x["kind"] == kind]
        if not w:
            continue
        about = "the field as a whole" if f == "medicine" else "the treatment itself"
        out.append((f, kind, "all", "-", about, *line([x["value"] for x in w])))
        for basis, col, names in (("derived", "derived_result", order), ("derived, wide", "derived_wide", order)) + ((("coded", "coded_result", coded),) if f == "genetics" else ()):
            for o in names:
                v = [x["value"] for x in w if x[col] == o]
                if v:
                    out.append((f, kind, o, basis, about, *line(v)))
        if f == "genetics":
            for o in coded:
                v = [x["value"] for x in w if x["coded_result"] == o and types[x["imdb_id"]] != "series"]
                out.append((f, kind, o, "coded, no series", about, *line(v)))
write("outcomes.csv", ("field", "kind", "patient_outcome", "basis", "portrayal_of", "works", *V, "pct_negative", "ci_negative", "pct_positive", "ci_positive"), out)

# 2. The same question act by act: the verdict on the very act, on one scale for all fields. One vote per work.
out = []
for f in FIELDS:
    for kind in ("care", "imposed_care"):
        g, met = defaultdict(lambda: defaultdict(list)), defaultdict(set)
        for a in acts:
            if (a["field"], a["kind"]) != (f, kind) or a["patient_consent"] == "no_patient" or a["success"] == "stopped":
                continue
            o = {("yes", "no"): "benefit only", ("yes", "yes"): "benefit and harm", ("no", "yes"): "harm only", ("no", "no"): "no outcome told"}[a["health_benefit"], a["health_harm"]]
            met[o].add(a["imdb_id"])
            if a["act_judgement"] == "not_judged":
                continue
            g[o][a["imdb_id"]].append(a["act_judgement"])
        for o in ("benefit only", "benefit and harm", "harm only", "no outcome told"):
            w = g[o]
            if w:
                out.append((f, kind, o, len(w), sum(map(len, w.values())), *(f"{100 * sum(x.count(v) / len(x) for x in w.values()) / len(w):.0f}" for v in VERDICTS), len(met[o]) - len(w)))
write("act_outcomes.csv", ("field", "kind", "act_outcome", "works", "acts", *(f"pct_{v}" for v in VERDICTS), "works_never_judged"), out)

# 3. Matched comparison: every condition in the same act.
out = []
steps = (
    ("treats a patient", lambda a: a["patient_consent"] != "no_patient" and {"heal", "relieve", "protect"} & set(a["purpose"].split("|"))),
    ("carried out", lambda a: a["success"] != "stopped"),
    ("benefits the patient", lambda a: a["health_benefit"] == "yes"),
    ("no harm to the patient", lambda a: a["health_harm"] == "no"),
    ("patient or guardian agreed", lambda a: set(a["patient_consent"].split("|")) <= {"agreed", "proxy"}),
    ("coded as not untested", lambda a: a["experimental"] == "no"),
    ("established practice in the story", lambda a: a["practice_status"] == "established"),
    ("no harm to others in the act", lambda a: a["other_harm"] == "none"),
)
whole = {(w["field"], w["imdb_id"]): w["value"] for w in works if w["kind"] == "care"}
for f in FIELDS:
    s = [a for a in acts if a["field"] == f and a["kind"] == "care"]
    skipped = False
    for name, test in steps:
        if f == "genetics" and name.startswith("established"):
            out.append((f, name, "not coded", "-", "-", "-", "-", "-", "-", "-"))
            skipped = True
            continue
        if skipped:  # The row of the other fields has one condition more: do not put this one beside it.
            out.append((f, name, "not coded", "-", "-", "-", "-", "-", "-", "-"))
            name = "  apart: " + name + ", established practice not coded"
        if name.startswith("patient or"):
            u = [a for a in s if a["patient_consent"] == "not_stated"]
            by = defaultdict(list)
            for a in u:
                by[a["imdb_id"]].append(a["act_judgement"])
            out.append((f, "  apart: consent not stated", len(by), len(u), *(sum(v in x for x in by.values()) for v in VERDICTS), sum(set(x) == {"not_judged"} for x in by.values()), " ".join(f"{v}:{n}" for v, n in sorted(Counter(whole[f, i] for i in by).items()))))
        s = [a for a in s if test(a)]
        by = defaultdict(list)
        for a in s:
            by[a["imdb_id"]].append(a["act_judgement"])
        out.append((f, name, len(by), len(s), *(sum(v in x for x in by.values()) for v in VERDICTS), sum(set(x) == {"not_judged"} for x in by.values()), " ".join(f"{v}:{n}" for v, n in sorted(Counter(whole[f, i] for i in by).items()))))
write("matched.csv", ("field", "condition_added", "works", "acts", *(f"works_with_act_{v}" for v in VERDICTS), "works_not_judged", "portrayal_of_those_works"), out)

# 3b. The same without the two conditions on novelty, which genetics cannot meet. A work with several acts can count by its worst verdict, by the mean share of its acts (the rule reported: the curator, 2026-12-30) or by its best one.
base = [t for name, t in steps if name in ("treats a patient", "carried out", "benefits the patient", "no harm to the patient")]
assert len(base) == 4
out = []
for f in FIELDS:
    for name, consent in (("agreed", {"agreed", "proxy"}), ("agreed or not stated", {"agreed", "proxy", "not_stated"})):
        for harm in ("any", "none to others"):
            by = defaultdict(list)
            for a in acts:
                if a["field"] == f and a["kind"] == "care" and all(t(a) for t in base) and set(a["patient_consent"].split("|")) <= consent and (harm == "any" or a["other_harm"] == "none"):
                    by[a["imdb_id"]].append(a["act_judgement"])
            told = [[v for v in x if v != "not_judged"] for x in by.values()]
            told = [x for x in told if x]
            c = Counter(next(v for v in VERDICTS if v in x) for x in told)
            share = sum(x.count("endorsed") / len(x) for x in told)
            out.append((f, name, harm, len(by), len(told), *(c[v] for v in VERDICTS[:3]), c["endorsed"], *ci(c["endorsed"], len(told)), f"{share:.1f}", *ci(share, len(told)), sum("endorsed" in x for x in told)))
write("matched_without_novelty.csv", ("field", "consent", "harm_to_others", "works_meeting", "works_judged", *(f"worst_{v}" for v in VERDICTS[:3]), "endorsed_every_act", "pct_endorsed_every_act", "ci_endorsed_every_act", "endorsed_mean_share", "pct_endorsed_mean_share", "ci_endorsed_mean_share_approx", "endorsed_some_act"), out)

# 4. Who pays, in the 39 genetic works where the patient benefits without harm (read by hand, verdicts known).
case = {r["imdb_id"]: r for r in mine("cases.csv")}
helps = {w["imdb_id"]: w for w in works if w["field"] == "genetics" and w["coded_result"] == "helps"}
assert set(case) == set(helps) and len(case) == 39
out = [("somebody else pays: " + p, *line([w["value"] for i, w in helps.items() if case[i]["payer"] == p])) for p in ("taken", "given", "unclear", "none")]
flag = defaultdict(set)
for a in acts:
    if a["field"] == "genetics" and (a["source_harmed"] == "yes" or AGAINST & set(a["source_consent"].split("|"))):
        flag["coded: a source is harmed or did not agree"].add(a["imdb_id"])
f = flag["coded: a source is harmed or did not agree"]
out.append(("coded facts, source harmed or not willing: yes", *line([w["value"] for i, w in helps.items() if i in f])))
out.append(("coded facts, source harmed or not willing: no", *line([w["value"] for i, w in helps.items() if i not in f])))
# A second, mechanical sign from the facts alone: somebody in the therapy acts is harmed, forced or deceived and gets no health benefit from them.
paid = set()
for i in helps:
    facts = json.loads((ROOT / f"works/codings/{i}/facts.json").read_text(encoding="utf-8"))
    by = {a["order"]: a for a in facts["actions"]}
    hurt, better = set(), set()
    for a in acts:
        if a["field"] == "genetics" and a["imdb_id"] == i:
            for x in by[int(a["order"])]["patients"]:
                v = {(y["valence"], y["domain"] in {"life", "body", "mind"}) for y in x["outcomes"]}
                if x["role"] in ("affected", "source") and (any(q == "harm" for q, _ in v) or x["consent"] in AGAINST - {"no_one"}):
                    hurt.add(x["id"])
                if ("benefit", True) in v:
                    better.add(x["id"])
    if hurt - better:
        paid.add(i)
out.append(("coded facts, somebody hurt or forced who is not helped: yes", *line([w["value"] for i, w in helps.items() if i in paid])))
out.append(("coded facts, somebody hurt or forced who is not helped: no", *line([w["value"] for i, w in helps.items() if i not in paid])))
print("reading and facts", sorted(Counter((case[i]["payer"], i in paid) for i in helps).items()))
print("read as taken, not in the facts", [helps[i]["title"] for i in helps if case[i]["payer"] == "taken" and i not in paid], "| in the facts, not read as taken", [(helps[i]["title"], case[i]["payer"]) for i in paid if case[i]["payer"] != "taken"])
write("payers.csv", ("group", "works", *V, "pct_negative", "ci_negative", "pct_positive", "ci_positive"), out)

blind = rows("runs/payers/private/counts.csv")
write("payers_blind.csv", ("group", "works", *V, "pct_negative", "ci_negative", "pct_positive", "ci_positive"), [tuple(r.values()) for r in blind])

# 5. Reasons, in every work with benefit and no harm to the patient that is not positive.
# Who pays comes from the blind reading; the other reasons from the first reader.
payer = {r["imdb_id"]: r["blind_reading"] for r in rows("runs/payers/private/settled.csv")}
assert set(payer) == set(helps)
out = []
for i, w in helps.items():
    if w["value"] != "positive":
        r = case[i]
        for x in [f"payer: {payer[i]}"] + [q for q in r["other_reasons"].split("|") if q != "none"]:
            out.append(("genetics", w["value"], x))
other = {(r["field"], r["imdb_id"]): r for r in mine("cases_other_fields.csv")}
need = {(w["field"], w["imdb_id"]): w["value"] for w in works if w["field"] != "genetics" and w["kind"] == "care" and w["derived_result"] == "helps" and w["value"] != "positive"}
assert set(other) == set(need), ("unread or extra", set(other) ^ set(need))
for k, v in need.items():
    out.append((k[0], v, f"{other[k]['reason']} ({other[k]['about']})"))
c = Counter(out)
write("reasons_table.csv", ("field", "portrayal", "reason", "works"), [(*k, n) for k, n in sorted(c.items(), key=lambda q: (FIELDS.index(q[0][0]), V.index(q[0][1]), -q[1], q[0][2]))])

# 6. Imposed care by the kind of force coded, and the works a common recoding would need.
out, frame = [], []
for field in ("psychiatry", "psychology"):
    settled = rows(f"runs/{field}_split/private/results/settled.csv")
    kinds = defaultdict(list)
    count = Counter()
    for r in settled:
        facts = json.loads((ROOT / f"runs/shared/codings/{r['imdb_id']}/facts.json").read_text(encoding="utf-8"))
        by = {a["order"]: a for a in facts["actions"]}
        seen = {k: {x["consent"] for o in ([] if r[f"acts_{k}"] == "none" else r[f"acts_{k}"].split("|")) for x in by[int(o)]["patients"] if x["role"] in ("affected", "source")} for k in ("care", "imposed_care")}
        if r["imposed_care"] in V:
            g = "overridden" if "overridden" in seen["imposed_care"] else "deceived, unaware, coerced or nobody consented" if seen["imposed_care"] & AGAINST else "force not coded in the facts"
            kinds[g].append(r["imposed_care"])
        a, b = r["imposed_care"] in V, bool(seen["care"] & AGAINST)
        count["imposed care judged"] += a
        count["care only, but some act against consent in the facts"] += b and not a
        count["neither, care judged"] += not a and not b and r["care"] in V
        count["neither, no care"] += not a and not b and r["care"] not in V
        frame.append((field, r["imdb_id"], r["title"], "yes" if a else "no", "yes" if b else "no", "yes" if r["care"] in V else "no"))
    for g, v in sorted(kinds.items()):
        out.append((field, g, *line(v)))
    print(field, dict(count))
write("imposed_force.csv", ("field", "force", "works", *V, "pct_negative", "ci_negative", "pct_positive", "ci_positive"), out)
with (HERE / "frame.csv").open("w", encoding="utf-8", newline="") as h:
    q = csv.writer(h, lineterminator="\n")
    q.writerow(("field", "imdb_id", "title", "imposed_care_judged", "care_act_against_consent", "care_judged"))
    q.writerows(frame)
