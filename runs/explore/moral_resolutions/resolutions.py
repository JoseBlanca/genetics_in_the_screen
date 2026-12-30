"""How the v1 stories resolve a tension: every count of the README (R007).

Reads works/codings/*/conflicts.json for the works of v1, v1's tension_storylines.csv and works.csv, the frozen
subtypes_a1.csv and subtypes_a2.csv. Writes entries.csv (one row per tension entry), resolution_by_tension.csv
(three units), resolution_by_mode.csv, subtype_answers.csv and figure.csv, and prints the checks.
Run: uv run runs/explore/moral_resolutions/resolutions.py"""
import collections
import csv
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
V1 = ROOT / "results/why_they_fear_us/v1"
CATS = ["pole_1_loss", "pole_1_no_loss", "pole_2_loss", "pole_2_no_loss", "compromise", "open", "tragic", "no_ending"]
SHORT = {"MT-A1": "natural order / creation", "MT-A2": "veiled / known", "MT-B1": "outsiders / my own", "MT-B2": "one / another",
         "MT-B3": "the one / the many", "MT-C1": "dignity / use", "MT-D1": "others / me", "MT-D2": "protection / freedom",
         "MT-D3": "my family / me", "MT-D4": "tradition / freedom", "MT-E3": "punishment / mercy", "WK": "received / rival knowledge"}


def write(name, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as out:
        w = csv.DictWriter(out, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def cat(answer, remainder):
    return f"{answer}_{'loss' if remainder == 'yes' else 'no_loss'}" if answer.startswith("pole") else answer


works = {r["imdb_id"]: r for r in csv.DictReader((V1 / "inputs/codings/works.csv").open(encoding="utf-8"))}
units = {(r["imdb_id"], r["unit"]): r for r in csv.DictReader((V1 / "inputs/codings/units.csv").open(encoding="utf-8"))}
sub = {r["entry"]: r for n in ("a1", "a2") for r in csv.DictReader((HERE / f"subtypes_{n}.csv").open(encoding="utf-8"))}
entries, one_sided = [], collections.Counter()
for i, work in works.items():
    for n, e in enumerate(json.loads((ROOT / f"works/codings/{i}/conflicts.json").read_text(encoding="utf-8"))["entries"]):
        if e["code"] in ("MV-received_order", "MV-knowledge"):
            one_sided[e["code"], i] += 1
        if not (e["code"].startswith("MT-") or e["code"] == "WK"):
            continue
        rated = (units[i, e["unit"]] if (i, e["unit"]) in units else work)["overall_portrayal"]
        s = sub.get(f"{i}#{n}", {})
        entries.append({"entry": f"{i}#{n}", "imdb_id": i, "title": work["title"], "type": work["type"], "unit": e["unit"], "code": e["code"],
                        "conflict": e["conflict"], "centrality": e["centrality"], "mode": e["mode"], "answer": e["answer"],
                        "remainder": e["other"]["remainder"], "resolution": cat(e["answer"], e["other"]["remainder"]),
                        "pole_1_goods": e["poles"][0]["value"], "pole_2_goods": e["poles"][1]["value"], "rated": "no" if rated == "not_rated" else "yes",
                        "sheet_rules": "before 755ff635" if "755ff635" not in work["rules_version"] else "755ff635",
                        "subtype": s.get("object", s.get("act", "")), "contested": s.get("act", "") if "object" in s else s.get("objection", ""),
                        "ground": s.get("veil", s.get("purpose", "")), "inquiry_part": s.get("inquiry_part", ""), "sure": s.get("sure", "")})
assert len(entries) == 556 and set(sub) == {e["entry"] for e in entries if e["code"] in ("MT-A1", "MT-A2")}

# reconciliation with v1
v1 = {(r["imdb_id"], r["unit"], r["code"]): r["answer"] for r in csv.DictReader((V1 / "tensions/tension_storylines.csv").open(encoding="utf-8"))}
groups = collections.defaultdict(list)
for e in entries:
    groups[e["imdb_id"], e["unit"], e["code"]].append(e)
for e in entries:
    e["v1_answer"] = v1.get((e["imdb_id"], e["unit"], e["code"]), "left_out")
    e["entries_in_pair"] = len(groups[e["imdb_id"], e["unit"], e["code"]])
write("entries.csv", entries)
print("left out", [e["entry"] for e in entries if e["v1_answer"] == "left_out"])
print("pairs with several entries", sum(len(g) > 1 for g in groups.values()), "entries in them", sum(len(g) for g in groups.values() if len(g) > 1))
print("differs", collections.Counter("|".join(sorted(e["answer"] for e in g)) for k, g in groups.items() if v1.get(k) == "differs"))
print("same answer, different remainder", sum(len({e["remainder"] for e in g}) > 1 for k, g in groups.items() if v1.get(k, "").startswith("pole")))
print("works", len({e["imdb_id"] for e in entries}), "not rated entries", sum(e["rated"] == "no" for e in entries), "in works", len({e["imdb_id"] for e in entries if e["rated"] == "no"}))
per = collections.Counter(e["imdb_id"] for e in entries)
print("entries in the ten works with most", sum(n for _, n in per.most_common(10)), per.most_common(5), "series entries", sum(e["type"] == "series" for e in entries))


def shares(rows, unit):
    """Counts by resolution: entries; pairs (one vote split among a pair's entries); works (one vote split)."""
    if unit == "entries":
        keys = [e["entry"] for e in rows]
    elif unit == "storylines":
        keys = [(e["imdb_id"], e["unit"]) for e in rows]
    else:
        keys = [e["imdb_id"] for e in rows]
    size, out = collections.Counter(keys), collections.Counter()
    for e, k in zip(rows, keys, strict=True):
        out[e["resolution"]] += 1 / size[k]
    return out, len(size)


table = []
for code in ["ALL", *sorted(SHORT)]:
    rows = [e for e in entries if code in ("ALL", e["code"])]
    for unit in ("entries", "storylines", "works"):
        c, n = shares(rows, unit)
        table.append({"code": code, "tension": SHORT.get(code, "all"), "unit": unit, "n": n, **{k: f"{c[k]:.1f}" for k in CATS}})
write("resolution_by_tension.csv", table)


def boot(rows, f, seed=20261230, reps=2000):
    """Percentile interval of f(rows), drawing whole works."""
    by = collections.defaultdict(list)
    for e in rows:
        by[e["imdb_id"]].append(e)
    ids, rng, vals = sorted(by), random.Random(seed), []
    for _ in range(reps):
        v = f([e for i in rng.choices(ids, k=len(ids)) for e in by[i]])
        if v is not None:
            vals.append(v)
    vals.sort()
    return vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals))]


def share(rows, a, b=lambda e: True):
    d = [e for e in rows if b(e)]
    return sum(map(a, d)) / len(d) if d else None


pole = lambda e: e["answer"].startswith("pole")
loss = lambda e: e["remainder"] == "yes"
modes = []
for code in ["ALL", *sorted(SHORT)]:
    for mode in ("dilemma", "opposition", "implicit"):
        rows = [e for e in entries if code in ("ALL", e["code"]) and e["mode"] == mode]
        if not rows:
            continue
        c = collections.Counter(e["resolution"] for e in rows)
        lo, hi = boot(rows, lambda r: share(r, loss, pole)) if code == "ALL" else ("", "")
        modes.append({"code": code, "mode": mode, "entries": len(rows), "works": len({e["imdb_id"] for e in rows}), **{k: c[k] for k in CATS},
                      "loss_share_of_sided": f"{share(rows, loss, pole):.2f}" if any(map(pole, rows)) else "none", "low": f"{lo:.2f}" if lo != "" else "", "high": f"{hi:.2f}" if hi != "" else ""})
write("resolution_by_mode.csv", modes)
for m in modes[:3]:
    print(m)
print("sided", sum(map(pole, entries)), "with loss", sum(map(loss, entries)), [round(x, 2) for x in boot(entries, lambda r: share(r, loss, pole))])
# loss by mode inside tensions: weighted by the tension mix of the dilemmas
num = den = 0
for code in SHORT:
    d, o = ([e for e in entries if e["code"] == code and e["mode"] == m and pole(e)] for m in ("dilemma", "opposition"))
    if d and o:
        w = len(d) * len(o) / (len(d) + len(o))
        num, den = num + w * (share(d, loss) - share(o, loss)), den + w
print("dilemma minus opposition, loss share, within tension", round(num / den, 3))
for key in ("sheet_rules", "centrality", "rated", "type"):
    for v in sorted({e[key] for e in entries}):
        rows = [e for e in entries if e[key] == v]
        c = collections.Counter(e["resolution"] for e in rows)
        print(key, v, len(rows), {k: round(c[k] / len(rows), 2) for k in CATS}, "loss|side", round(share(rows, loss, pole), 2))
for side in ("pole_1", "pole_2"):
    print(side, {c: (sum(loss(e) for e in entries if e["code"] == c and e["answer"] == side), sum(e["code"] == c and e["answer"] == side for e in entries)) for c in SHORT})

# subtypes
out = []
for code, axes in (("MT-A2", ("subtype", "contested", "ground")), ("MT-A1", ("subtype", "contested", "ground", "inquiry_part", "mode"))):
    for axis in axes:
        for v in sorted({e[axis] for e in entries if e["code"] == code}):
            for which in ("all", "sure"):
                rows = [e for e in entries if e["code"] == code and e[axis] == v and (which == "all" or e["sure"] == "yes")]
                if rows:
                    c = collections.Counter(e["resolution"] for e in rows)
                    out.append({"code": code, "axis": axis, "value": v, "rows": which, "entries": len(rows), "works": len({e["imdb_id"] for e in rows}), **{k: c[k] for k in CATS}})
write("subtype_answers.csv", out)
for r in out:
    if r["rows"] == "all":
        print(r["code"], r["axis"], r["value"], r["entries"], r["works"], [r[k] for k in CATS])
for code, mv in (("MT-A1", "MV-received_order"), ("MT-A2", "MV-knowledge")):
    t = {e["imdb_id"] for e in entries if e["code"] == code}
    m = {i for c, i in one_sided if c == mv}
    print(code, "works", len(t), mv, "entries", sum(n for (c, _), n in one_sided.items() if c == mv), "works", len(m), "both", len(t & m))
fig = [{"code": c, "tension": SHORT[c], "works": next(r["n"] for r in table if r["code"] == c and r["unit"] == "works"), "entries": sum(e["code"] == c for e in entries),
        **{k: sum(e["code"] == c and e["resolution"] == k for e in entries) for k in CATS}} for c in SHORT]
write("figure.csv", sorted(fig, key=lambda r: -r["entries"]))
