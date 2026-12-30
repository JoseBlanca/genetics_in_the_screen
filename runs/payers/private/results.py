"""The blind reading of who pays, against the first reading and the portrayal, as fixed in plan.md. Run: uv run runs/payers/private/results.py
Writes settled.csv and counts.csv beside it."""
import csv
import json
from collections import Counter
from math import sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
V = ("negative", "mixed", "neutral", "positive")
FIRST = {"taken": "taken", "given": "given", "none": "nobody", "unclear": "unclear"}


def rows(p):
    with (ROOT / p).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def ci(k, n, z=1.959964):
    p, d = k / n, 1 + z * z / n
    m, h = p + z * z / (2 * n), z * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return f"{100 * p:.0f}", f"{100 * (m - h) / d:.0f}-{100 * (m + h) / d:.0f}"


def kappa(a, b):
    n = len(a)
    same, chance = sum(x == y for x, y in zip(a, b, strict=True)) / n, sum(a.count(v) * b.count(v) for v in set(a)) / n**2
    return f"{(same - chance) / (1 - chance):.2f}"


def save(name, header, data):
    with (HERE / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)


def main():
    first = {r["imdb_id"]: FIRST[r["payer"]] for r in rows("runs/explore/treatment_outcomes/cases.csv")}
    value = {r["imdb_id"]: (r["title"], r["therapy"]) for r in rows("runs/explore/genetic_therapy/settled.csv")}
    read = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (HERE.parent / "main/coders").glob("payers-b*/tt*.json")}
    assert set(read) == set(first), set(first) ^ set(read)
    out = []

    def add(name, ids):
        c = Counter(value[i][1] for i in ids)
        n = len(ids)
        if n:
            out.append((name, n, *(c[v] for v in V), *ci(c["negative"], n), *ci(c["positive"], n)))

    for p in ("taken", "given", "unclear", "nobody"):
        add(f"payer: {p}", [i for i in read if read[i]["payer"] == p])
    taken = {"any": lambda p: True, "the source of the treatment": lambda p: p["role"] == "source", "loses more than material": lambda p: set(p["loss"]) != {"material_only"}}
    for name, test in taken.items():
        s = {i for i in read if any(p["agreed"] == "no" and test(p) for p in read[i]["payers"])}
        add(f"taken, {name}: yes", sorted(s))
        add(f"taken, {name}: no", sorted(set(read) - s))
    for f in ("patient_deceived_or_forced", "only_for_a_few", "other_end", "later_harm"):
        for a in ("yes", "no", "not_told"):
            add(f"{f}: {a}", [i for i in read if read[i]["features"][f]["answer"] == a])
    save("counts.csv", ("group", "works", *V, "pct_negative", "ci_negative", "pct_positive", "ci_positive"), out)
    save("settled.csv", ("imdb_id", "title", "therapy", "first_reading", "blind_reading", "who", "role", "loss", "agreed"),
         [(i, *value[i], first[i], d["payer"], *("; ".join(q) or "none" for q in ([p["who"] for p in d["payers"]], [p["role"] for p in d["payers"]], ["|".join(p["loss"]) for p in d["payers"]], [p["agreed"] for p in d["payers"]]))) for i, d in sorted(read.items())])
    for o in out:
        print(*o, sep=" | ")
    print("same value", sum(first[i] == read[i]["payer"] for i in read), "| same on taken or not", sum((first[i] == "taken") == (read[i]["payer"] == "taken") for i in read), "of", len(read))
    a, b = [first[i] for i in sorted(read)], [read[i]["payer"] for i in sorted(read)]
    print("kappa, four values", kappa(a, b), "| taken or not", kappa([x == "taken" for x in a], [x == "taken" for x in b]))
    for i in sorted(read):
        if first[i] != read[i]["payer"]:
            print("DIFFER", value[i], "first:", first[i], "| blind:", read[i]["payer"], [(p["who"], p["role"], p["agreed"], p["evidence"][:160]) for p in read[i]["payers"]], read[i]["doubts"])


if __name__ == "__main__":
    main()
