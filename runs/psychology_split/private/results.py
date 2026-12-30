"""Results of the main round: how each kind of psychological act is portrayed, and the kinds of one work against each other.
Reads main/ (coders' answers), the settled portrayals of psychology (runs/shared/codings) and the settled table of the psychiatry split, which is only compared.
Where no third reader was called, the sorting of the acts is the first coder's: the last column of paired.csv depends on it (the values do not).
Writes private/results/settled.csv, counts.csv, paired.csv and against_psychiatry.csv. Prints the tables; keep them with
Run: uv run runs/psychology_split/private/results.py > runs/psychology_split/private/results/output.txt"""

import csv
import itertools
import json
import math
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
from check import KINDS

RUN, OUT = HERE.parent / "main", HERE / "results"
VALUES = ("negative", "mixed", "neutral", "positive")
RANK = {"negative": 0, "mixed": 1, "neutral": 1, "positive": 2}  # mixed and neutral on one level, as in the other comparisons


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def choose_settled(first, second, third):
    """The third reader's answer where there is one, else the first coder's. third is a list of none or one."""
    agreed = [k for k in KINDS if first[k]["value"] == second[k]["value"]]
    assert len(third) == (len(agreed) < len(KINDS)), "a third reader is needed exactly where a value differs"
    if not third:
        return first
    assert all(third[0][k]["value"] == first[k]["value"] for k in agreed), "the third reader changed an agreed value"
    return third[0]


def compare_pair(value, a, b):
    """Over the works with a portrayal of both kinds: works, a better, level, b better, a negative, b negative."""
    ids = [i for i in value if value[i][a] in VALUES and value[i][b] in VALUES]
    first, second = [RANK[value[i][a]] for i in ids], [RANK[value[i][b]] for i in ids]
    better = [x > y for x, y in zip(first, second, strict=True)]
    worse = [x < y for x, y in zip(first, second, strict=True)]
    return len(ids), sum(better), len(ids) - sum(better) - sum(worse), sum(worse), first.count(0), second.count(0)


def select_only_care(value):
    """Works that show care and none of the other kinds."""
    return [i for i in value if value[i]["care"] in VALUES and all(value[i][k] == "not_shown" for k in KINDS[1:])]


def read_settled():
    """One answer per work: the third reader's where there is one, else the first coder's, whose values both coders gave."""
    settled = {}
    for batch, ids in read_json(RUN / "batches.json").items():
        for i in ids:
            third = [read_json(p) for p in (RUN / "coders").glob(f"split-t*/{i}.json")]
            first, second = (read_json(RUN / f"coders/split-{batch}-c{c}/{i}.json") for c in "12")
            settled[i] = (choose_settled(first, second, third), "yes" if third else "no")
    return settled


def read_works(ids):
    """Title, year and the settled portrayal of psychology of each work."""
    with (HERE / "main_works.csv").open(encoding="utf-8") as handle:
        drawn = {r["imdb_id"]: r for r in csv.DictReader(handle)}
    assert set(drawn) == set(ids)
    works = {}
    for i in ids:
        folder = ROOT / "runs/shared/codings" / i
        portrayals = [p["value"] for p in read_json(folder / "judgements.json")["portrayal"] if p["field"] == "psychological"]
        assert len(portrayals) <= 1, i
        works[i] = {"title": drawn[i]["title"], "year": drawn[i]["year"], "portrayal": portrayals[0] if portrayals else "not_judged"}
    return works


def join_care(row, choose):
    """One value for care and imposed care: the worse (choose=min) or the better (max) of those shown.
    A tie of mixed and neutral keeps the value of care; cannot_tell only when no kind has a value."""
    given = [row[k] for k in ("care", "imposed_care")]
    shown = [v for v in given if v in VALUES]
    if shown:
        return choose(shown, key=RANK.get)
    return "cannot_tell" if "cannot_tell" in given else "not_shown"


def make_field_rows(field, data):
    """Rows for one field: psychology or psychiatry as a whole, each kind, and care of either kind. data: id -> row with "whole" and the kinds."""
    groups = [("as a whole, settled before", [r["whole"] for r in data.values()])]
    groups += [(k, [r[k] for r in data.values()]) for k in KINDS]
    groups += [("care of either kind, the worse value", [join_care(r, min) for r in data.values()])]
    groups += [("care of either kind, the better value", [join_care(r, max) for r in data.values()])]
    both = [r for r in data.values() if r["care"] in VALUES and r["imposed_care"] in VALUES]
    one = [r for r in data.values() if (r["care"] in VALUES) != (r["imposed_care"] in VALUES)]
    groups += [("care of either kind, works with only one of them", [join_care(r, min) for r in one])]
    untold = {name: values.count("cannot_tell") for name, values in groups if "cannot_tell" in values}
    print(field, len(data), "works | both kinds of care:", len(both), "| cannot tell:", untold)
    return [(field, *describe(name, [v for v in values if v in VALUES])) for name, values in groups]


def compare_fields(value, works):
    """The same groups of works in psychiatry and in psychology."""
    with (ROOT / "runs/psychiatry_split/private/results/settled.csv").open(encoding="utf-8") as handle:
        psychiatry = {r["imdb_id"]: r | {"whole": r["psychiatry_before"]} for r in csv.DictReader(handle)}
    psychology = {i: row | {"whole": works[i]["portrayal"]} for i, row in value.items()}
    print("works in both splits:", sorted(set(psychiatry) & set(psychology)))
    rows = make_field_rows("psychiatry", psychiatry) + make_field_rows("psychology", psychology)
    write("against_psychiatry.csv", ("field", "group", "works", *VALUES, "pct_negative", "ci_negative", "pct_positive", "ci_positive"), rows)
    for row in rows:
        print(*row, sep=" | ")


def calc_wilson(x, n, z=1.96):
    middle, half = (x / n + z * z / (2 * n)) / (1 + z * z / n), z * math.sqrt(x / n * (1 - x / n) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return round(100 * (middle - half)), round(100 * (middle + half))


def describe(name, values):
    counts, n = Counter(values), len(values)
    assert set(counts) <= set(VALUES), counts
    if not n:
        return (name, 0, 0, 0, 0, 0, "-", "-", "-", "-")
    ranges = [f"{a}-{b}" for a, b in (calc_wilson(counts[v], n) for v in ("negative", "positive"))]
    return (name, n, *(counts[v] for v in VALUES), round(100 * counts["negative"] / n), ranges[0], round(100 * counts["positive"] / n), ranges[1])


def write(name, header, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)


def main():
    OUT.mkdir(exist_ok=True)
    settled = read_settled()
    works = read_works(settled)
    value = {i: {k: a[k]["value"] for k in KINDS} for i, (a, _) in settled.items()}
    untold = {k: [i for i in value if value[i][k] == "cannot_tell"] for k in KINDS}
    print("cannot tell:", {k: len(v) for k, v in untold.items()}, "| third reader:", sum(t == "yes" for _, t in settled.values()))
    shown = {k: [i for i in sorted(value) if value[i][k] in VALUES] for k in KINDS}
    rows = [describe("psychology as a whole, settled before", [w["portrayal"] for w in works.values() if w["portrayal"] != "not_judged"])]
    print("psychology not judged as a whole before:", [w["title"] for w in works.values() if w["portrayal"] == "not_judged"])
    rows += [describe(k, [value[i][k] for i in shown[k]]) for k in KINDS]
    any_care = [i for i in works if value[i]["care"] != "not_shown" or value[i]["imposed_care"] != "not_shown"]
    only = select_only_care(value)
    rows += [describe("care, in works with no other kind", [value[i]["care"] for i in only])]
    rows += [describe("care, in works with another kind", [value[i]["care"] for i in shown["care"] if i not in only])]
    for whole in VALUES:
        ids = [i for i in shown["care"] if works[i]["portrayal"] == whole]
        rows += [describe(f"care, in works whose psychology was {whole}", [value[i]["care"] for i in ids])]
    write("counts.csv", ("group", "works", *VALUES, "pct_negative", "ci_negative", "pct_positive", "ci_positive"), rows)
    for row in rows:
        print(*row, sep=" | ")
    pairs = []
    for a, b in itertools.combinations(KINDS, 2):
        shared = sum(bool(set(answer["acts"][a]) & set(answer["acts"][b])) for answer, _ in settled.values())
        pairs.append((a, b, *compare_pair(value, a, b), shared))
    write("paired.csv", ("first", "second", "works", "first_better", "level", "second_better", "first_negative", "second_negative", "works_sharing_an_act"), pairs)
    for pair in pairs:
        print(*pair, sep=" | ")
    write("settled.csv", ("imdb_id", "title", "year", "psychology_before", *KINDS, "third_reader", *(f"acts_{k}" for k in KINDS)), [(i, works[i]["title"], works[i]["year"], works[i]["portrayal"], *(value[i][k] for k in KINDS), settled[i][1], *("|".join(map(str, settled[i][0]["acts"][k])) or "none" for k in KINDS)) for i in sorted(works)])
    print("works with care or imposed care", len(any_care), "| with neither", len(works) - len(any_care))
    compare_fields(value, works)


if __name__ == "__main__":
    main()
