"""How the work of the field turns out when all its central practitioners mean well, by work: uv run runs/explore/intentions/by_work.py

Exploration, not reviewed; the rules are in README.md. Reads turns_out.csv (turns_out.py). Writes by_work_counts.csv."""

import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
CELLS = ("nature_research", "medical_research", "genetic_research", "medical_practice", "genetic_technology")
OUTCOMES = ("positive", "mixed", "neutral", "negative")
ALL_GOOD, SOME_NOT = "all mean well", "somebody selfish or to harm"
WHY = {"to help": {"benevolent"}, "for knowledge": {"curiosity"}, "for a cause": {"ideological"}}


def judge_work(intentions: set[str]) -> str:
    if intentions & {"mixed", "selfish or to harm"}:
        return SOME_NOT
    return ALL_GOOD if intentions == {"good"} else "not stated for some"


def main() -> None:
    works, rows = defaultdict(list), []
    with (HERE / "turns_out.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["central"] == "yes":
                works[r["cell"], r["imdb_id"]].append(r)
    for (cell, _), people in works.items():
        group, outcome = judge_work({p["intention"] for p in people}), people[0]["turns_out"]
        rows.append((cell, group, outcome))
        if group == ALL_GOOD:
            aims = {a for p in people for a in p["aims"].split("|")}
            rows += [(cell, f"{ALL_GOOD}, some {why}", outcome) for why, named in WHY.items() if aims & named]
            if aims == {"curiosity"}:
                rows.append((cell, f"{ALL_GOOD}, only for knowledge", outcome))
    counts, n = Counter(rows), Counter(r[:2] for r in rows)
    out = []
    print(f"{'':62}", *(f"{o:>9}" for o in OUTCOMES), "works")
    for cell in CELLS:
        for group in sorted(g for c, g in n if c == cell):
            out += [(cell, group, o, counts[cell, group, o], n[cell, group]) for o in OUTCOMES]
            print(f"{cell:20}{group:42}", *(f"{100 * counts[cell, group, o] / n[cell, group]:8.0f}%" for o in OUTCOMES), f"{n[cell, group]:5}")
    with (HERE / "by_work_counts.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([("cell", "group", "turns_out", "works_with_it", "works"), *out])
    print("works without a central practitioner are left out:", {c: sum(k[0] == c for k in works) for c in CELLS})


if __name__ == "__main__":
    main()
