"""Compare the pilot's coders; written before any answer existed (design.md). Reads works.json, main/coders/, and the coded minds in the exploration's beings.csv.
Writes agreement.csv, disagreements.csv, against_mind.csv, wording.csv, wording_works.csv, use_and_escape.csv. Run: uv run runs/being_pilot/compare.py [FOLDER of coders]"""
import json
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
CODERS = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "main/coders"
OUT = CODERS.parent if len(sys.argv) > 1 else HERE
SINGLE = ["kind", "feels", "knows_itself", "plans", "uses_language", "has_bonds", "by_characters", "by_the_work", "made_to_be_used", "used", "agrees_to_use", "out_of_control", "shown_as"]
LISTS = ["made_for", "how", "blamed"]


def kappa(pairs):
    n = len(pairs)
    same = sum(a == b for a, b in pairs) / n
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    chance = sum(first[k] * second[k] for k in first) / n**2
    return same, (same - chance) / (1 - chance) if chance < 1 else float("nan")  # no kappa when both give one single answer


def read(arm, works):
    out = {}
    for i, w in works.items():
        for c in (1, 2):
            out[i, c] = json.loads((CODERS / f"{arm}-b{w['batch']}-c{c}" / f"{i}.json").read_text(encoding="utf-8"))
    return out


def write(rows, name):
    pd.DataFrame(rows).to_csv(OUT / name, index=False, lineterminator="\n", float_format="%.3f")


def main():
    works = json.loads((HERE / "works.json").read_text(encoding="utf-8"))
    coded = pd.read_csv(HERE.parent / "explore/technology_subject_and_fear/beings.csv", keep_default_na=False).set_index(["imdb_id", "being"])
    being = read("being", works)
    two = {(i, b["id"]): tuple(next(x for x in being[i, c]["beings"] if x["id"] == b["id"]) for c in (1, 2)) for i, w in works.items() for b in w["beings"]}
    agreement, differ, mind, use = [], [], [], []
    for f in SINGLE + LISTS:
        value = (lambda x, f=f: "|".join(sorted(x[f]))) if f in LISTS else (lambda x, f=f: x[f])
        pairs = [(value(a), value(b)) for a, b in two.values()]
        same, k = kappa(pairs)
        agreement.append({"arm": "being", "question": f, "cases": len(pairs), "same": same, "kappa": k, "answers": str(dict(Counter(x for p in pairs for x in p).most_common(6)))})
        differ += [{"imdb_id": i, "title": works[i]["title"], "being": b, "question": f, "first": p[0], "second": p[1]} for (i, b), p in zip(two, pairs, strict=True) if p[0] != p[1]]
    for f in ("feels", "knows_itself", "plans", "uses_language", "has_bonds", "by_characters", "by_the_work"):
        for m in ("person", "sentient", "other or unclear"):
            cases = [p for k, p in two.items() if (coded.loc[k, "mind"] if coded.loc[k, "mind"] in {"person", "sentient"} else "other or unclear") == m]
            count = Counter(x[f] for p in cases for x in p)
            mind += [{"question": f, "mind_coded_before": m, "beings": len(cases), "answer": a, "share_of_answers": n / (2 * len(cases))} for a, n in sorted(count.items())]
    for (i, b), pair in two.items():
        use.append({"imdb_id": i, "title": works[i]["title"], "group": works[i]["group"], "being": b, "mind_coded_before": coded.loc[(i, b), "mind"], "use_in_facts": coded.loc[(i, b), "use_facts"]} | {f"{f}_{c}": pair[c - 1][f] for f in ("kind", "knows_itself", "by_the_work", "made_to_be_used", "used", "out_of_control", "shown_as") for c in (1, 2)})
    said = {arm: read(arm, works) for arm in ("wpeople", "wbeings")}
    for arm, answers in said.items():
        pairs = [(answers[i, 1]["present"], answers[i, 2]["present"]) for i in works]
        same, k = kappa(pairs)
        agreement.append({"arm": arm, "question": "present", "cases": len(pairs), "same": same, "kappa": k, "answers": str(dict(Counter(x for p in pairs for x in p)))})
    per = []
    for i, w in works.items():
        entries = json.loads((HERE.parents[1] / "works/codings" / i / "warnings.json").read_text(encoding="utf-8"))["entries"]
        per.append({"imdb_id": i, "title": w["title"], "group": w["group"], "in_the_settled_coding": any(e["warning"] == "B4" and e["stance"] != "rejected" for e in entries)}
                   | {arm: sum(a[i, c]["present"] == "yes" and a[i, c]["stance"] != "rejected" for c in (1, 2)) for arm, a in said.items()}
                   | {f"about_{arm}": "|".join(sorted({x for c in (1, 2) for x in a[i, c]["about"]})) or "none" for arm, a in said.items()})
    table = pd.DataFrame(per)
    wording = []
    for g in ["animal, person's mind", "animal", "part-human", "other", "people only", "all"]:
        t = table if g == "all" else table[table.group == g]
        d = (t.wbeings - t.wpeople) / 2
        wording.append({"group": g, "works": len(t), "settled": t.in_the_settled_coding.mean(), "people": (t.wpeople / 2).mean(), "living_beings": (t.wbeings / 2).mean(), "works_more_with_beings": int((d > 0).sum()), "works_more_with_people": int((d < 0).sum())})
    for rows, name in ((agreement, "agreement.csv"), (differ, "disagreements.csv"), (mind, "against_mind.csv"), (use, "use_and_escape.csv"), (per, "wording_works.csv"), (wording, "wording.csv")):
        write(rows, name)
    print(pd.DataFrame(agreement).drop(columns="answers").to_string(), pd.DataFrame(wording).to_string(), sep="\n\n")


if __name__ == "__main__":
    main()
