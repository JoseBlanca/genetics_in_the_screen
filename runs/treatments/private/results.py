"""The pilot's results, as fixed in plan.md. Run: uv run runs/treatments/private/results.py. Writes treatments.csv and portrayals.csv beside it.

as_run/ keeps the version that ran with the pilot; this one was corrected after the code review (README.md)."""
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
# Same treatment, but the recipient is in each coder's own words, so the plan's rule cannot pair it. Read by hand after the results.
BY_HAND = {"tt4560970": (("T3", "T3"), ("T4", "T4"))}


def jaccard(a, b):
    return len(set(a) & set(b)) / len(set(a) | set(b)) if set(a) | set(b) else 0.0


def pair(one, two, by_hand=()):
    """[(treatment of one, treatment of two)], one to one, best first, and those left alone. Ties go to the lower ids. by_hand is paired first."""
    def score(a, b):
        shared, who = jaccard(a["orders"], b["orders"]), jaccard(a["recipients"], b["recipients"])
        ok = shared > 0 or not a["orders"] and not b["orders"] and who > 0
        return shared + who if ok else 0.0
    ranked = sorted(((score(a, b), a["id"], b["id"]) for a in one for b in two), key=lambda x: (-x[0], x[1], x[2]))
    left, right, got = {t["id"]: t for t in one}, {t["id"]: t for t in two}, []
    got += [(left.pop(a), right.pop(b)) for a, b in by_hand]
    for s, a, b in ranked:
        if s > 0 and a in left and b in right:
            got.append((left.pop(a), right.pop(b)))
    return got, [*left.values(), *right.values()]


def read(stage, c):
    paths = sorted(RUN.glob(f"coders/{stage}-b*-c{c}/tt*.json"))
    if len({p.stem for p in paths}) != len(paths):
        sys.exit(f"a work is coded twice by {stage} coder {c}")
    return {p.stem: json.loads(p.read_text(encoding="utf-8"))["treatments"] for p in paths}


def work_outcome(ts):
    good, bad = any(t["benefit"] == "yes" for t in ts), any(t["harm"] == "yes" for t in ts)
    return "both" if good and bad else "helps" if good else "harms" if bad else "none"


def work_payer(ts):
    v = {t["others_pay"] for t in ts}
    return next((k for k in ("taken", "unclear", "given") if k in v), "nobody")


def share(k, n):
    return f"{k} of {n} ({100 * k / n:.0f}%)" if n else "none"


def agree(pairs, slot):
    return sum(a[slot] == b[slot] for a, b in pairs), len(pairs)


def criteria(pairs, alone, views):
    """{criterion of the plan: (agreeing, all)}. A pair counts as one treatment, and so does each one left alone."""
    return {"paired": (len(pairs), len(pairs) + alone)} | {s: agree(pairs, s) for s in TESTED} | {"portrayal": agree(views, "value")}


def failed(shares):
    return [name for name, (k, n) in shares.items() if k < BAR * n]


def is_hidden(coded, found):
    """Nothing coded by the rule of R006, and a benefit for both coders."""
    return coded == "none_coded" and all(x in ("helps", "both") for x in found)


def main():
    sys.path.append(str(ROOT / "runs/explore/comparable_care"))
    from common import outcome, payer, works

    with (ROOT / "runs/explore/comparable_care/pilot/sample.csv").open(encoding="utf-8") as h:
        sample = {r["imdb_id"]: r for r in csv.DictReader(h)}
    f, v, ws = [read("facts", c) for c in "12"], [read("view", c) for c in "12"], works()
    empty = set(json.loads((HERE / "view_lists.json").read_text(encoding="utf-8"))["no_treatment"])
    if not f[0].keys() == f[1].keys() == set(sample) or not v[0].keys() == v[1].keys() == set(sample) - empty:
        sys.exit("a work is missing")
    found = {i: pair(f[0][i], f[1][i]) for i in sample}
    by_hand = {i: pair(f[0][i], f[1][i], BY_HAND.get(i, ())) for i in sample}
    views = {i: list(zip(*(sorted(c[i], key=lambda t: t["id"]) for c in v), strict=True)) if i not in empty else [] for i in sample}
    print("AGREEMENT. Unit: the treatment; several come from one work.")
    for field in (*FIELDS, "all"):
        ids = [i for i in sorted(sample) if field in ("all", sample[i]["field"])]
        both = [p for i in ids for p in views[i]]
        for label, source in (("as planned", found), ("with the pairs made by hand", by_hand)):
            if source is by_hand and not any(i in BY_HAND for i in ids):
                continue
            pairs, alone = [p for i in ids for p in source[i][0]], sum(len(source[i][1]) for i in ids)
            shares = criteria(pairs, alone, both)
            print(f"{field}, {label}" + ("" if field == "all" else f": below the bar in {', '.join(failed(shares)) or 'nothing'}"))
            print("    criteria:", " | ".join(f"{s} {share(*x)}" for s, x in shares.items()))
            print("    not criteria:", " | ".join(f"{s} {share(*agree(pairs, s))}" for s in SLOTS if s not in TESTED), "| without cost to others", share(*agree(both, "without_cost_to_others")))
            print("    not criteria: listings paired", share(2 * len(pairs), 2 * len(pairs) + alone), "| harm as yes or not", share(sum((a["harm"] == "yes") == (b["harm"] == "yes") for a, b in pairs), len(pairs)))
            for s in TESTED:
                print(f"    {s} differs:", dict(Counter(tuple(sorted((a[s], b[s]))) for a, b in pairs if a[s] != b[s])))
        print("    portrayal differs:", dict(Counter(tuple(sorted((a["value"], b["value"]))) for a, b in both if a["value"] != b["value"])), "| counts, view coder 1:", dict(Counter(a["value"] for a, _ in both)))
    print("OUTCOME PER WORK: rule of R006, coder 1, coder 2 | payer: coded facts, coder 1, coder 2")
    hidden = 0
    for i, r in sorted(sample.items(), key=lambda x: (x[1]["field"], x[1]["derived_outcome"], x[0])):
        o = [work_outcome(c[i]) for c in f]
        coded = outcome(ws[r["field"], i]["acts"])
        hidden += is_hidden(coded, o)
        print("  ", r["field"], r["title"], "|", coded, *o, "|", payer(ws[r["field"], i]), *(work_payer(c[i]) for c in f))
    print("Works with nothing coded where both coders find a benefit:", hidden, "of", sum(outcome(ws[r["field"], i]["acts"]) == "none_coded" for i, r in sample.items()), "(at most 2 to go on)")
    with (HERE / "treatments.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(("field", "imdb_id", "title", "pair", "coder", "id", "remedy", "recipients", "orders", *SLOTS))
        for i, r in sorted(sample.items()):
            rows = [(str(n), c, t) for n, p in enumerate(by_hand[i][0], 1) for c, t in zip(("c1", "c2"), p, strict=True)]
            rows += [("alone", "c1" if any(t is x for x in f[0][i]) else "c2", t) for t in by_hand[i][1]]
            w.writerows((r["field"], i, r["title"], n, c, t["id"], t["remedy"], "|".join(t["recipients"]), "|".join(map(str, t["orders"])) or "none", *(t[s] for s in SLOTS)) for n, c, t in rows)
    source = json.loads((HERE / "view_lists.json").read_text(encoding="utf-8"))["source"]
    with (HERE / "portrayals.csv").open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(("imdb_id", "list_of_facts_coder", "id", *(f"{k}_view_{c}" for c in ("c1", "c2") for k in ("value", "without_cost_to_others"))))
        w.writerows((i, source[i], a["id"], a["value"], a["without_cost_to_others"], b["value"], b["without_cost_to_others"]) for i in sorted(sample) for a, b in views[i])


if __name__ == "__main__":
    main()
