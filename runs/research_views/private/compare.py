"""R005 pilot: agreement, known cases and events against R003, as fixed in plan.md. Written before any answer existed.
Run: uv run runs/research_views/private/compare.py [third]   (third: also make the packets of the third reader for the works that differ)
Writes compare.csv and events.csv beside it."""
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import build

EXPECTED = {
    "tt0386741": ("objection", {"holding", "finding_out", "telling"}), "tt1920846": ("objection", {"finding_out"}), "tt0050718": ("objection", {"finding_out", "holding", "telling"}),
    "tt0113682": ("objection", {"telling", "holding", "finding_out"}), "tt0058468": ("objection", {"holding", "telling", "finding_out"}),
    "tt2903538": ("approval", {"finding_out"}), "tt8908432": ("approval", {"finding_out"}), "tt0063442": ("approval", {"finding_out", "telling"}),
}
EVENTS = {"subjects_hurt": "harm_subject", "without_agreement": "violated", "others_hurt_later": "harm_later", "animals_hurt": "harm_animal", "researcher_hurt": "harm_researcher"}
ANSWERS = ("main_objection", "main_approval", "harmless_finding")


def rows(p):
    with (ROOT / p).open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def read(stage):
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (HERE.parent / "pilot/coders").glob(f"{stage}-b*/tt*.json")}


def get(d, key):
    return d[key]["answer"] if key == "harmless_finding" else d[key]


def is_found(d, i):
    kind, targets = EXPECTED[i]
    return any(e["kind"] == kind and {e["target"], *e["also"]} & targets for e in d["entries"])


def kappa(a, b):
    n = len(a)
    same, chance = sum(x == y for x, y in zip(a, b, strict=True)) / n, sum(a.count(v) * b.count(v) for v in set(a)) / n**2
    return "-" if chance == 1 else f"{(same - chance) / (1 - chance):.2f}"


def save(name, header, data):
    with (HERE / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)


def main():
    works = {r["imdb_id"]: r for r in rows("runs/research_views/private/works.csv")}
    one, two, events, third = read("reasons-c1"), read("reasons-c2"), read("events-c1"), read("third")
    assert set(one) == set(two) == set(events) == set(works), "answers missing"
    ids = list(works)
    for key in ANSWERS:
        a, b = [get(one[i], key) for i in ids], [get(two[i], key) for i in ids]
        print(f"{key}: same in {sum(x == y for x, y in zip(a, b, strict=True))} of {len(ids)}, kappa {kappa(a, b)}", Counter(a), Counter(b))
    for kind in ("objection", "approval"):
        known = [i for i in EXPECTED if EXPECTED[i][0] == kind]
        print(f"known {kind}s found by both: {sum(is_found(one[i], i) and is_found(two[i], i) for i in known)} of {len(known)}; by either: {sum(is_found(one[i], i) or is_found(two[i], i) for i in known)}")
    differ = [i for i in ids if any(get(one[i], k) != get(two[i], k) for k in ANSWERS)]
    print("works that differ:", len(differ), "| settled by a third:", sum(i in third for i in differ))
    save("compare.csv", ("imdb_id", "title", "set", "known", "found_1", "found_2", *(f"{k}_{n}" for k in ANSWERS for n in (1, 2, "third"))),
         [(i, works[i]["title"], works[i]["set"], EXPECTED[i][0] if i in EXPECTED else "not_applicable", *((("yes" if is_found(d[i], i) else "no") for d in (one, two)) if i in EXPECTED else ("not_applicable",) * 2),
           *(v for k in ANSWERS for v in (get(one[i], k), get(two[i], k), get(third[i], k) if i in third else "not_needed" if i not in differ else "pending"))) for i in ids])
    coded = {}
    for r in rows("runs/explore/why_research_negative/cases.csv"):
        field = "mind" if r["field"].startswith("psych") else r["field"]
        if r["imdb_id"] in works and works[r["imdb_id"]]["field"] == field:
            coded[r["imdb_id"]] = r
    out = [(i, works[i]["title"], q, events[i]["answers"][q]["answer"], coded[i][c], events[i]["answers"][q]["evidence"]) for i in ids if i in coded for q, c in EVENTS.items()]
    save("events.csv", ("imdb_id", "title", "question", "new", "settled", "evidence"), out)
    for q in EVENTS:
        print(q, "new/settled:", dict(Counter((o[3], o[4]) for o in out if o[2] == q)))
    if sys.argv[1:] == ["third"]:
        size = {i: sum(p.stat().st_size for p in (build.RUN / "packets" / i).rglob("*") if p.is_file()) / 1000 for i in differ}
        random.Random(build.SEED + 2).shuffle(differ)
        print("third readers", build.make_agents("third", "sheet_reasons_1.md", differ, size, {i: works[i]["title"] for i in works}))


if __name__ == "__main__":
    main()
