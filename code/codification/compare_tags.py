"""Compare the hand-coded tags of the four coders of a round, and calibrate the derived tags.

Usage: uv run compare_tags.py <round_dir> [--derived DIR] [--tag-list tag_list.json] [--out DIR]

Reads `<round_dir>/<coder>/<imdb_id>.tags.json` for coders A1, A2 (sheet A) and B1, B2 (sheet B).
1. Validates each file against `coder_format.md` (valid JSON; keys imdb_id, tags, evidence,
   doubts; imdb_id = file name; every tag of `hand_coded_in_trial` exactly once, "yes" or "no",
   no other tag; one non-empty evidence line per "yes" tag and none for a "no"; doubts a list of
   strings; no null). Errors are reported, never fatal: a tag value that is "yes" or "no" is used
   even when the file has other errors; a file that does not parse is left out.
2. Per tag, Krippendorff's alpha (nominal, yes/no) and percent agreement, with works as units:
   within A (A1 x A2), within B (B1 x B2), and across (every A x B pair of a work, weighted
   1/(number of pairs) so that each work counts once); the number of "yes" per coder. A tag is
   flagged `few_yes` when fewer than 3 works have a "yes" from any coder: alpha then rests on one
   or two works and means little (it is undefined when nobody says "yes"). Pooled alpha over all
   (work, tag) cells.
3. Calibration: for each derived tag (tag_list `obtained` derived_*) that the coders also code by
   hand, the agreement of the derived value (`--derived`, default `derived/`) with each coder's
   value, and with the majority of the four (a 2-2 tie is left out and counted).
Writes `comparison.json` and `comparison.md` in `--out` (default: the round dir).

Alpha is implemented here (no package), as in `trials/judgements/compare_judgements.py`:
coincidence matrix from pairable values, alpha = 1 - (n - 1) * sum(o_ck d_ck) / sum(n_c n_k d_ck),
nominal d = [c != k]; `undefined` when fewer than two pairable values or no expected disagreement.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TAG_LIST = ROOT / "docs/agent_docs/sheets/B/tag_list.json"
DERIVED_DIR = ROOT / "runs/codification/trials/tags/derived"
TEAMS = {"A": ["A1", "A2"], "B": ["B1", "B2"]}
CODERS = TEAMS["A"] + TEAMS["B"]
YN = ("yes", "no")
FEW_YES_WORKS = 3
TOP_KEYS = ("imdb_id", "tags", "evidence", "doubts")


# ---------------------------------------------------------------------------------------- alpha

def alpha(units):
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
    values = sorted({c for c, _ in o})
    nc = {c: sum(o[(c, k)] for k in values) for c in values}
    n = sum(nc.values())
    do = sum(o[(c, k)] for c in values for k in values if c != k)
    de = sum(nc[c] * nc[k] for c in values for k in values if c != k)
    if n < 2 or de == 0:
        return "undefined", round(pct, 3), len(units)
    return round(1 - (n - 1) * do / de, 3), round(pct, 3), len(units)


def pairs_for(vals, ca, cb=None):
    if cb is None:
        v = [vals[c] for c in ca if c in vals]
        return list(combinations(v, 2))
    return [(vals[a], vals[b]) for a in ca if a in vals for b in cb if b in vals]


def three_ways(by_unit):
    """by_unit: {unit: {coder: value}} -> within_A, within_B, across."""
    out = {}
    for name, (ca, cb) in {"within_A": (TEAMS["A"], None), "within_B": (TEAMS["B"], None),
                           "across": (TEAMS["A"], TEAMS["B"])}.items():
        a, p, n = alpha([pairs_for(v, ca, cb) for v in by_unit.values()])
        out[name] = {"alpha": a, "pct": p, "n_works": n}
    return out


# ----------------------------------------------------------------------------------- validation

def _no_dup_pairs(pairs):
    d, dups = {}, []
    for k, v in pairs:
        if k in d:
            dups.append(k)
        d[k] = v
    if dups:
        d["__duplicate_keys__"] = dups
    return d


def find_nulls(obj, path="$"):
    if obj is None:
        return [path]
    if isinstance(obj, dict):
        return [p for k, v in obj.items() for p in find_nulls(v, f"{path}.{k}")]
    if isinstance(obj, list):
        return [p for i, v in enumerate(obj) for p in find_nulls(v, f"{path}[{i}]")]
    return []


def validate(path: Path, hand_tags: list[str], all_tags: set[str]):
    """Returns (usable {tag: yes|no}, errors [str]). Never raises."""
    errs = []
    try:
        data = json.loads(path.read_text(), object_pairs_hook=_no_dup_pairs)
    except Exception as exc:
        return {}, [f"not valid JSON: {exc}"]
    if not isinstance(data, dict):
        return {}, ["top level is not an object"]
    for k in data.get("__duplicate_keys__", []):
        errs.append(f"duplicate top-level key '{k}'")
    data.pop("__duplicate_keys__", None)
    for p in find_nulls(data):
        errs.append(f"null at {p}")
    for k in TOP_KEYS:
        if k not in data:
            errs.append(f"missing key '{k}'")
    for k in data:
        if k not in TOP_KEYS:
            errs.append(f"unexpected key '{k}'")
    stem = path.name.removesuffix(".tags.json")
    if data.get("imdb_id") != stem:
        errs.append(f"imdb_id '{data.get('imdb_id')}' does not match file name '{stem}'")
    tags = data.get("tags")
    usable = {}
    if not isinstance(tags, dict):
        errs.append("'tags' is not an object")
        tags = {}
    for k in tags.get("__duplicate_keys__", []) if isinstance(tags.get("__duplicate_keys__"), list) else []:
        errs.append(f"tag '{k}' given more than once")
    tags = {k: v for k, v in tags.items() if k != "__duplicate_keys__"}
    missing = [t for t in hand_tags if t not in tags]
    if len(missing) > 5:
        errs.append(f"{len(missing)} tags missing ({', '.join(missing[:5])}, ...)")
    else:
        errs.extend(f"tag '{t}' missing" for t in missing)
    for t, v in tags.items():
        if t not in hand_tags:
            errs.append(f"tag '{t}' " + ("is not coded by hand" if t in all_tags else "is not in tag_list.json"))
            continue
        if v not in YN:
            errs.append(f"tag '{t}' has value {v!r} (not yes/no)")
            continue
        usable[t] = v
    ev = data.get("evidence")
    if not isinstance(ev, dict):
        errs.append("'evidence' is not an object")
        ev = {}
    ev = {k: v for k, v in ev.items() if k != "__duplicate_keys__"}
    for t, v in usable.items():
        if v == "yes" and not (isinstance(ev.get(t), str) and ev.get(t).strip()):
            errs.append(f"no evidence line for yes tag '{t}'")
    for t, v in ev.items():
        if t in usable and usable[t] == "no":
            errs.append(f"evidence given for no tag '{t}'")
        elif t not in tags:
            errs.append(f"evidence for unknown or uncoded tag '{t}'")
        elif not isinstance(v, str):
            errs.append(f"evidence for '{t}' is not a string")
    doubts = data.get("doubts")
    if not isinstance(doubts, list) or not all(isinstance(x, str) for x in doubts):
        errs.append("'doubts' is not a list of strings")
    return usable, errs


# ---------------------------------------------------------------------------------------- main

def fmt(x):
    return f"{x:.3f}" if isinstance(x, float) else str(x)


def compare(round_dir: Path, derived_dir: Path, tag_list: dict):
    hand = list(tag_list["hand_coded_in_trial"])
    all_tags = set(tag_list["obtained"])
    derived_names = [t for t, how in tag_list["obtained"].items() if how.startswith("derived")]
    calib_tags = [t for t in derived_names if t in hand]

    values = {}            # (work, tag) -> {coder: yes|no}
    validation = {}
    files = {}
    for c in CODERS:
        d = round_dir / c
        files[c] = sorted(d.glob("*.tags.json")) if d.is_dir() else []
        for f in files[c]:
            usable, errs = validate(f, hand, all_tags)
            work = f.name.removesuffix(".tags.json")
            if errs:
                validation[f"{c}/{f.name}"] = errs
            for t, v in usable.items():
                values.setdefault((work, t), {})[c] = v
    works = sorted({w for w, _ in values})

    per_tag = {}
    for t in hand:
        by_work = {w: values.get((w, t), {}) for w in works}
        yes = {c: sum(1 for w in works if by_work[w].get(c) == "yes") for c in CODERS}
        works_yes = sum(1 for w in works if "yes" in by_work[w].values())
        res = three_ways(by_work)
        res.update({"yes": yes, "works_with_yes": works_yes, "few_yes": works_yes < FEW_YES_WORKS,
                    "group": tag_list["group_of"].get(t, ""), "obtained": tag_list["obtained"].get(t, "")})
        per_tag[t] = res
    pooled = three_ways({(w, t): values.get((w, t), {}) for w in works for t in hand})
    pooled_not_few = three_ways({(w, t): values.get((w, t), {}) for w in works for t in hand
                                 if not per_tag[t]["few_yes"]})

    disagreements = []
    for w in works:
        for t in hand:
            v = values.get((w, t), {})
            if len(set(v.values())) > 1:
                disagreements.append({"work": w, "tag": t, **{c: v.get(c, "-") for c in CODERS}})

    # calibration
    derived = {}
    for w in works:
        p = derived_dir / f"{w}.tags.json"
        if p.exists():
            try:
                derived[w] = json.loads(p.read_text())
            except Exception as exc:
                validation[f"derived/{p.name}"] = [f"not valid JSON: {exc}"]
    calibration = {}
    calib_cells = []
    for t in calib_tags:
        row = {"coders": {}, "majority": {}}
        for c in CODERS:
            n = agree = dy_cn = dn_cy = 0
            for w in works:
                dv = derived.get(w, {}).get("tags", {}).get(t)
                cv = values.get((w, t), {}).get(c)
                if dv in YN and cv in YN:
                    n += 1
                    agree += dv == cv
                    dy_cn += dv == "yes" and cv == "no"
                    dn_cy += dv == "no" and cv == "yes"
            row["coders"][c] = {"n": n, "pct": round(agree / n, 3) if n else "undefined",
                                "derived_yes_coder_no": dy_cn, "derived_no_coder_yes": dn_cy}
        n = agree = ties = dyes = myes = 0
        units = []
        for w in works:
            dv = derived.get(w, {}).get("tags", {}).get(t)
            cv = values.get((w, t), {})
            if dv not in YN or not cv:
                continue
            cnt = Counter(cv.values())
            if cnt["yes"] == cnt["no"]:
                ties += 1
                maj = "tie"
            else:
                maj = "yes" if cnt["yes"] > cnt["no"] else "no"
                n += 1
                agree += maj == dv
                units.append([(dv, maj)])
            dyes += dv == "yes"
            myes += maj == "yes"
            if maj != dv:
                calib_cells.append({"work": w, "tag": t, "derived": dv, "majority": maj,
                                    **{c: cv.get(c, "-") for c in CODERS},
                                    "basis": derived[w].get("basis", {}).get(t, "")})
        a, _, _ = alpha(units)
        row["majority"] = {"n": n, "pct": round(agree / n, 3) if n else "undefined", "ties": ties,
                           "alpha": a, "derived_yes": dyes, "majority_yes": myes}
        calibration[t] = row

    return {
        "round_dir": str(round_dir),
        "files": {c: len(files[c]) for c in CODERS},
        "works": works,
        "validation_errors": validation,
        "per_tag": per_tag,
        "pooled": pooled,
        "pooled_without_few_yes": pooled_not_few,
        "few_yes_rule": f"fewer than {FEW_YES_WORKS} works with a yes from any coder",
        "disagreements": disagreements,
        "calibration": calibration,
        "calibration_disagreements": calib_cells,
        "derived_missing": [w for w in works if w not in derived],
    }


def to_md(r: dict) -> str:
    L = [f"# Tags comparison: {r['round_dir']}", ""]
    L.append("Files: " + ", ".join(f"{c} {n}" for c, n in r["files"].items()) + f"; works: {len(r['works'])}.")
    L.append("")
    L.append("## Validation")
    L.append("")
    if r["validation_errors"]:
        for f, errs in sorted(r["validation_errors"].items()):
            L.append(f"- `{f}`: " + "; ".join(errs))
    else:
        L.append("No errors.")
    L.append("")
    L.append("## Pooled alpha (all tags, cells = work x tag)")
    L.append("")
    L.append("| | within A | within B | across |")
    L.append("|---|---|---|---|")
    for name, key in (("all tags", "pooled"), ("without few-yes tags", "pooled_without_few_yes")):
        p = r[key]
        L.append(f"| {name} | " + " | ".join(f"{fmt(p[g]['alpha'])} ({fmt(p[g]['pct'])})"
                                             for g in ("within_A", "within_B", "across")) + " |")
    L.append("")
    L.append(f"Alpha (percent agreement). Few-yes: {r['few_yes_rule']}.")
    groups = []
    for t, v in r["per_tag"].items():
        if v["group"] not in groups:
            groups.append(v["group"])
    for g in groups:
        L.append("")
        L.append(f"## Per tag: {g}")
        L.append("")
        L.append("| tag | how | within A | within B | across | yes A1/A2/B1/B2 | works with yes | flag |")
        L.append("|---|---|---|---|---|---|---|---|")
        for t, v in r["per_tag"].items():
            if v["group"] != g:
                continue
            cells = [f"{fmt(v[k]['alpha'])} ({fmt(v[k]['pct'])})" for k in ("within_A", "within_B", "across")]
            yes = "/".join(str(v["yes"][c]) for c in CODERS)
            how = "derived" if v["obtained"].startswith("derived") else "coded"
            L.append(f"| {t} | {how} | " + " | ".join(cells) + f" | {yes} | {v['works_with_yes']} | "
                     + ("few yes" if v["few_yes"] else "") + " |")
    L.append("")
    L.append("## Calibration of the derived tags")
    L.append("")
    if r["derived_missing"]:
        L.append("Works without a derived file: " + ", ".join(r["derived_missing"]))
        L.append("")
    L.append("| tag | derived yes | majority yes | vs majority (pct, alpha, ties) | A1 | A2 | B1 | B2 |")
    L.append("|---|---|---|---|---|---|---|---|")
    for t, v in r["calibration"].items():
        m = v["majority"]
        cs = []
        for c in CODERS:
            x = v["coders"][c]
            cs.append(f"{fmt(x['pct'])} (+{x['derived_yes_coder_no']}/-{x['derived_no_coder_yes']})")
        L.append(f"| {t} | {m['derived_yes']} | {m['majority_yes']} | {fmt(m['pct'])}, {fmt(m['alpha'])}, "
                 f"{m['ties']} | " + " | ".join(cs) + " |")
    L.append("")
    L.append("Per coder: percent agreement with the derived value (+derived yes where the coder says no / "
             "-derived no where the coder says yes).")
    L.append("")
    L.append("### Derived value against the majority (disagreements and ties)")
    L.append("")
    if r["calibration_disagreements"]:
        L.append("| work | tag | derived | majority | A1 | A2 | B1 | B2 | basis |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for d in r["calibration_disagreements"]:
            basis = d["basis"].replace("|", "/")
            basis = basis if len(basis) <= 160 else basis[:157] + "..."
            L.append(f"| {d['work']} | {d['tag']} | {d['derived']} | {d['majority']} | "
                     + " | ".join(d[c] for c in CODERS) + f" | {basis} |")
    else:
        L.append("None.")
    L.append("")
    L.append("## Disagreeing cells (coders not unanimous)")
    L.append("")
    if r["disagreements"]:
        L.append("| work | tag | A1 | A2 | B1 | B2 |")
        L.append("|---|---|---|---|---|---|")
        for d in r["disagreements"]:
            L.append(f"| {d['work']} | {d['tag']} | " + " | ".join(d[c] for c in CODERS) + " |")
    else:
        L.append("None.")
    L.append("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("round_dir")
    ap.add_argument("--derived", default=str(DERIVED_DIR))
    ap.add_argument("--tag-list", default=str(TAG_LIST))
    ap.add_argument("--out", default=None, help="where to write comparison.json/.md (default: round_dir)")
    args = ap.parse_args(argv)
    round_dir = Path(args.round_dir)
    tag_list = json.loads(Path(args.tag_list).read_text())
    r = compare(round_dir, Path(args.derived), tag_list)
    out = Path(args.out) if args.out else round_dir
    out.mkdir(parents=True, exist_ok=True)
    (out / "comparison.json").write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n")
    (out / "comparison.md").write_text(to_md(r))
    p = r["pooled"]
    print(f"works {len(r['works'])}; files " + ", ".join(f"{c} {n}" for c, n in r["files"].items()))
    print(f"validation: {len(r['validation_errors'])} files with errors")
    print("pooled alpha: " + ", ".join(f"{g} {fmt(p[g]['alpha'])}" for g in ("within_A", "within_B", "across")))
    print(f"wrote {out / 'comparison.json'} and comparison.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
