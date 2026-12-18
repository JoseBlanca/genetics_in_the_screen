"""Compare the judgements of the four coders of a round (A1, A2 on sheet A; B1, B2 on sheet B).

Usage: uv run compare_judgements.py <round_dir> --works works.json --round N [--scope scope.json]

Reads `<round_dir>/<coder>/<id>.judgements.json`, derives the script values in memory with
derive_A / derive_B (the same code that writes `<id>.derived.json`), and computes Krippendorff's
alpha with raw percent agreement next to it:
- within each sheet (A1 x A2, B1 x B2), and
- across sheets, pooling each team: for every item, every A x B coder pair that has a value is
  one pair, weighted 1/(number of such pairs) so that each item counts once.
Measures: element judgements (keyed by work, unit, element kind, ref, over elements both coders
judged) with informativeness; directions (ordinal on -1/0/1, and nominal); fates; work-level
values (overall_portrayal, science_valence, what_makes_us, identity_stance, intervention_outcome,
analyst_reading of the whole entry) and scientist_ethics per scientist; portrayal against
analyst_reading per coder; the spread of values. `flagged` values are left out of alpha and
counted. Writes `comparison.json` and `comparison.md` in the round dir.

Alpha is implemented here (no package): coincidence matrix from pairable values,
alpha = 1 - (n - 1) * sum(o_ck d_ck) / sum(n_c n_k d_ck); nominal d = [c != k]; ordinal d as
Krippendorff (2011). Undefined (`undefined`) when fewer than two pairable values or no expected
disagreement.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, next(str(p / "code/codification") for p in Path(__file__).resolve().parents if (p / "code/codification").is_dir()))
import derive_A  # noqa: E402
import derive_portrayal as derive_B  # noqa: E402
import derive_common as C  # noqa: E402

NA = C.NA
TEAMS = {"A": ["A1", "A2"], "B": ["B1", "B2"]}
SHEET_OF = {c: s for s, cs in TEAMS.items() for c in cs}
MODULE = {"A": derive_A, "B": derive_B}
MISSING = {"flagged", "not_stated", None}
WORK_FIELDS = ["overall_portrayal", "science_valence", "what_makes_us", "identity_stance",
               "intervention_outcome", "analyst_reading", "count_check"]
ORDERS = {"direction": [-1, 0, 1]}


# ---------------------------------------------------------------------------------------- alpha

def alpha(units, metric="nominal", order=None):
    """`units`: list of lists of (v1, v2) pairs; each unit's pairs are weighted to total 1.
    Returns (alpha or 'undefined', percent agreement or 'undefined', n_units)."""
    units = [u for u in units if u]
    if not units:
        return "undefined", "undefined", 0
    o = Counter()
    agree = 0.0
    for pairs in units:
        w = 1.0 / len(pairs)
        for a, b in pairs:
            o[(a, b)] += w
            o[(b, a)] += w
            agree += w * (a == b)
    pct = agree / len(units)
    values = sorted({c for c, _ in o}, key=lambda v: (order.index(v) if order and v in order else str(v)))
    nc = {c: sum(o[(c, k)] for k in values) for c in values}
    n = sum(nc.values())

    def delta(c, k):
        if c == k:
            return 0.0
        if metric == "nominal":
            return 1.0
        i, j = sorted((values.index(c), values.index(k)))
        s = sum(nc[values[g]] for g in range(i, j + 1)) - (nc[c] + nc[k]) / 2
        return s * s

    do = sum(o[(c, k)] * delta(c, k) for c in values for k in values)
    de = sum(nc[c] * nc[k] * delta(c, k) for c in values for k in values)
    if n < 2 or de == 0:
        return "undefined", round(pct, 3), len(units)
    return round(1 - (n - 1) * do / de, 3), round(pct, 3), len(units)


def pairs_for(item_values, coders_a, coders_b=None):
    """Pairs for one item: within one team (coders_b None) or across teams."""
    if coders_b is None:
        vals = [item_values[c] for c in coders_a if c in item_values]
        return list(combinations(vals, 2))
    return [(item_values[a], item_values[b]) for a in coders_a if a in item_values
            for b in coders_b if b in item_values]


def agreement(values_by_coder, metric="nominal", order=None):
    """values_by_coder: {coder: {item: value}}. Returns within A, within B, across."""
    items = set()
    for d in values_by_coder.values():
        items.update(d)
    by_item = {i: {c: values_by_coder[c][i] for c in values_by_coder
                   if i in values_by_coder[c] and values_by_coder[c][i] not in MISSING} for i in items}
    out = {}
    for name, (ca, cb) in {"within_A": (TEAMS["A"], None), "within_B": (TEAMS["B"], None),
                           "across": (TEAMS["A"], TEAMS["B"])}.items():
        units = [pairs_for(v, ca, cb) for v in by_item.values()]
        a, p, n = alpha(units, metric, order)
        out[name] = {"alpha": a, "pct": p, "n_items": n}
    flagged = {c: sum(1 for v in d.values() if v in MISSING) for c, d in values_by_coder.items()}
    if any(flagged.values()):
        out["left_out_flagged"] = flagged
    return out


# ---------------------------------------------------------------------------------------- loading

def load_round(round_dir, work_ids, works, scope):
    data = {}
    for coder, sheet in SHEET_OF.items():
        folder = Path(round_dir) / coder
        data[coder] = {}
        for wid in work_ids:
            path = folder / f"{wid}.judgements.json"
            if not path.exists():
                continue
            rec = {"errors": [], "warnings": []}
            try:
                j = C.load_json(path)
                facts, conflicts = C.work_inputs(wid, works)
                groups = None if scope is None else scope.get(wid)
                derived, rep = MODULE[sheet].derive(j, wid, facts, conflicts, groups)
                rec.update(judgements=j, derived=derived, errors=rep.errors, warnings=rep.warnings)
            except Exception as exc:
                rec["errors"].append(f"{exc.__class__.__name__}: {exc}")
            data[coder][wid] = rec
    return data


def element_values(rec, sheet):
    """{(unit, element, ref): (value, direction or None)} for one coder's file."""
    j = rec.get("judgements", {})
    out = {}
    dirs = {}
    if sheet == "B":
        for d in C.as_list(j.get("directions")):
            if isinstance(d, dict) and d.get("direction") in (1, 0, -1):
                dirs[(d.get("unit", NA), d.get("element"), C.norm_ref(d.get("element"), d.get("ref")))] = d["direction"]
    for x in C.as_list(j.get("judgements")):
        if not isinstance(x, dict) or x.get("element") not in C.ELEMENTS:
            continue
        key = (x.get("unit", NA), x["element"], C.norm_ref(x["element"], x.get("ref")))
        if key in out:
            continue
        if sheet == "A":
            d = {"+1": 1, "-1": -1, "0": 0}.get(x.get("direction"))
        else:
            d = dirs.get(key)
        out[key] = (x.get("value"), d)
    return out


def work_level(rec):
    """{field: value} and {(unit, participant): scientist_ethics} for one coder's file."""
    d = rec.get("derived")
    j = rec.get("judgements", {})
    vals = {}
    if d:
        for f in ("overall_portrayal", "science_valence", "what_makes_us", "identity_stance", "count_check"):
            vals[f] = d.get(f)
    io = j.get("intervention_outcome")
    vals["intervention_outcome"] = io.get("value") if isinstance(io, dict) else None
    reading = None
    for r in C.as_list(j.get("portrayal", j.get("analyst_reading"))):
        if isinstance(r, dict) and r.get("unit", NA) == NA:
            reading = r.get("value")
    vals["analyst_reading"] = reading
    ethics = {}
    if d:
        rows = [(r.get("unit", NA), r) for r in d.get("scientist_ethics", [])]
        for bu in d.get("by_unit", []):
            rows += [(bu["unit"], r) for r in bu.get("scientist_ethics", [])]
        for unit, r in rows:
            ethics[(unit, r.get("participant"))] = r.get("value")
    return vals, ethics


# ---------------------------------------------------------------------------------------- compare

def compare(data, work_ids):
    res = {}
    coders = list(SHEET_OF)
    el = {c: {} for c in coders}
    di = {c: {} for c in coders}
    fe = {c: {} for c in coders}
    fj = {c: {} for c in coders}
    wl = {f: {c: {} for c in coders} for f in WORK_FIELDS}
    se = {c: {} for c in coders}
    for c in coders:
        for wid, rec in data[c].items():
            for (unit, kind, ref), (v, d) in element_values(rec, SHEET_OF[c]).items():
                el[c][(wid, unit, kind, ref)] = v
                if d is not None:
                    di[c][(wid, unit, kind, ref)] = d
            for f in C.as_list(rec.get("judgements", {}).get("fates")):
                if isinstance(f, dict):
                    k = (wid, f.get("unit", NA), f.get("participant"))
                    fe[c].setdefault(k, f.get("fate_earned"))
                    fj[c].setdefault(k, f.get("fate_just"))
            vals, ethics = work_level(rec)
            for f in WORK_FIELDS:
                wl[f][c][wid] = vals.get(f)
            for (unit, pid), v in ethics.items():
                se[c][(wid, unit, pid)] = v
    res["element_judgement"] = agreement(el)
    res["direction_ordinal"] = agreement(di, "ordinal", ORDERS["direction"])
    res["direction_nominal"] = agreement(di)
    res["fate_earned"] = agreement(fe)
    res["fate_just"] = agreement(fj)
    for f in WORK_FIELDS:
        res[f] = agreement(wl[f])
    res["scientist_ethics"] = agreement(se)

    # informativeness: elements judged per coder and overlaps
    info = {"judged": {c: len(el[c]) for c in coders},
            "judged_per_work": {wid: {c: sum(1 for k in el[c] if k[0] == wid) for c in coders if wid in data[c]}
                                for wid in work_ids},
            "pairs": {}}
    for a, b in combinations(coders, 2):
        works_both = set(data[a]) & set(data[b])
        ka = {k for k in el[a] if k[0] in works_both}
        kb = {k for k in el[b] if k[0] in works_both}
        union = ka | kb
        info["pairs"][f"{a}-{b}"] = {"works": len(works_both), "a": len(ka), "b": len(kb), "both": len(ka & kb),
                                     "union": len(union),
                                     "jaccard": round(len(ka & kb) / len(union), 3) if union else "undefined"}
    res["informativeness"] = info

    # portrayal against analyst reading, per coder
    pr = {}
    for c in coders:
        # the count (tier formula) against the coder's judgement; files before the judgement used
        # the formula's value as the portrayal and held the judgement as analyst_reading
        def pair(w):
            d = data[c][w].get("derived") or {}
            if "count_check" in d:
                return (w, d.get("count_check"), wl["overall_portrayal"][c].get(w))
            return (w, wl["overall_portrayal"][c].get(w), wl["analyst_reading"][c].get(w))
        rows = [pair(w) for w in data[c]]
        rows = [r for r in rows if r[1] not in MISSING and r[2] not in MISSING]
        same = sum(1 for _, p, r in rows if p == r)
        units = []
        for w in data[c]:
            d = data[c][w].get("derived") or {}
            for bu in d.get("by_unit", []):
                if "count_check" in bu:
                    units.append((w, bu["unit"], bu["count_check"], bu["overall_portrayal"]))
                elif bu.get("analyst_reading") not in MISSING:
                    units.append((w, bu["unit"], bu["overall_portrayal"], bu["analyst_reading"]))
        usame = sum(1 for *_, p, r in units if p == r)
        pr[c] = {"n": len(rows), "agree": same, "share": round(same / len(rows), 3) if rows else "undefined",
                 "differ": [{"work": w, "portrayal": p, "reading": r} for w, p, r in rows if p != r],
                 "units_n": len(units), "units_agree": usame,
                 "units_differ": [{"work": w, "unit": u, "portrayal": p, "reading": r} for w, u, p, r in units if p != r]}
    res["portrayal_vs_reading"] = pr

    # spread
    spread = {}
    for c in coders:
        vals = Counter(el[c].values())
        n = sum(vals.values())
        spread[c] = {"elements": n,
                     "values": dict(vals),
                     "share_contested": round(vals["contested"] / n, 3) if n else "undefined",
                     "share_unmarked": round(vals["unmarked"] / n, 3) if n else "undefined",
                     "portrayal": dict(Counter(v for v in wl["overall_portrayal"][c].values() if v)),
                     "analyst_reading": dict(Counter(v for v in wl["analyst_reading"][c].values() if v)),
                     "intervention_outcome": dict(Counter(v for v in wl["intervention_outcome"][c].values() if v))}
    res["spread"] = spread
    return res, wl, se


# ---------------------------------------------------------------------------------------- report

def fmt(m):
    a, p, n = m["alpha"], m["pct"], m["n_items"]
    a = f"{a:.2f}" if isinstance(a, float) else a
    p = f"{100 * p:.0f}%" if isinstance(p, float) else p
    return f"{a} ({p}, n={n})"


def write_md(path, round_n, work_ids, titles, data, res, wl, se):
    L = [f"# Judgements, round {round_n}: comparison of the coders", ""]
    present = {c: sorted(data[c]) for c in data}
    L.append("Files read: " + "; ".join(f"{c} {len(v)}" for c, v in present.items()) + ".")
    L.append("Alpha (raw percent agreement, number of items). Across sheets: every A x B pair per item, "
             "each item weighted once. `flagged` values left out. With n this small, read the percentages "
             "next to alpha.")
    L.append("")
    L.append("| Measure | within A (A1 x A2) | within B (B1 x B2) | across (A x B) |")
    L.append("|---|---|---|---|")
    names = [("element_judgement", "element judgement (both judged)"),
             ("direction_ordinal", "direction, ordinal"), ("direction_nominal", "direction, nominal"),
             ("fate_earned", "fate_earned"), ("fate_just", "fate_just")] + \
            [(f, f) for f in WORK_FIELDS] + [("scientist_ethics", "scientist_ethics (per scientist)")]
    for k, label in names:
        m = res[k]
        L.append(f"| {label} | {fmt(m['within_A'])} | {fmt(m['within_B'])} | {fmt(m['across'])} |")
    flagged = {k: res[k]["left_out_flagged"] for k, _ in names if "left_out_flagged" in res[k]}
    if flagged:
        L.append("")
        L.append("Values left out as `flagged` or missing: " + "; ".join(
            f"{k}: " + ", ".join(f"{c} {n}" for c, n in v.items() if n) for k, v in flagged.items()) + ".")
    L += ["", "## Informativeness (elements judged)", "",
          "| Pair | works | judged by first | by second | both | union | overlap (Jaccard) |", "|---|---|---|---|---|---|---|"]
    for p, v in res["informativeness"]["pairs"].items():
        L.append(f"| {p} | {v['works']} | {v['a']} | {v['b']} | {v['both']} | {v['union']} | {v['jaccard']} |")
    L += ["", "## The count against the judgement", "",
          "The tier count (first) against the coder's portrayal judgement (second); in rounds before the judgement, the formula's portrayal against `analyst_reading`. Whole entries; units of series counted apart.", "",
          "| Coder | works | agree | share | differing | units | units agree | units differing |",
          "|---|---|---|---|---|---|---|---|"]
    for c, v in res["portrayal_vs_reading"].items():
        diff = "; ".join(f"{d['work']} {d['portrayal']}≠{d['reading']}" for d in v["differ"])
        udiff = "; ".join(f"{d['work']} [{d['unit']}] {d['portrayal']}≠{d['reading']}" for d in v["units_differ"])
        L.append(f"| {c} | {v['n']} | {v['agree']} | {v['share']} | {diff} | {v['units_n']} | {v['units_agree']} | {udiff} |")
    L += ["", "## Spread", "", "| Coder | elements | contested | unmarked | values | portrayal | analyst_reading | intervention_outcome |",
          "|---|---|---|---|---|---|---|---|"]
    for c, v in res["spread"].items():
        L.append(f"| {c} | {v['elements']} | {v['share_contested']} | {v['share_unmarked']} | "
                 f"{', '.join(f'{k} {n}' for k, n in sorted(v['values'].items()))} | "
                 f"{', '.join(f'{k} {n}' for k, n in sorted(v['portrayal'].items()))} | "
                 f"{', '.join(f'{k} {n}' for k, n in sorted(v['analyst_reading'].items()))} | "
                 f"{', '.join(f'{k} {n}' for k, n in sorted(v['intervention_outcome'].items()))} |")
    L += ["", "## Per work", "", "A row marked **≠** has disagreement among the coders who coded the work.", ""]
    coders = list(SHEET_OF)
    for wid in work_ids:
        if not any(wid in data[c] for c in coders):
            continue
        L.append(f"### {wid} {titles.get(wid, '')}")
        L.append("")
        L.append("| | " + " | ".join(coders) + " |")
        L.append("|---|" + "---|" * len(coders))
        rows = []
        for f in WORK_FIELDS:
            rows.append((f, [wl[f][c].get(wid, "") if wid in data[c] else "" for c in coders]))
        scis = sorted({(u, p) for c in coders for (w, u, p) in se[c] if w == wid})
        for u, p in scis:
            label = f"ethics {p}" + ("" if u == NA else f" [{u}]")
            rows.append((label, [se[c].get((wid, u, p), "") if wid in data[c] else "" for c in coders]))
        units = []
        for c in coders:
            d = data[c].get(wid, {}).get("derived") or {}
            for bu in d.get("by_unit", []):
                if bu["unit"] not in units:
                    units.append(bu["unit"])
        for u in units:
            for label, key in (("portrayal", "overall_portrayal"), ("reading", "analyst_reading")):
                vals = []
                for c in coders:
                    d = data[c].get(wid, {}).get("derived") or {}
                    bu = next((b for b in d.get("by_unit", []) if b["unit"] == u), None)
                    vals.append(bu.get(key, "") if bu else "")
                rows.append((f"{label} [{u}]", vals))
        rows.append(("elements judged", [str(res["informativeness"]["judged_per_work"][wid].get(c, "")) for c in coders]))
        rows.append(("format errors", [str(len(data[c][wid]["errors"])) if wid in data[c] else "" for c in coders]))
        for label, vals in rows:
            vals = ["—" if v is None else v for v in vals]
            present_vals = {v for v in vals if v not in ("", "—")}
            mark = " **≠**" if label not in ("elements judged", "format errors") and len(present_vals) > 1 else ""
            L.append(f"| {label}{mark} | " + " | ".join(str(v) for v in vals) + " |")
        L.append("")
    errs = [(c, w, e) for c in coders for w, r in data[c].items() for e in r["errors"]]
    L += ["## Format errors", ""]
    if errs:
        for c, w, e in errs:
            L.append(f"- {c} {w}: {e}")
    else:
        L.append("None.")
    L.append("")
    path.write_text("\n".join(L), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("round_dir")
    ap.add_argument("--works", default=str(C.WORKS_JSON))
    ap.add_argument("--round", type=int, required=True)
    ap.add_argument("--scope", default=None)
    args = ap.parse_args(argv)
    works = C.load_json(args.works)
    work_ids = C.round_works(works, args.round)
    titles = {w: works["works"].get(w, {}).get("title", "") for w in work_ids}
    scope = C.load_scope(args.scope)
    data = load_round(args.round_dir, work_ids, works, scope)
    res, wl, se = compare(data, work_ids)
    out = {"round": args.round, "works": work_ids,
           "files": {c: sorted(data[c]) for c in data},
           "format_errors": {c: {w: r["errors"] for w, r in data[c].items() if r["errors"]} for c in data},
           "measures": res,
           "work_values": {f: {c: wl[f][c] for c in wl[f]} for f in WORK_FIELDS},
           "scientist_ethics": {c: {"|".join(map(str, k)): v for k, v in se[c].items()} for c in se}}
    rd = Path(args.round_dir)
    with open(rd / "comparison.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=str)
        fh.write("\n")
    write_md(rd / "comparison.md", args.round, work_ids, titles, data, res, wl, se)
    print(f"wrote {rd / 'comparison.json'} and {rd / 'comparison.md'}")
    for k in ["element_judgement", "direction_ordinal", "overall_portrayal", "analyst_reading", "intervention_outcome"]:
        m = res[k]
        print(f"  {k}: A {fmt(m['within_A'])} | B {fmt(m['within_B'])} | AxB {fmt(m['across'])}")


if __name__ == "__main__":
    main()
