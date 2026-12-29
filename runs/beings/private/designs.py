"""Compares the three coding designs of the validation (standing only, events only, both sheets by one coder), beyond the agreement inside each (agree.py): how many judgements each leaves
empty, whether separate and joint coders give the same answers, and the link between standing (shown as somebody, or nothing shown: "something" hardly occurs) and the judgement of breaking
away, inside one coder and across coders. Bootstrap redraws works. Writes results/val/designs.csv. Run: uv run runs/beings/private/designs.py"""
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RUN, OUT = HERE.parent / "val", HERE.parent / "results/val"
JUDGED = ["judge_making", "judge_use", "judge_breaking_away", "judge_release", "judge_harm_controller", "judge_harm_innocents", "wronged", "danger", "out_of_control_as"]
STANDING = ["by_the_work", "at_first", "by_the_end", "by_characters"]
N_DRAWS, SEED = 2000, 20261228


def read(sheet):
    rows = []
    for f in sorted(RUN.glob(f"coders/*/*.{sheet}.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        kind, batch, coder = f.parent.name.split("-")
        rows += [{"work": d["imdb_id"], "being": b["id"], "kind": kind, "coder": f"{kind}-{coder}"} | {k: v for k, v in b.items() if isinstance(v, str) and k != "id"} for b in d["beings"]]
    return pd.DataFrame(rows).set_index(["work", "being", "coder"])


def kappa(a, b):
    values = sorted(set(a) | set(b))
    po = float((a == b).mean())
    pe = sum(float((a == v).mean()) * float((b == v).mean()) for v in values)
    return (po - pe) / (1 - pe) if pe < 1 else np.nan


def difference(t):
    """Approved among those shown as somebody, minus approved among those with nothing shown (approved or condemned only)."""
    t = t[t.judgement.isin(["approved", "condemned"])]
    a, b = t[t.standing == "somebody"], t[t.standing == "not_shown"]
    return (float((a.judgement == "approved").mean()) if len(a) else np.nan, len(a), float((b.judgement == "approved").mean()) if len(b) else np.nan, len(b))


def main():
    s, e = read("standing"), read("events")
    rows = []
    for name, table, fields, single in (("events", e, JUDGED, "events"), ("standing", s, STANDING, "standing")):
        for c in fields:
            w = table[c].unstack("coder")
            empty = {k: float((table[table.kind == k][c] == "not_shown").mean()) for k in (single, "joint")}
            pair = lambda x, y: kappa(w[x], w[y])  # noqa: E731
            cross = [pair(f"{single}-c{i}", f"joint-c{j}") for i, j in itertools.product((1, 2), (1, 2))]
            rows.append({"sheet": name, "question": c, "empty_separate": empty[single], "empty_joint": empty["joint"], "kappa_separate": pair(f"{single}-c1", f"{single}-c2"), "kappa_joint": pair("joint-c1", "joint-c2"), "kappa_separate_with_joint": float(np.mean(cross))})
    t = pd.DataFrame(rows).round(2)
    t.to_csv(OUT / "designs.csv", index=False, lineterminator="\n")
    print(t.to_string(index=False))
    print("\nLink: approved breaking away, when shown as somebody and when nothing is shown")
    rng = np.random.default_rng(SEED)
    pairs = {"one joint coder": [("joint-c1", "joint-c1"), ("joint-c2", "joint-c2")], "two joint coders": [("joint-c1", "joint-c2"), ("joint-c2", "joint-c1")], "separate coders": list(itertools.product(("standing-c1", "standing-c2"), ("events-c1", "events-c2")))}
    for field in ("at_first", "by_the_work"):
        for name, ps in pairs.items():
            parts = [pd.DataFrame({"standing": s.xs(a, level="coder")[field], "judgement": e.xs(b, level="coder")["judge_breaking_away"]}).reset_index() for a, b in ps]
            long = pd.concat(parts)
            pa, na, pb, nb = difference(long)
            by = {w: g for w, g in long.groupby("work")}
            draws = []
            for _ in range(N_DRAWS):
                x = difference(pd.concat([by[w] for w in rng.choice(list(by), len(by))]))
                draws.append(x[0] - x[2])
            lo, hi = np.nanpercentile(draws, [2.5, 97.5])
            print(f"{field:12} {name:17} somebody {pa:.0%} of {na / len(ps):.1f} beings; nothing shown {pb:.0%} of {nb / len(ps):.1f}; difference {pa - pb:+.0%} ({lo:+.0%} to {hi:+.0%})")
    print("\n", pd.crosstab(e.kind, e.judge_breaking_away).to_string())


if __name__ == "__main__":
    main()
