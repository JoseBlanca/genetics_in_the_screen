"""Validate and compare conflict codings of a trial round (trial_plan.md §2–§3).

Each coder's folder holds <imdb_id>.conflicts.json files in the fixed output core
(sheets/*/conflicts_format.md). Coders are named <team><n> (A1, A2, B1, B2).

    uv run runs/codification/trials/compare_conflicts.py runs/codification/trials/round1 \
        --works runs/codification/trials/round0/works.json --round 1

Writes <round>/comparison.md and <round>/comparison.json, and prints the validation problems.
"""
import argparse
import json
import re
from collections import Counter
from itertools import combinations
from pathlib import Path

CODE = re.compile(r"^(MV-[a-z_ ]+|NV|MT-[A-E][1-4]|WK|AC-G[12]|AC-H1)$")
FAMILY = {"MV": "MV", "NV": "NV", "MT": "MT", "WK": "WK", "AC": "AC"}
ANSWERS = {"pole_1", "pole_2", "compromise", "open", "tragic", "no_ending", "not_applicable"}
CORE = ["code", "conflict", "unit", "centrality", "poles", "violator", "victims", "acts", "answer",
        "borne_out", "mode", "evidence", "other"]


def alpha_nominal(pairs):
    """Krippendorff's alpha, nominal, two coders, a list of (a, b) values."""
    n = 2 * len(pairs)
    if n == 0:
        return None
    o = Counter()
    for a, b in pairs:
        o[(a, b)] += 1
        o[(b, a)] += 1
    marg = Counter()
    for (c, _), cnt in o.items():
        marg[c] += cnt
    d_o = sum(cnt for (c, k), cnt in o.items() if c != k) / n
    d_e = sum(marg[c] * marg[k] for c in marg for k in marg if c != k) / (n * (n - 1))
    if d_e == 0:
        return 1.0 if d_o == 0 else 0.0
    return 1 - d_o / d_e


def family(code):
    return FAMILY[code.split("-")[0]]


def kind(code):
    """MT-D3 → MT-D; MV-welfare → MV; others as they are."""
    if code.startswith("MT-"):
        return code[:4]
    if code.startswith("AC-"):
        return code[:4]
    return family(code)


def validate(path, facts):
    """Problems with one coding file: core fields, codes, answers, references to the facts."""
    probs = []
    try:
        d = json.loads(path.read_text())
    except Exception as e:  # noqa: BLE001
        return [f"{path.name}: not valid JSON ({e})"], None
    orders = {a.get("order") for a in facts.get("actions", []) if isinstance(a, dict)}
    pids = {p.get("id") for p in facts.get("participants", []) if isinstance(p, dict)}
    for k, e in enumerate(d.get("entries", [])):
        where = f"{path.name} entry {k + 1}"
        for f in CORE:
            if f not in e:
                probs.append(f"{where}: missing `{f}`")
        code = e.get("code", "")
        if not CODE.match(str(code)):
            probs.append(f"{where}: unknown code `{code}`")
            continue
        if e.get("answer") not in ANSWERS:
            probs.append(f"{where}: answer `{e.get('answer')}`")
        if family(code) in ("MT", "WK", "AC") and len(e.get("poles", [])) != 2:
            probs.append(f"{where}: {code} needs two poles")
        if json.dumps(e).find("null") >= 0:
            probs.append(f"{where}: null value")
        acts = list(e.get("acts", [])) + [a for p in e.get("poles", []) for a in p.get("acts", [])] \
            + list(e.get("evidence", {}).get("actions", []))
        for a in acts:
            if orders and a not in orders:
                probs.append(f"{where}: action {a} not in the facts")
        ids = list(e.get("violator", [])) + list(e.get("victims", [])) + \
            [b for p in e.get("poles", []) for b in p.get("bearers", [])]
        for b in ids:
            if pids and b not in pids:
                probs.append(f"{where}: participant {b} not in the facts")
    return probs, d


def load_round(rdir, works):
    """{coder: {imdb_id: coding}}, and the validation problems."""
    codings, problems = {}, []
    facts_of = {w["imdb_id"]: w["facts"] for w in works}
    cod = Path(__file__).resolve().parents[3] / "runs" / "archive" / "codification"  # facts paths in works.json are relative to it
    for cdir in sorted(p for p in rdir.iterdir() if p.is_dir() and re.match(r"^[A-Z]\d$", p.name)):
        codings[cdir.name] = {}
        for i, f in facts_of.items():
            path = cdir / f"{i}.conflicts.json"
            if not path.exists():
                problems.append(f"{cdir.name}: {i} missing")
                continue
            facts = json.loads((cod / f).read_text()) if f != "none" else {}
            probs, d = validate(path, facts)
            problems += [f"{cdir.name}: {p}" for p in probs]
            if d is not None:
                codings[cdir.name][i] = d
    return codings, problems


def presence(coding, level):
    out = set()
    for e in coding.get("entries", []):
        c = e.get("code", "")
        if CODE.match(str(c)):
            out.add({"code": c, "kind": kind(c), "family": family(c)}[level])
    return out


def presence_alpha(ca, cb, works, level):
    """α over every (work, label) of the universe: the labels either coder uses in any work."""
    universe = set()
    for i in works:
        universe |= presence(ca.get(i, {}), level) | presence(cb.get(i, {}), level)
    pairs = []
    for i in works:
        sa, sb = presence(ca.get(i, {}), level), presence(cb.get(i, {}), level)
        pairs += [(lab in sa, lab in sb) for lab in sorted(universe)]
    return alpha_nominal(pairs), len(pairs)


def field_alpha(ca, cb, works, field):
    """α on a field of the entries both coders give the same code (first entry of each code)."""
    pairs = []
    for i in works:
        ea = {e["code"]: e for e in reversed(ca.get(i, {}).get("entries", [])) if "code" in e}
        eb = {e["code"]: e for e in reversed(cb.get(i, {}).get("entries", [])) if "code" in e}
        for c in ea.keys() & eb.keys():
            pairs.append((str(ea[c].get(field)), str(eb[c].get(field))))
    return alpha_nominal(pairs), len(pairs)


def informativeness(coding_by_work):
    n_works = max(len(coding_by_work), 1)
    entries = [e for d in coding_by_work.values() for e in d.get("entries", [])]
    fams = Counter(family(e["code"]) for e in entries if CODE.match(str(e.get("code", ""))))
    answers = Counter(e.get("answer") for e in entries)
    vague = sum(answers[a] for a in ("open", "no_ending"))
    tension_like = sum(1 for e in entries if str(e.get("code", "")).startswith(("MT", "WK")))
    return {"entries_per_work": round(len(entries) / n_works, 2), "families": dict(fams),
            "answers": dict(answers),
            "share_open_or_no_ending": round(vague / tension_like, 2) if tension_like else 0.0}


def team_union(codings, team, works):
    out = {}
    for i in works:
        entries = [e for c, cw in codings.items() if c.startswith(team) for e in cw.get(i, {}).get("entries", [])]
        out[i] = {"entries": entries}
    return out


def fmt(x):
    return "–" if x is None else f"{x:.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("round_dir")
    ap.add_argument("--works", required=True)
    ap.add_argument("--round", type=int, required=True)
    a = ap.parse_args()
    rdir = Path(a.round_dir)
    w = json.loads(Path(a.works).read_text())
    works = w["anchors"] + w["rounds"][a.round - 1]
    ids = [x["imdb_id"] for x in works]
    anchors = {x["imdb_id"] for x in w["anchors"]}
    codings, problems = load_round(rdir, works)
    res = {"problems": problems, "within": {}, "across": {}, "informativeness": {}}
    teams = sorted({c[0] for c in codings})
    for t in teams:
        cs = sorted(c for c in codings if c.startswith(t))
        for c1, c2 in combinations(cs, 2):
            r = {}
            for lvl in ("code", "kind", "family"):
                r[f"presence_{lvl}"] = presence_alpha(codings[c1], codings[c2], ids, lvl)
            for f in ("answer", "borne_out", "mode", "centrality"):
                r[f] = field_alpha(codings[c1], codings[c2], ids, f)
            res["within"][f"{c1}-{c2}"] = r
        for c in cs:
            res["informativeness"][c] = informativeness(codings[c])
    if len(teams) == 2:
        ua, ub = (team_union(codings, t, ids) for t in teams)
        res["across"] = {f"presence_{lvl}": presence_alpha(ua, ub, ids, lvl) for lvl in ("code", "kind", "family")}
    lines = [f"# Round {a.round}: conflicts comparison", "",
             f"Works: {len(ids)} ({len(anchors)} anchors). Coders: {', '.join(sorted(codings))}.", ""]
    lines += ["## Validation", ""] + ([f"- {p}" for p in problems] or ["No problems."]) + [""]
    lines += ["## Reliability within each sheet (α, number of pairs)", "",
              "| Pair | presence: code | kind | family | answer | borne_out | mode | centrality |",
              "|---|---|---|---|---|---|---|---|"]
    for pair, r in res["within"].items():
        cells = [f"{fmt(r[k][0])} ({r[k][1]})" for k in ("presence_code", "presence_kind", "presence_family",
                                                         "answer", "borne_out", "mode", "centrality")]
        lines.append(f"| {pair} | " + " | ".join(cells) + " |")
    if res["across"]:
        lines += ["", "## Convergence across the sheets (each team's coders pooled)", "",
                  "| presence: code | kind | family |", "|---|---|---|",
                  "| " + " | ".join(f"{fmt(v[0])} ({v[1]})" for v in res["across"].values()) + " |"]
    lines += ["", "## Informativeness", "", "| Coder | entries per work | families | open or no ending (share of MT/WK) |",
              "|---|---|---|---|"]
    for c, inf in res["informativeness"].items():
        lines.append(f"| {c} | {inf['entries_per_work']} | {inf['families']} | {inf['share_open_or_no_ending']} |")
    (rdir / "comparison.md").write_text("\n".join(lines) + "\n")
    (rdir / "comparison.json").write_text(json.dumps(res, indent=1))
    print("\n".join(problems) or "no validation problems")
    print(f"wrote {rdir / 'comparison.md'}")


if __name__ == "__main__":
    main()
