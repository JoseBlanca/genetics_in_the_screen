"""The resistance pilot: agreement of two coders, the story cut at the act against the whole story, and the patterns the design must be able to tell apart.
Written before any coder's answer existed. Run: uv run runs/resistance/private/agree_pilot.py -> results/pilot/

Cut against whole: two coders of the same text already differ, so the four pairs across the texts (cut coder, whole coder) are set beside the two pairs within them. If knowing the ending
moved the answers, agreement across would be lower than within; and the answers would lean one way (counts per text)."""
import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "beings/private"))
from agree import kappa  # noqa: E402

OUT, PILOT = HERE.parent / "results/pilot", HERE.parent / "pilot/agents"
ONE = ["resists", "wronged_before", "in_danger_before", "others_wronged_before", "main_beneficiary", "main_motive", "other_way"]
MANY = ["against", "beneficiary", "motives", "means", "violence_against"]
RESULT_ONE, RESULT_MANY = ["aim_reached", "harm_foreseen"], ["better_off", "worse_off"]
JUDGED = ["cause", "aim", "means", "result", "act", "person_before", "person_after"]
SELF = {"self"}
OTHERS = {"made_being", "other_people"}


def read(kind, sheet):
    """coder -> case -> answers"""
    out = {}
    for f in sorted(PILOT.glob(f"{kind}-b*/answers/*.{sheet}.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        out.setdefault(f.parents[1].name[-2:], {})[d["case"]] = d
    return out


def overlap(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if a | b else 1.0


def agree_one(pairs):
    same, k = kappa(pairs)
    return {"cases": len(pairs), "same": same, "kappa": k}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    who = {c["case"]: c for c in json.loads((HERE / "pilot_cases.json").read_text(encoding="utf-8"))}
    group = {c: "scientist" if x["stratum"].startswith("scientist") else "being" for c, x in who.items()}
    cut, whole, result, judged = read("cut", "motives"), read("whole", "motives"), read("whole", "outcome"), read("appraisal", "appraisal")
    texts = {"cut": cut, "whole": whole}
    rows = []
    for part in ("all", "scientist", "being"):
        cases = [c for c in who if part in {"all", group[c]}]
        for f in ONE + MANY:
            row = {"cases_of": part, "question": f}
            for name, pairs_of in (("cut", [(cut, "c1", cut, "c2")]), ("whole", [(whole, "c1", whole, "c2")]), ("across", [(cut, a, whole, b) for a, b in product(("c1", "c2"), repeat=2)])):
                pairs = [(x[i][c][f], y[j][c][f]) for x, i, y, j in pairs_of for c in cases if f in x[i][c] and f in y[j][c]]
                if f in ONE:
                    row |= {f"{name}_{k}": v for k, v in agree_one(pairs).items()}
                else:
                    row |= {f"{name}_cases": len(pairs), f"{name}_same": sum(overlap(a, b) for a, b in pairs) / max(1, len(pairs))}
            rows.append(row)
    t = pd.DataFrame(rows)
    t.to_csv(OUT / "agreement.csv", index=False, lineterminator="\n", float_format="%.3f")
    print(t[t.cases_of == "all"].round(2).to_string(index=False))
    lean = [{"text": n, "question": f} | dict(Counter(v for x in s.values() for d in x.values() if f in d for v in (d[f] if isinstance(d[f], list) else [d[f]])))
            for f in ("resists", "main_beneficiary", "main_motive", "wronged_before", "others_wronged_before", "motives", "after_told") for n, s in texts.items()]
    print(*lean, sep="\n")
    rows = []
    for f in RESULT_ONE + RESULT_MANY:
        pairs = [(result["c1"][c][f], result["c2"][c][f]) for c in who if c in result["c1"] and c in result["c2"]]
        rows.append({"question": f, **(agree_one(pairs) if f in RESULT_ONE else {"cases": len(pairs), "same": sum(overlap(*p) for p in pairs) / max(1, len(pairs))})})
    for part in ("all", "scientist", "being"):
        for f in JUDGED:
            pairs = [(judged["c1"][c][f], judged["c2"][c][f]) for c in who if part in {"all", group[c]}]
            rows.append({"question": f"judged: {f}", "cases_of": part, **agree_one(pairs), "opposite": sum(set(p) == {"approved", "condemned"} for p in pairs), "answers": str(dict(Counter(x for p in pairs for x in p).most_common()))})
    pd.DataFrame(rows).to_csv(OUT / "result_and_judgement.csv", index=False, lineterminator="\n", float_format="%.3f")
    print(pd.DataFrame(rows).round(2).to_string(index=False))
    # one line per case, all eight or ten answers side by side
    lines = []
    for c, x in sorted(who.items()):
        def show(s, f, c=c):
            return " / ".join(("+".join(d[c].get(f)) if isinstance(d[c].get(f), list) else str(d[c].get(f, "-"))) if c in d else "-" for d in (s["c1"], s["c2"]))
        lines.append({"case": c, "name": x["name"], "stratum": x["stratum"]} | {f"{n}: {f}": show(s, f) for f in ("resists", "main_beneficiary", "main_motive") for n, s in texts.items()}
                     | {f: show(result, f) for f in ("aim_reached", "better_off", "worse_off")} | {f"judged: {f}": show(judged, f) for f in [*JUDGED, "held_against"]})
    pd.DataFrame(lines).to_csv(OUT / "cases.csv", index=False, lineterminator="\n")
    # the two patterns, by both coders or by one
    def both(cond):
        return {c: sum(cond(c, i) for i in ("c1", "c2")) for c in who}
    found = {
        "good cause, means condemned": both(lambda c, i: judged[i][c]["cause"] == "approved" and judged[i][c]["means"] == "condemned"),
        "good cause, means condemned or divided": both(lambda c, i: judged[i][c]["cause"] == "approved" and judged[i][c]["means"] in {"condemned", "divided"}),
        "mainly for oneself, others better off": both(lambda c, i: whole[i][c].get("main_beneficiary") in SELF and bool(OTHERS & set(result[i].get(c, {}).get("better_off", ())))),
        "for gain or revenge": both(lambda c, i: whole[i][c].get("main_motive") in {"gain", "revenge"}),
        "for own freedom or safety": both(lambda c, i: whole[i][c].get("main_motive") in {"own_freedom", "own_safety"}),
        "for others, somebody innocent worse off": both(lambda c, i: whole[i][c].get("main_beneficiary") in OTHERS and bool(OTHERS & set(result[i].get(c, {}).get("worse_off", ())))),
        "act and person judged differently": both(lambda c, i: {judged[i][c]["act"], judged[i][c]["person_after"]} == {"approved", "condemned"}),
    }
    (OUT / "patterns.json").write_text(json.dumps(found, indent=1) + "\n", encoding="utf-8")
    for name, x in found.items():
        print(f"{name}: both coders {[who[c]['name'] for c in x if x[c] == 2]}; one {[who[c]['name'] for c in x if x[c] == 1]}")


if __name__ == "__main__":
    main()
