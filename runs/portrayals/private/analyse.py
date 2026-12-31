"""Results of the main round, as fixed in design.md. Writes results/*.csv and prints the tables. Run: uv run runs/portrayals/private/analyse.py"""
import csv, json, sys
from collections import Counter
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; BASE = HERE.parent; ROOT = HERE.parents[2]
V = ("negative","mixed","neutral","positive"); RANK = {"negative": 0, "neutral": 1, "mixed": 1, "positive": 2}
FIELDS = ("nature_study","medical","medical_research","psychiatric","genetics"); SEED, DRAWS = 20261232, 10_000
def table(p):
    with p.open(encoding="utf-8") as h: return list(csv.DictReader(h))
def write(name, rows):
    with (HERE/"results"/name).open("w", encoding="utf-8", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)

def read_answers(run, arm):
    """Per unit: the two coders' answers and the one that counts (the third reader's where the coders' values differ)."""
    d = BASE/run; out = {}
    for b, units in json.loads((d/"batches.json").read_text(encoding="utf-8")).items():
        if not b.startswith(arm): continue
        for u in units:
            x = [json.loads((d/f"coders/{b}-c{c}/{u}.json").read_text(encoding="utf-8")) for c in "12"]
            keys = ("value","without_unblamed_harm") if arm == "a" else ("value",)
            third = sorted(d.glob(f"coders/{arm}-t[0-9][0-9]/{u}.json"))
            if any(x[0][k] != x[1][k] for k in keys):
                if len(third) != 1: raise ValueError(f"{u}: the coders differ and there are {len(third)} third readings")
                final = json.loads(third[0].read_text(encoding="utf-8"))
            else: final = x[0]
            for y in (*x, final):
                if y["unit"] != u or any(y[k] not in (*V, "cannot_tell") for k in keys): raise ValueError(f"{u}: wrong unit or unknown value in {y}")
            out[u] = (*x, final)
    return out
def codes_settled(a):
    """Whether harm, benefit and against_will rest on agreement or on a third reader; else they are the first coder's."""
    return a[2] is not a[0] or all(a[0][k] == a[1][k] for k in ("harm","benefit","against_will"))
def usable(rows, *columns):
    """The units judged in every one of these columns: a value that cannot be told, or was not asked, leaves only its own comparison."""
    return [r for r in rows if not {r[c] for c in columns} & {"cannot_tell","not_applicable"}]
def count(values): c = Counter(values); return {v: c[v] for v in V}
def full_estimate(full, before, after, level):
    """Share of `level` in a whole field under the new rule: its settled share plus the mean change in the sample."""
    return sum(v == level for v in full)/len(full) + np.mean([(a == level)-(b == level) for b, a in zip(before, after, strict=True)])
def boot_full(full, before, after, level, rng):
    """Bootstrap of the same estimate. The field sample is resampled; the rest of the field is resampled apart (the two are drawn from the same list)."""
    f = np.array([v == level for v in full], float); c = np.array([(a == level)-(b == level) for b, a in zip(before, after, strict=True)], float)
    return f[rng.integers(0, len(f), (DRAWS, len(f)))].mean(1) + c[rng.integers(0, len(c), (DRAWS, len(c)))].mean(1)
def boot_change(before, after, level, rng):
    """Bootstrap of the mean change in the share of `level`, over the works of one field's sample."""
    c = np.array([(a == level)-(b == level) for b, a in zip(before, after, strict=True)], float)
    return c[rng.integers(0, len(c), (DRAWS, len(c)))].mean(1)
def interval(x): return tuple(np.percentile(x, (2.5, 97.5)))
def paired(rows, a, b):
    """Of works with both fields: first better, same level, second better, first positive with second negative, the reverse."""
    up = sum(RANK[r[a]] > RANK[r[b]] for r in rows); down = sum(RANK[r[a]] < RANK[r[b]] for r in rows)
    return {"works": len(rows), "medicine_better": up, "same_level": len(rows)-up-down, "genetics_better": down,
        "pos_neg": sum((r[a], r[b]) == ("positive","negative") for r in rows), "neg_pos": sum((r[a], r[b]) == ("negative","positive") for r in rows)}

def main():
    sample = [r for r in table(HERE/"sample.csv") if r["part"] != "pilot"]
    full = {f: {r["imdb_id"]: r["portrayal"] for r in table(HERE/"baseline/field_works.csv") if r["drawn"] == "yes" and r["field"] == f} for f in FIELDS}
    old = {}
    for r in table(HERE/"baseline/within_pairs.csv"):
        if r["pair"] == "medical / genetic": old[f"{r['imdb_id']}-medical"], old[f"{r['imdb_id']}-genetic"] = r["first"], r["second"]
    A, B = read_answers("main", "a"), read_answers("main", "b"); units = []
    for r in sample:
        u = r["unit"]; a = A[u]; b = B.get(u)
        units.append({"unit": u, "title": r["title"], "part": r["part"], "field": r["field"], "relevance": r["relevance"], "trial": r["trial"], "acts_shared": r["acts_shared"], "settled": full[r["field"]][r["imdb_id"]] if r["part"] == "field" else old[u],
            "common": a[2]["value"], "lenient": a[2]["without_unblamed_harm"], "coder1": a[0]["value"], "coder2": a[1]["value"], "coder1_lenient": a[0]["without_unblamed_harm"], "coder2_lenient": a[1]["without_unblamed_harm"],
            "original_again": b[2]["value"] if b else "not_applicable", "harm": a[2]["harm"], "benefit": a[2]["benefit"], "against_will": a[2]["against_will"], "codes_settled": "yes" if codes_settled(a) else "no", "reason": a[2]["reason"]})
    print("CANNOT TELL, left out of the comparisons that use that column:", [(x["unit"], k) for x in units for k in ("common","lenient","original_again","coder1","coder2") if x[k] == "cannot_tell"])
    assert len(units) == 120
    write("units.csv", units)
    field = {f: [x for x in units if x["part"] == "field" and x["field"] == f] for f in FIELDS}; rng = np.random.default_rng(SEED)

    print("\n1. TRANSITIONS (settled > new), field samples"); trans = []
    for f, X in field.items():
        for new in ("common","lenient","original_again"):
            Y = usable(X, new); c = Counter((x["settled"], x[new]) for x in Y)
            trans += [{"field": f, "rule": new, "settled": a, "new": b, "works": n} for (a, b), n in sorted(c.items())]
            print(f"{f:17}{new:15} n={len(Y)} settled {list(count(x['settled'] for x in Y).values())} new {list(count(x[new] for x in Y).values())} same {sum(x['settled'] == x[new] for x in Y)}", {f'{a}>{b}': n for (a, b), n in c.items() if a != b})
    write("transitions.csv", trans)

    print("\n2. FULL-FIELD ESTIMATES: % and distance from genetics"); est = []
    for level in ("negative","positive"):
        for new in ("settled","common","lenient"):
            e, bs = {}, {}
            for f in FIELDS:
                X = usable(field[f], new); s, n, F = [x["settled"] for x in X], [x[new] for x in X], list(full[f].values()); e[f] = full_estimate(F, s, n, level); bs[f] = boot_full(F, s, n, level, rng)
            for f in FIELDS:
                lo, hi = interval(bs[f]); row = {"level": level, "rule": new, "field": f, "sample": len(usable(field[f], new)), "works_changed": sum((x["settled"] == level) != (x[new] == level) for x in usable(field[f], new)), "percent": f"{100*e[f]:.0f}", "low": f"{100*lo:.0f}", "high": f"{100*hi:.0f}"}
                g = bs["genetics"]-bs[f]; glo, ghi = interval(g); row |= {"genetics_minus_field": f"{100*(e['genetics']-e[f]):.0f}", "gap_low": f"{100*glo:.0f}", "gap_high": f"{100*ghi:.0f}"}
                est.append(row); print(row)
    write("estimates.csv", est)

    print("\n2b. CHANGE in points (new minus settled) and change in the distance genetics minus field"); change = []
    for level in ("negative","positive"):
        for new in ("common","lenient"):
            m, bs = {}, {}
            for f in FIELDS:
                X = usable(field[f], new); s, n = [x["settled"] for x in X], [x[new] for x in X]; bs[f] = boot_change(s, n, level, rng); m[f] = sum((a == level)-(b == level) for b, a in zip(s, n, strict=True))/len(X)
            for f in FIELDS:
                X = usable(field[f], new); lo, hi = interval(bs[f]); glo, ghi = interval(bs["genetics"]-bs[f])
                change.append({"level": level, "rule": new, "field": f, "works": len(X), "became": sum(x["settled"] != level == x[new] for x in X), "stopped_being": sum(x["settled"] == level != x[new] for x in X), "change": f"{100*m[f]:.1f}", "low": f"{100*lo:.0f}", "high": f"{100*hi:.0f}",
                    "distance_change": f"{100*(m['genetics']-m[f]):.1f}", "distance_low": f"{100*glo:.0f}", "distance_high": f"{100*ghi:.0f}"}); print(change[-1])
    write("changes.csv", change)

    print("\n3. RULE OR CODER? the 40 units judged under both sheets again"); noise = []
    for f in (*FIELDS, "all"):
        X = [x for x in usable(units, "original_again", "common", "lenient") if f in (x["field"], "all")]
        row = {"field": f, "units": len(X), **{f"{k}_negative": sum(x[k] == "negative" for x in X) for k in ("settled","original_again","common","lenient")}, **{f"{k}_positive": sum(x[k] == "positive" for x in X) for k in ("settled","original_again","common","lenient")},
            "settled_equals_original_again": sum(x["settled"] == x["original_again"] for x in X), "original_again_equals_common": sum(x["original_again"] == x["common"] for x in X), "settled_equals_common": sum(x["settled"] == x["common"] for x in X)}
        noise.append(row); print(row)
    write("rule_or_coder.csv", noise)

    print("\n4. PAIRS, medicine against genetics"); P, two, cross = {}, [], []
    for x in units:
        if x["part"] == "pair": P.setdefault(x["unit"].split("-")[0], {})[x["unit"].split("-")[1]] = x
    assert len(P) == 20 and all(len(p) == 2 for p in P.values())
    for name, keep in (("all", lambda p: True), ("no shared acts", lambda p: p["medical"]["acts_shared"] == "0"), ("shared acts", lambda p: p["medical"]["acts_shared"] != "0")):
        for new in ("settled","common","lenient","coder1","coder2"):
            R = [{"m": p["medical"][new], "g": p["genetic"][new]} for p in P.values() if keep(p) and "cannot_tell" not in (p["medical"][new], p["genetic"][new])]
            row = {"works_kept": name, "rule": new, **paired(R, "m", "g")}; two.append(row); print(row)
            if name == "all" and new in ("settled","common","lenient"):
                for a in V: cross.append({"rule": new, "medicine": a, **{f"genetics_{b}": sum((r["m"], r["g"]) == (a, b) for r in R) for b in V}}); print("     ", cross[-1])
    write("pairs.csv", two); write("pairs_crosstab.csv", cross)
    for i, p in P.items(): print("  ", i, p["medical"]["title"], "| medicine", p["medical"]["settled"], ">", p["medical"]["common"], "| genetics", p["genetic"]["settled"], ">", p["genetic"]["common"])

    print("\n5. SENSITIVITY: change in points negative (new minus settled) in the field samples"); sens = []
    for name, keep, col in (("settled third reading", lambda x: True, "common"), ("first coders alone", lambda x: True, "coder1"), ("second coders alone", lambda x: True, "coder2"), ("without works coded in a trial", lambda x: x["trial"] != "coded_in_trial", "common"),
            ("central works", lambda x: x["relevance"] == "central", "common"), ("relevant works", lambda x: x["relevance"] == "relevant", "common"), ("prominence not checked", lambda x: x["relevance"] == "not_checked", "common"), ("lenient, first coders", lambda x: True, "coder1_lenient"), ("lenient, second coders", lambda x: True, "coder2_lenient")):
        for f in FIELDS:
            X = [x for x in field[f] if keep(x) and x[col] != "cannot_tell"]
            if not X: continue
            s, n = sum(x["settled"] == "negative" for x in X), sum(x[col] == "negative" for x in X)
            sens.append({"check": name, "field": f, "works": len(X), "settled_negative": s, "new_negative": n}); print(sens[-1])
    write("sensitivity.csv", sens)
    print("\nHarm, benefit, against will: counts"); codes = []
    for part, names in (("field", FIELDS), ("pair", ("medical","genetic"))):
        for f in names:
            X = [x for x in units if x["part"] == part and x["field"] == f]
            for k in ("harm","benefit","against_will"): codes += [{"part": part, "field": f, "code": k, "answer": v, "units": n, "units_with_any_unsettled_code": sum(x["codes_settled"] == "no" for x in X)} for v, n in sorted(Counter(x[k] for x in X).items())]
    write("codes.csv", codes); [print(*r.values()) for r in codes]
if __name__ == "__main__": main()
