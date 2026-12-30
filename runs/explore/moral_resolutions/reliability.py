"""Agreement of the two blind coders on the answer and the remainder of the tensions they both entered.

Reads the coders' own files in runs/codification/batch{2..6}/main/conflicts/*-c1 and *-c2 (the settled ones come
from an adjudicator who saw both). Entries are matched by work, unit and code; keys with more than one entry
for either coder are left out and counted. Writes reliability.csv.
Run: uv run runs/explore/moral_resolutions/reliability.py"""
import collections
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
V1 = ROOT / "results/why_they_fear_us/v1/inputs/codings/works.csv"
works = {row["imdb_id"] for row in csv.DictReader(V1.open(encoding="utf-8"))}


def read(path):
    out = collections.defaultdict(list)
    for e in json.loads(path.read_text(encoding="utf-8"))["entries"]:
        if e["code"].startswith("MT-") or e["code"] == "WK":
            out[(e["unit"], e["code"])].append(e)
    return out


def six(e):
    a = e["answer"]
    return f"{a}+loss_{e['other']['remainder']}" if a.startswith("pole") else a


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    left, right = (collections.Counter(side) for side in zip(*pairs, strict=True))
    pe = sum(left[k] * right[k] for k in left) / n**2
    return po, (po - pe) / (1 - pe)


files = collections.defaultdict(dict)
for batch in range(2, 7):
    for coder in ("c1", "c2"):
        for path in (ROOT / f"runs/codification/batch{batch}/main/conflicts").glob(f"*-{coder}/*.conflicts.json"):
            files[path.name.split(".")[0]][coder] = path
both = {w: f for w, f in files.items() if len(f) == 2 and w in works}
matched, only_one, multi = [], 0, 0
for work, f in sorted(both.items()):
    one, two = read(f["c1"]), read(f["c2"])
    for key in sorted(set(one) | set(two)):
        if key not in one or key not in two:
            only_one += 1
        elif len(one[key]) > 1 or len(two[key]) > 1:
            multi += 1
        else:
            matched.append((work, *key, one[key][0], two[key][0]))
print(f"works with both coders {len(both)}; keys in one coder only {only_one}; repeated {multi}; matched {len(matched)}")
rows = [
    {"imdb_id": w, "unit": u, "code": c, "coder_1": six(a), "coder_2": six(b), "mode_1": a["mode"], "mode_2": b["mode"]}
    for w, u, c, a, b in matched
]
with (HERE / "reliability.csv").open("w", encoding="utf-8", newline="") as out:
    writer = csv.DictWriter(out, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
side = [(a["answer"], b["answer"]) for *_, a, b in matched]
print("answer: agreement %.3f kappa %.3f" % kappa(side))
same_pole = [(a["other"]["remainder"], b["other"]["remainder"]) for *_, a, b in matched if a["answer"] == b["answer"] and a["answer"].startswith("pole")]
print(f"remainder, same pole (n={len(same_pole)}): agreement %.3f kappa %.3f" % kappa(same_pole), collections.Counter(same_pole))
print("mode: agreement %.3f kappa %.3f" % kappa([(a["mode"], b["mode"]) for *_, a, b in matched]))
for value in ("compromise", "open", "tragic"):
    n1, n2 = sum(a == value for a, _ in side), sum(b == value for _, b in side)
    n12 = sum(a == b == value for a, b in side)
    print(value, "coder1", n1, "coder2", n2, "both", n12, "the other coder said", collections.Counter(b if a == value else a for a, b in side if (a == value) != (b == value)))
