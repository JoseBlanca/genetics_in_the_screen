"""R005 main round: agreement, settled answers and weighted shares, as fixed in plan.md. Written before any answer that counts was read; the exact limits, the rows for answers nobody gave and the derived questions were added after the code review, when the two readings were done and the third was not.
Run: uv run runs/research_views/private/main/compare_main.py again | read | third
  again: the two readers of the six works side by side
  read:  agreement on the 100 works, and the packets of the third reader for the works that differ
  third: settled answers (settled.csv) and shares (shares.csv)"""
import csv
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOP = HERE.parents[1]
sys.path.insert(0, str(TOP))
import build_main
import check_main
from scipy.stats import beta

SEED = 20261252
N_BOOT = 10_000
MAIN = ("main_objection", "main_approval", "harmless_finding")
TRIGGERS = (*MAIN, "finding_out_objection_voiced", "finding_out_objection_backed")
OTHERS = ("holding_objection_voiced", "holding_objection_backed", "finding_out_approval_backed")
QUESTIONS = (*TRIGGERS, *OTHERS)
OPEN = ("unsettled", "disputed")
HOW_OR_USE, KNOWLEDGE = {"means", "making", "later_use"}, {"finding_out", "holding"}
DERIVED = ("finding_out_objection_only_voiced", "holding_objection_only_voiced", "main_objection_group")
POSSIBLE = {
    **dict.fromkeys(("main_objection", "main_approval"), (*sorted(check_main.TARGETS), "none", *OPEN)),
    "harmless_finding": ("approves", "objects", "silent", *OPEN),
    "main_objection_group": ("how_or_use", "knowledge", "other", "none", *OPEN),
}


def has_entry(answer, kind, target, *, backed):
    return any(e["kind"] == kind and target in {e["target"], *e["also"]} and (not backed or e["work"] == "backs") for e in answer["entries"])


def get_answers(answer):
    out = {"main_objection": answer["main_objection"], "main_approval": answer["main_approval"], "harmless_finding": answer["harmless_finding"]["answer"]}
    for q in QUESTIONS[3:]:
        target, kind, level = q.rsplit("_", 2)
        out[q] = "yes" if has_entry(answer, kind, target, backed=level == "backed") else "no"
    return out


def settle(one, two, third):
    """third is None when no third reader was needed; a side question may then still differ, and is `disputed`."""
    if one == two:
        return one
    if third is None:
        return "disputed"
    return third if third in (one, two) else "unsettled"


def derive(settled):
    out = {}
    for target in ("finding_out", "holding"):
        voiced, backed = settled[f"{target}_objection_voiced"], settled[f"{target}_objection_backed"]
        out[f"{target}_objection_only_voiced"] = "disputed" if "disputed" in (voiced, backed) else "yes" if (voiced, backed) == ("yes", "no") else "no"
    m = settled["main_objection"]
    out["main_objection_group"] = "how_or_use" if m in HOW_OR_USE else "knowledge" if m in KNOWLEDGE else m if m in ("none", *OPEN) else "other"
    return out


def calc_kappa(a, b):
    n = len(a)
    same = sum(x == y for x, y in zip(a, b, strict=True)) / n
    chance = sum(a.count(v) * b.count(v) for v in set(a)) / n**2
    return "-" if chance == 1 else f"{(same - chance) / (1 - chance):.2f}"


def calc_share(works, hits):
    """works: (id, cell, cell_frame or None when taken for certain). Weighted share of the frame that is in hits."""
    cells, size, certain = defaultdict(list), {}, []
    for i, cell, n_frame in works:
        if n_frame is None:
            certain.append(i in hits)
        else:
            cells[cell].append(i in hits)
            size[cell] = n_frame
    total = sum(size.values()) + len(certain)
    return (sum(size[c] * sum(v) / len(v) for c, v in cells.items()) + sum(certain)) / total


def calc_exact(works, hits):
    """95%, exact binomial (Clopper-Pearson) on the drawn works as if unweighted, scaled to the frame; the certain works are added as known."""
    drawn, certain = [w for w in works if w[2] is not None], [w for w in works if w[2] is None]
    n, k = len(drawn), sum(i in hits for i, _, _ in drawn)
    low, high = 0 if k == 0 else beta.ppf(0.025, k, n - k + 1), 1 if k == n else beta.ppf(0.975, k + 1, n - k)
    frame, known = sum({c: size for _, c, size in drawn}.values()), sum(i in hits for i, _, _ in certain)
    return tuple(float((x * frame + known) / (frame + len(certain))) for x in (low, high))


def calc_interval(works, hits, seed=SEED, n_boot=N_BOOT):
    """95%: bootstrap within cells. When no drawn work is in hits, or all are, the bootstrap has no width: the exact limits instead."""
    drawn, certain = [w for w in works if w[2] is not None], [w for w in works if w[2] is None]
    if sum(i in hits for i, _, _ in drawn) in (0, len(drawn)):
        return calc_exact(works, hits)
    chance, cells = random.Random(seed), defaultdict(list)
    for w in drawn:
        cells[w[1]].append(w)
    shares = sorted(calc_share([w for c in sorted(cells) for w in chance.choices(cells[c], k=len(cells[c]))] + certain, hits) for _ in range(n_boot))
    return shares[int(0.025 * n_boot)], shares[int(0.975 * n_boot) - 1]


def calc_ratio(works, hits, base, seed=SEED, n_boot=N_BOOT):
    """Weighted share of hits among the works in base (hits within base), with its bootstrap interval."""
    chance, cells = random.Random(seed), defaultdict(list)
    for w in works:
        cells[w[1] if w[2] is not None else ("certain", w[0])].append(w)
    boot = []
    for _ in range(n_boot):
        s = [w for c in sorted(cells) for w in chance.choices(cells[c], k=len(cells[c]))]
        boot.append(calc_share(s, hits) / calc_share(s, base))
    boot.sort()
    return calc_share(works, hits) / calc_share(works, base), boot[int(0.025 * n_boot)], boot[int(0.975 * n_boot) - 1]


def get_cell(r):
    return build_main.get_cell(r)


def make_shares(works, settled, groups=("all", "negative", "mixed", "neutral", "positive")):
    rows = []
    for group in groups:
        chosen = [(i, get_cell(r), None if r["part"] == "certain" else int(r["cell_frame"])) for i, r in works.items() if group in ("all", r["portrayal"])]
        full = {i: settled[i] | derive(settled[i]) for i, _, _ in chosen}
        for q in (*QUESTIONS, *DERIVED):
            possible = POSSIBLE.get(q, ("yes", "no", *OPEN))
            if unknown := {full[i][q] for i in full} - set(possible):
                message = f"{q}: answers outside the sheet: {sorted(unknown)}"
                raise ValueError(message)
            for value in possible:
                hits = {i for i in full if full[i][q] == value}
                rows.append((group, q, value, len(hits), len(chosen), *(f"{100 * x:.1f}" for x in (calc_share(chosen, hits), *calc_interval(chosen, hits), *calc_exact(chosen, hits)))))
    return rows


def read(*stages):
    out = {}
    for stage in stages:
        for p in sorted((TOP / "main/coders").glob(f"{stage}-b*/tt*.json")):
            assert p.stem not in out, p
            out[p.stem] = json.loads(p.read_text(encoding="utf-8"))
    return out


def save(name, header, data):
    with (HERE / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)


def main():
    stage = sys.argv[1]
    if stage not in ("again", "read", "third"):
        message = f"unknown stage {stage}"
        raise ValueError(message)
    with (HERE / "works.csv").open(encoding="utf-8") as h:
        works = {r["imdb_id"]: r for r in csv.DictReader(h)}
    readers = [read(f"again-{c}") if stage == "again" else read(f"again-{c}", f"read-{c}", f"later-{c}") for c in ("c1", "c2")]
    if stage == "again":
        works = {i: works[i] for i in sorted(readers[0])}
        assert len(works) == 6
    assert all(set(r) == set(works) for r in readers), "answers missing"
    one, two = ({i: get_answers(r[i]) for i in works} for r in readers)
    for q in QUESTIONS:
        a, b = [one[i][q] for i in works], [two[i][q] for i in works]
        print(f"{q}: same in {sum(x == y for x, y in zip(a, b, strict=True))} of {len(works)}, kappa {calc_kappa(a, b)}", dict(Counter(a)), dict(Counter(b)))
    differ = [i for i in works if any(one[i][q] != two[i][q] for q in TRIGGERS)]
    print("works that differ:", len(differ))
    if stage == "again":
        for i, r in works.items():
            print(r["title"], "|", *(f"{q}: {one[i][q]} / {two[i][q]};" for q in MAIN))
    if stage == "read":
        size = {i: sum(p.stat().st_size for p in (build_main.RUN / "packets" / i).rglob("*") if p.is_file()) / 1000 for i in differ}
        random.Random(SEED + 1).shuffle(differ)
        print("third readers", build_main.make_agents("third", "sheet_v2_1.md", differ, size, {i: r["title"] for i, r in works.items()}))
    if stage == "third":
        answers = {i: get_answers(a) for i, a in read("third").items()}
        assert set(answers) == set(differ), set(answers) ^ set(differ)
        settled = {i: {q: settle(one[i][q], two[i][q], answers[i][q] if i in answers else None) for q in QUESTIONS} for i in works}
        save("settled.csv", ("imdb_id", "title", "field", "portrayal", "part", *(f"{q}{s}" for q in QUESTIONS for s in ("", "_1", "_2", "_3"))),
             [(i, *(works[i][k] for k in ("title", "field", "portrayal", "part")), *(v for q in QUESTIONS for v in (settled[i][q], one[i][q], two[i][q], answers[i][q] if i in answers else "not_needed"))) for i in works])
        save("shares.csv", ("group", "question", "answer", "n_works", "n_read", "share", "low", "high", "exact_low", "exact_high"), make_shares(works, settled))
        chosen = [(i, get_cell(r), None if r["part"] == "certain" else int(r["cell_frame"])) for i, r in works.items()]
        base = {i for i in works if settled[i]["main_objection"] != "none"}  # an unsettled one has an objection and stays in the base
        hits = {i for i in works if settled[i]["main_objection"] in HOW_OR_USE}
        print(f"means, making or later_use among works with a main objection: {len(hits)} of {len(base)};", " ".join(f"{100 * x:.1f}" for x in calc_ratio(chosen, hits, base)))


if __name__ == "__main__":
    main()
