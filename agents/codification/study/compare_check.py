"""Stage 3 (the check run) against stage 2, on the same works: what the revised documents changed.

compare.py gives the usual measures for stage 3 on its own: coder A against coder B, analyst
against analyst, and the adjudicator. This script sets the stage 3 codings beside the stage 2
codings of the same works:

1. For each work: the stage 2 and stage 3 derived values and readings, the site's value and its
   origin, and the value expected where the curator gave one.
2. By group (target, units, compliance, control): how often the derived value equals the coder's
   reading, and the site's value.
3. Directions: the judged elements with a non-zero direction, stage 2 against stage 3.
4. Tensions: tensions per work and adjudications by issue, stage 2 (its batch adjudicators) against
   stage 3 (J); answers `no_ending` and `open`.

    uv run agents/codification/study/compare_check.py --plan agents/codification/study/stage3/plan.json \
        --titles data/titles --out agents/codification/study/stage3/check_tables.md
"""
import argparse
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
VALUES = ("positive", "negative", "mixed", "neutral")
# values the curator gave for works of the check run (pilot/rulings.md, after stage 2)
CURATOR = {"tt6806448": "negative"}


def site_value(titles, i):
    t = json.loads((titles / f"{i}.json").read_text())

    def find(o):
        if isinstance(o, dict):
            if "overall_portrayal" in o:
                return o["overall_portrayal"]
            for v in o.values():
                r = find(v)
                if r is not None:
                    return r
        return None
    op = find(t)
    if isinstance(op, dict):
        return op.get("value"), op.get("origin", "")
    return op, ""


def codings(stage_dir, i):
    """coder -> judgements of work i, in a stage folder (A*, B* subfolders)."""
    out = {}
    for f in sorted(stage_dir.glob(f"[AB]*/{i}.judgements.json")):
        out[f.parent.name] = json.loads(f.read_text())
    return out


def tensions(stage_dir, i, adjudicators):
    """(adjudicated tensions, adjudications) for work i, from the adjudicator folders given."""
    for a in adjudicators:
        f = stage_dir / a / f"{i}.tensions.json"
        if f.exists():
            j = json.loads(f.read_text())
            return j.get("tensions", []), j.get("adjudication", [])
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True)
    ap.add_argument("--stage2", default=str(HERE / "stage2"))
    ap.add_argument("--titles", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    plan_path = Path(a.plan)
    plan = json.loads(plan_path.read_text())
    s3, s2, titles = plan_path.parent, Path(a.stage2), Path(a.titles)
    j3 = [d["adjudicator"] for d in plan["tension_batches"].values()]
    j2 = sorted(p.name for p in s2.glob("J-b*"))
    works = sorted(plan["groups"], key=lambda i: (plan["groups"][i], i))

    L = ["# Stage 3 (check run) against stage 2, same works", "",
         "Made by `compare_check.py`. Each coding is shown as derived/reading (the coder's "
         "`overall_portrayal` and `analyst_reading`). The site's values were not seen by the coders.", "",
         "## 1. Works", "",
         "| Work | Group | Stage 2 | Stage 3 | Site (origin) | Curator |", "|---|---|---|---|---|---|"]
    rows = {}
    for i in works:
        c2, c3 = codings(s2, i), codings(s3, i)
        sv, so = site_value(titles, i)
        rows[i] = (c2, c3, sv)

        def show(c):
            return "; ".join(f"{k} {j['derived'].get('overall_portrayal')}/"
                             f"{(j.get('analyst_reading') or {}).get('value')}" for k, j in c.items()) or "–"
        name = plan["why"][i].split(":")[0]
        L.append(f"| {name} ({i}) | {plan['groups'][i]} | {show(c2)} | {show(c3)} | {sv} ({so or '–'}) | "
                 f"{CURATOR.get(i, '–')} |")

    L += ["", "## 2. By group", "",
          "Counted per coding. *Site* counts only works whose site value is one of the four values.", "",
          "| Group | codings 2 / 3 | derived = reading 2 / 3 | derived = site 2 / 3 | derived changed (A coder) |",
          "|---|---|---|---|---|"]
    for g in ("target", "units", "compliance", "control", "all"):
        ids = [i for i in works if g == "all" or plan["groups"][i] == g]
        n = {2: 0, 3: 0}; eq = {2: 0, 3: 0}; site = {2: [0, 0], 3: [0, 0]}; changed = 0; both = 0
        for i in ids:
            c2, c3, sv = rows[i]
            for st, c in ((2, c2), (3, c3)):
                for j in c.values():
                    d = j["derived"].get("overall_portrayal")
                    n[st] += 1
                    eq[st] += d == (j.get("analyst_reading") or {}).get("value")
                    if sv in VALUES:
                        site[st][0] += d == sv
                        site[st][1] += 1
            a2 = next((j for k, j in c2.items() if k.startswith("A")), None)
            a3 = next((j for k, j in c3.items() if k.startswith("A")), None)
            if a2 and a3:
                both += 1
                changed += a2["derived"].get("overall_portrayal") != a3["derived"].get("overall_portrayal")
        L.append(f"| {g} | {n[2]} / {n[3]} | {eq[2]} / {eq[3]} | {site[2][0]} of {site[2][1]} / "
                 f"{site[3][0]} of {site[3][1]} | {changed} of {both} |")

    L += ["", "## 3. Directions (A coder of each work)", "",
          "| Work | judged 2 / 3 | +1 2 / 3 | −1 2 / 3 |", "|---|---|---|---|"]
    for i in works:
        c2, c3, _ = rows[i]
        a2 = next((j for k, j in c2.items() if k.startswith("A")), None)
        a3 = next((j for k, j in c3.items() if k.startswith("A")), None)

        def cnt(j):
            if not j:
                return ("–", "–", "–")
            ds = [x.get("direction") for x in j.get("judgements", [])]
            return (len(ds), ds.count(1), ds.count(-1))
        x2, x3 = cnt(a2), cnt(a3)
        L.append(f"| {plan['why'][i].split(':')[0]} | {x2[0]} / {x3[0]} | {x2[1]} / {x3[1]} | {x2[2]} / {x3[2]} |")

    L += ["", "## 4. Tensions (adjudicated)", "",
          "| Work | tensions 2 / 3 | central 2 / 3 | adjudications 2 / 3 |", "|---|---|---|---|"]
    issues = {2: Counter(), 3: Counter()}
    answers = {2: Counter(), 3: Counter()}
    tot = {2: [0, 0, 0], 3: [0, 0, 0]}
    for i in works:
        cells = []
        for st, d, js in ((2, s2, j2), (3, s3, j3)):
            t, adj = tensions(d, i, js)
            if t is None:
                cells.append(None)
                continue
            central = sum(1 for x in t if x.get("centrality") == "central")
            issues[st].update(x.get("issue") for x in adj)
            answers[st].update(x.get("answer") for x in t)
            tot[st][0] += len(t); tot[st][1] += central; tot[st][2] += len(adj)
            cells.append((len(t), central, len(adj)))
        c2, c3 = cells
        f = lambda c, k: "–" if c is None else c[k]
        L.append(f"| {plan['why'][i].split(':')[0]} | {f(c2, 0)} / {f(c3, 0)} | {f(c2, 1)} / {f(c3, 1)} | "
                 f"{f(c2, 2)} / {f(c3, 2)} |")
    L.append(f"| **total** | {tot[2][0]} / {tot[3][0]} | {tot[2][1]} / {tot[3][1]} | {tot[2][2]} / {tot[3][2]} |")
    L += ["", "Adjudications by issue (stage 2 / stage 3): " + ", ".join(
        f"{k} {issues[2][k]} / {issues[3][k]}" for k in sorted(set(issues[2]) | set(issues[3]), key=str)), "",
        "Answers (stage 2 / stage 3): " + ", ".join(
        f"{k} {answers[2][k]} / {answers[3][k]}" for k in sorted(set(answers[2]) | set(answers[3]), key=str)), ""]
    Path(a.out).write_text("\n".join(L) + "\n")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
