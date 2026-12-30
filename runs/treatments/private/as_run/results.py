"""The pilot's results, as fixed in plan.md. Run: uv run runs/treatments/private/results.py. Writes treatments.csv beside it."""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUN = HERE.parent / "pilot"
FIELDS = ("medicine", "psychology", "psychiatry", "genetics")
TESTED = ("benefit", "harm", "others_pay")
SLOTS = ("given", *TESTED, "lasts", "stance", "familiar", "weight")
BAR = 0.8  # Proposed to the curator, a guess.


def jaccard(a, b):
    return len(set(a) & set(b)) / len(set(a) | set(b)) if set(a) | set(b) else 0.0


def pair(one, two):
    """[(treatment of one, treatment of two)], one to one, best first, and those left alone."""
    def score(a, b):
        shared, who = jaccard(a["orders"], b["orders"]), jaccard(a["recipients"], b["recipients"])
        ok = shared > 0 or not a["orders"] and not b["orders"] and who > 0
        return shared + who if ok else 0.0
    ranked = sorted(((score(a, b), a["id"], b["id"]) for a in one for b in two), key=lambda x: (-x[0], x[1], x[2]))
    left, right, got = {t["id"]: t for t in one}, {t["id"]: t for t in two}, []
    for s, a, b in ranked:
        if s > 0 and a in left and b in right:
            got.append((left.pop(a), right.pop(b)))
    return got, [*left.values(), *right.values()]


def read(stage, c):
    return {p.stem: json.loads(p.read_text(encoding="utf-8"))["treatments"] for p in RUN.glob(f"coders/{stage}-b*-c{c}/tt*.json")}


def work_outcome(ts):
    good, bad = any(t["benefit"] == "yes" for t in ts), any(t["harm"] == "yes" for t in ts)
    return "both" if good and bad else "helps" if good else "harms" if bad else "none"


def work_payer(ts):
    v = {t["others_pay"] for t in ts}
    return next((k for k in ("taken", "unclear", "given") if k in v), "nobody")


def share(k, n):
    return f"{k} of {n} ({100 * k / n:.0f}%{'' if k >= BAR * n else ', BELOW'})" if n else "none"


def main():
    sys.path.append(str(ROOT / "runs/explore/comparable_care"))
    from common import payer, works

    with (ROOT / "runs/explore/comparable_care/pilot/sample.csv").open(encoding="utf-8") as h:
        sample = {r["imdb_id"]: r for r in csv.DictReader(h)}
    f, v, ws = [read("facts", c) for c in "12"], [read("view", c) for c in "12"], works()
    empty = set(json.loads((HERE / "view_lists.json").read_text(encoding="utf-8"))["no_treatment"])
    if not f[0].keys() == f[1].keys() == set(sample) or not v[0].keys() == v[1].keys() == set(sample) - empty:
        sys.exit("a work is missing")
    found = {i: pair(f[0][i], f[1][i]) for i in sample}
    print("AGREEMENT")
    for field in (*FIELDS, "all"):
        ids = [i for i in sorted(sample) if field in ("all", sample[i]["field"])]
        pairs, alone = [p for i in ids for p in found[i][0]], sum(len(found[i][1]) for i in ids)
        print(field, "| paired", share(len(pairs), len(pairs) + alone))
        print("   ", " | ".join(f"{s} {share(sum(a[s] == b[s] for a, b in pairs), len(pairs))}" for s in SLOTS))
        both = [(a, b) for i in ids if i not in empty for a, b in zip(sorted(v[0][i], key=lambda t: t["id"]), sorted(v[1][i], key=lambda t: t["id"]), strict=True)]
        print("    portrayal", share(sum(a["value"] == b["value"] for a, b in both), len(both)), "| without cost to others", share(sum(a["without_cost_to_others"] == b["without_cost_to_others"] for a, b in both), len(both)))
        print("    portrayal differs:", dict(Counter(tuple(sorted((a["value"], b["value"]))) for a, b in both if a["value"] != b["value"])), "| counts, coder 1:", dict(Counter(a["value"] for a, _ in both)))
        for s in TESTED:
            print(f"    {s} differs:", dict(Counter(tuple(sorted((a[s], b[s]))) for a, b in pairs if a[s] != b[s])))
    print("OUTCOME PER WORK: rule of R006, coder 1, coder 2 | payer: coded facts, coder 1, coder 2")
    hidden = 0
    for i, r in sorted(sample.items(), key=lambda x: (x[1]["field"], x[1]["derived_outcome"], x[0])):
        o = [work_outcome(c[i]) for c in f]
        hidden += r["derived_outcome"] == "none_coded" and all(x in ("helps", "both") for x in o)
        print("  ", r["field"], r["title"], "|", r["derived_outcome"], *o, "|", payer(ws[r["field"], i]), *(work_payer(c[i]) for c in f))
    print("Works with nothing coded where both coders find a benefit:", hidden, "of", sum(r["derived_outcome"] == "none_coded" for r in sample.values()), "(at most 2 to go on)")
    with (HERE / "treatments.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(("field", "imdb_id", "title", "pair", "coder", "id", "remedy", "recipients", "orders", *SLOTS))
        for i, r in sorted(sample.items()):
            rows = [(str(n), c, t) for n, p in enumerate(found[i][0], 1) for c, t in zip(("c1", "c2"), p, strict=True)]
            rows += [("alone", "c1" if any(t is x for x in f[0][i]) else "c2", t) for t in found[i][1]]
            w.writerows((r["field"], i, r["title"], n, c, t["id"], t["remedy"], "|".join(t["recipients"]), "|".join(map(str, t["orders"])) or "none", *(t[s] for s in SLOTS)) for n, c, t in rows)


if __name__ == "__main__":
    main()
