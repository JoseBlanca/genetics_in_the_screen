"""Agreement, missing answers and disagreements of the works coded twice, and whether joint coding ties standing to emancipation. Written before any answer was seen.
Run: uv run runs/beings/private/agree.py val|main  -> results/<run>/agreement.csv, disagreements.csv, link.csv (val)"""
import json
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coder"))
from check import EVENT_SHEET, NA, NS, SIGNS, STANDING  # noqa: E402

HERE = Path(__file__).resolve().parent
BEINGS = HERE.parent
FIELDS = {"standing": list(STANDING), "events": [*EVENT_SHEET, "made_for", "blamed"]}
APPROVE = {"approved": 1, "divided": 0, "no_side": 0, "condemned": -1}
STAND = {"somebody": 1, "both": 0, "something": -1}


def kappa(pairs):
    n = len(pairs)
    same = sum(a == b for a, b in pairs) / n
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    chance = sum(first[k] * second[k] for k in first) / n**2
    return same, (same - chance) / (1 - chance) if chance < 1 else float("nan")


def read_answers(run):
    """(arm, sheet, coder) -> {(work, being): answers}; lists become one text."""
    out = {}
    for folder in sorted((BEINGS / run / "coders").iterdir()):
        arm, _, coder = folder.name.split("-")
        task = json.loads((folder / "works.json").read_text(encoding="utf-8"))
        for sheet in task["sheets"]:
            for i in task["works"]:
                for b in json.loads((folder / f"{i}.{sheet}.json").read_text(encoding="utf-8"))["beings"]:
                    out.setdefault((arm, sheet, coder), {})[i, b["id"]] = {k: "|".join(sorted(v)) if isinstance(v, list) else v for k, v in b.items() if k != "evidence"}
    return out


def measure(name, first, second, fields):
    both = [k for k in first if k in second and first[k]["applies"] == second[k]["applies"] == "yes"]
    rows, differ = [], []
    for f in fields:
        pairs = [(first[k][f], second[k][f]) for k in both]
        same, k = kappa(pairs)
        real = [p for p in pairs if not set(p) & {NS, NA}]
        real_same, real_k = kappa(real) if real else (float("nan"), float("nan"))
        asked = [x for p in pairs for x in p if x != NA]
        rows.append({"group": name, "question": f, "beings": len(pairs), "same": same, "kappa": k, "both_answer": len(real), "same_when_both_answer": real_same, "kappa_when_both_answer": real_k,
                     "missing_where_it_applies": sum(x == NS for x in asked) / len(asked) if asked else float("nan"), "answers": str(dict(Counter(x for p in pairs for x in p).most_common(8)))})
        differ += [{"group": name, "imdb_id": k[0], "being": k[1], "question": f, "first": p[0], "second": p[1]} for k, p in zip(both, pairs, strict=True) if p[0] != p[1]]
    return rows, differ


def link(name, standing, events):
    """How far the standing of one coder goes with the judgements of another (or the same): rank correlation and the agreement of direction."""
    out = []
    for s in ("by_the_work", "at_first"):
        for e, scale in (("judge_breaking_away", APPROVE), ("out_of_control_as", {"liberation": 1, "both": 0, "neither": 0, "threat": -1})):
            pairs = [(STAND[standing[k][s]], scale[events[k][e]]) for k in standing if k in events and standing[k]["applies"] == events[k]["applies"] == "yes" and standing[k][s] in STAND and events[k][e] in scale]
            frame = pd.DataFrame(pairs, columns=["a", "b"])
            out.append({"pair": name, "standing": s, "judgement": e, "beings": len(pairs), "rank_correlation": frame.a.corr(frame.b, method="kendall") if len(pairs) > 2 and frame.a.nunique() > 1 and frame.b.nunique() > 1 else float("nan")})
    return out


def main():
    run = sys.argv[1]
    said = read_answers(run)
    rows, differ, links = [], [], []
    for arm, sheet in sorted({(a, s) for a, s, _ in said}):
        r, d = measure(f"{arm}: {sheet}", said[arm, sheet, "c1"], said[arm, sheet, "c2"], FIELDS[sheet])
        rows += r
        differ += d
    if run == "val":
        for sheet in ("standing", "events"):  # does it matter whether the sheet is answered alone?
            for c in ("c1", "c2"):
                r, d = measure(f"alone {c} against joint {c}: {sheet}", said[sheet, sheet, c], said["joint", sheet, c], FIELDS[sheet])
                rows += r
        for c in ("c1", "c2"):
            links += link(f"one joint coder ({c})", said["joint", "standing", c], said["joint", "events", c])
            other = "c2" if c == "c1" else "c1"
            links += link(f"two joint coders ({c} standing, {other} events)", said["joint", "standing", c], said["joint", "events", other])
            links += link(f"separate coders ({c}, {c})", said["standing", "standing", c], said["events", "events", c])
            links += link(f"separate coders ({c}, {other})", said["standing", "standing", c], said["events", "events", other])
    out = BEINGS / "results" / run
    out.mkdir(parents=True, exist_ok=True)
    for name, table in (("agreement.csv", rows), ("disagreements.csv", differ), ("link.csv", links)):
        if table:
            pd.DataFrame(table).to_csv(out / name, index=False, lineterminator="\n", float_format="%.3f")
    print(pd.DataFrame(rows).drop(columns="answers").query("not group.str.startswith('alone')").round(2).to_string(index=False))
    if links:
        t = pd.DataFrame(links)
        t["kind"] = t.pair.str.replace(r" \(.*", "", regex=True)
        print(t.groupby(["standing", "judgement", "kind"]).agg(beings=("beings", "mean"), correlation=("rank_correlation", "mean")).round(2).to_string())
    gone = {(a, s, c): [k for k, v in x.items() if v["applies"] == "no"] for (a, s, c), x in said.items()}
    print("said not to be made or changed:", {k: v for k, v in gone.items() if v})


if __name__ == "__main__":
    main()
