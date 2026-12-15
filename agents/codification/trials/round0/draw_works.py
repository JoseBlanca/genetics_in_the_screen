"""Draw the work sets of the trial (trial_plan.md §4): anchors, round works, held-out.

Pool: the works coded in stage 2 (study/stage2/plan.json), fully coded under 0_scope.md §3
(genetics plot theme, eugenics or nature against nurture), not named in any document a sheet
writer or coder may read. Anchors: stage 3's control group. Each work gets its shared fact coding:
the stage 3 coding if there is one (latest documents), else the stage 2 A coder's.

    uv run agents/codification/trials/round0/draw_works.py
"""
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COD = HERE.parents[1]
sys.path.insert(0, str(COD / "study"))
import plan_stage2 as P  # noqa: E402
from plan_stage3 import ALIASES  # noqa: E402  short names by which documents cite works

SEED = 20261215
N_HELD_OUT = 6
N_PER_ROUND = 8
ANCHORS = ["tt3967856", "tt3847626", "tt0751137", "tt1334260"]  # stage 3 control group
DOCS = ["0_scope.md", "1_foundations.md", "2_facts.md", "3_judgements.md", "layers_design.md",
        "pipeline_spec.md", "trial_plan.md", "pilot/rulings.md",
        "tension_review/joint/6_tensions_and_violations.md"]
TEXTS = [re.sub(r"\s+", " ", (COD / d).read_text()) for d in DOCS]


def named(i):
    keys = {v for v in P.title_rec(i)["title"].values() if isinstance(v, str) and len(v) > 4}
    keys |= set(ALIASES.get(i, []))
    return sorted({d for d, tx in zip(DOCS, TEXTS) for k in keys
                   if re.search(r'[*"]' + re.escape(k) + r'[*",;:)]', tx)})


def fully_coded(i):
    s = P.title_rec(i).get("scope") or {}
    groups = s.get("groups") or []
    return (s.get("prominence") == "plot_theme" and "genetics" in groups) or \
        "eugenics" in groups or "nature_nurture" in groups


def facts_file(i):
    for stage in ("stage3", "stage2"):
        for f in sorted((COD / "study" / stage).glob(f"A*/{i}.facts.json")):
            return str(f.relative_to(COD))
    return "none"


def info(i):
    t = P.title_rec(i)
    s = t.get("scope") or {}
    units = False
    f = facts_file(i)
    if f != "none":
        acts = json.loads((COD / f).read_text()).get("actions", [])
        units = any(isinstance(a, dict) and a.get("unit") not in (None, "", "not_applicable")
                    for a in acts)
    return {"imdb_id": i, "work": P.label(i), "year": t.get("year"),
            "type": t.get("type"), "groups": s.get("groups") or [],
            "prominence": s.get("prominence"), "units": units, "facts": f}


def main():
    plan = json.loads((COD / "study/stage2/plan.json").read_text())
    pool_all = sorted({w if isinstance(w, str) else w["imdb_id"] for w in plan["works"]}
                      if isinstance(plan["works"], list) else plan["origin"].keys())
    excluded = {}
    pool = []
    for i in pool_all:
        if i in ANCHORS:
            continue
        why = []
        if not fully_coded(i):
            why.append("not fully coded (0_scope.md §3)")
        n = named(i)
        if n:
            why.append("named in " + ", ".join(n))
        if facts_file(i) == "none":
            why.append("no fact coding")
        if why:
            excluded[i] = why
        else:
            pool.append(i)
    rng = random.Random(SEED)
    rng.shuffle(pool)
    # stratify: alternate films and episodes/series, spread over decades, by sorting the shuffled
    # pool into round-robin order of (type, decade)
    def key(i):
        t = P.title_rec(i)
        return ("film" if t.get("type") == "film" else "tv", (t.get("year") or 0) // 20)
    buckets = {}
    for i in pool:
        buckets.setdefault(key(i), []).append(i)
    order = []
    while any(buckets.values()):
        for k in sorted(buckets):
            if buckets[k]:
                order.append(buckets[k].pop(0))
    held_out, rest = order[:N_HELD_OUT], order[N_HELD_OUT:]
    # the held-out set must include a series coded in units: take the last one drawn
    if not any(info(i)["units"] for i in held_out):
        u = [i for i in rest if info(i)["units"]][-1]
        rest.remove(u)
        rest.insert(0, held_out.pop())
        held_out.append(u)
    rounds = [rest[k:k + N_PER_ROUND] for k in range(0, len(rest), N_PER_ROUND)]
    out = {"seed": SEED, "docs_checked": DOCS,
           "anchors": [info(i) for i in ANCHORS],
           "held_out": [info(i) for i in held_out],
           "rounds": [[info(i) for i in r] for r in rounds],
           "excluded": excluded}
    (HERE / "works.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    lines = ["# Trial work sets (draft, for the curator's review)", "",
             f"Drawn by `draw_works.py` (seed {SEED}) from the {len(pool_all)} works of stage 2. "
             f"Pool after exclusions: {len(pool)} works; {len(excluded)} excluded (not fully coded "
             "under `0_scope.md` §3, named in a document, or without a fact coding). "
             "Ask for a redraw or name a replacement for any work.", ""]
    def table(title, ws):
        lines.extend([f"## {title}", "", "| IMDb | Work | Year | Type | Groups | Units | Shared facts |",
                      "|---|---|---|---|---|---|---|"])
        for w in ws:
            lines.append(f"| {w['imdb_id']} | {w['work']} | {w['year']} | {w['type']} | "
                         f"{', '.join(w['groups'])} | {'yes' if w['units'] else ''} | `{w['facts']}` |")
        lines.append("")
    table("Anchors (every round)", out["anchors"])
    table("Held out (final run only)", out["held_out"])
    for k, r in enumerate(out["rounds"], 1):
        table(f"Round {k}", r)
    (HERE / "works.md").write_text("\n".join(lines))
    print(f"pool {len(pool)}, excluded {len(excluded)}, rounds {[len(r) for r in rounds]}")


if __name__ == "__main__":
    main()
