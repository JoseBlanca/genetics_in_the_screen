"""Exploration: is genetics shown differently from treating patients and from medical research?

Reads the v1 snapshot (genetics, results/why_they_fear_us/v1/inputs/codings), the settled medical works
(runs/shared/codings, runs h and i only) and the two lists (runs/medical/research/lists.json).
Writes CSVs beside this file. Run: uv run runs/explore/genetics_vs_medicine/compare.py

Groups: genetics (every rated storyline of the snapshot); treating (works of the practitioners' list,
judged by `medical`); research (works of the scientists' list, judged by `medical_research`). A work in
both lists counts in both, each time by that activity (decision 8). Plain counts, not weighted by the draws.
People: individuals with training (scientist or clinician) who do the work of the field (not sponsors) and
whom the work judges; each storyline has one vote, shared among its people.
"""

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).parent
SNAP = ROOT / "results/why_they_fear_us/v1/inputs/codings"
MED = ROOT / "runs/shared/codings"
FIELD = {"practitioners": "medical", "scientists": "medical_research"}
NAME = {"practitioners": "treating", "scientists": "research"}
PORTRAYALS = ("positive", "neutral", "mixed", "negative")
FRAMINGS = ("hero", "neutral", "ambivalent", "villain")
NA = "not_applicable"


def table(name):
    with (SNAP / f"{name}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def period(year):
    y = int(re.match(r"\d{4}", str(year))[0])
    return "before 1960" if y < 1960 else "1960-1989" if y < 1990 else "1990-2009" if y < 2010 else "2010 on"


def trained(expertise):
    return bool({"scientist", "clinician"} & set(expertise))


def genetics():
    works = {w["imdb_id"]: w for w in table("works")}
    units = defaultdict(list)
    for u in table("units"):
        units[u["imdb_id"]].append(u)
    he = {t["imdb_id"] for t in table("tags") if t.get("tag") == "human_experimentation" and t.get("value") == "yes"}
    rows = {}
    for i, w in works.items():
        if w["overall_portrayal"] == "not_rated":
            continue
        base = {"group": "genetics", "imdb_id": i, "title": w["title"], "period": period(w["year"]),
                "layer": w["relevance"], "experiment": "yes" if i in he else "no", "people": [],
                "work_portrayal": w["overall_portrayal"], "outcome": w["intervention_outcome"]}
        for u in units[i] or [{"unit": NA, "overall_portrayal": w["overall_portrayal"]}]:
            rows[i, u["unit"]] = base | {"unit": u["unit"], "portrayal": u["overall_portrayal"], "people": []}
    who = {(p["imdb_id"], p["id"]): p for p in table("participants")}
    lost = 0
    for p in table("practitioners"):
        key = p["imdb_id"], p["unit"]
        if key not in rows:
            lost += 1
            continue
        person = who[p["imdb_id"], p["participant"]]
        add_person(rows[key], p, re.split(r"\s*[|,]\s*", person["expertise"]), person["collectivity"])
    print("genetic practitioners outside the rated storylines:", lost)
    return list(rows.values())


def add_person(row, p, expertise, collectivity):
    if trained(expertise) and collectivity == "single" and p["role"] != "sponsor":
        row["people"].append({"id": p["participant"], "framing": p["framing"], "central": p["central"],
                              "clinician": "clinician" in expertise})


def medicine():
    lists = json.loads((ROOT / "runs/medical/research/lists.json").read_text(encoding="utf-8"))
    listed = {(NAME[k], w["imdb_id"]): w for k in FIELD for w in lists[k]}
    # ids corrected in run_i/doubts.md; the list still has the old ones
    fixed = {"tt0884193": "tt0479697", "tt0508899": "tt0096783"}
    listed = {(g, fixed.get(i, i)): w for (g, i), w in listed.items()}
    rows, everything, both, out = [], [], [], []
    for d in sorted(MED.iterdir()):
        read = lambda n, d=d: json.loads((d / f"{n}.json").read_text(encoding="utf-8"))
        if read("meta")["run"][-1] not in "hi":
            continue
        derived, facts, tags, scope = read("derived"), read("facts"), read("tags")["tags"], read("scope")
        by = {b["field"]: b for b in derived["by_field"]}
        who = {p["id"]: p for p in facts["participants"]}
        layer = {f["field"]: f["relevance"] for f in scope["fields"]}
        if "genetic" in by:
            for f in FIELD.values():
                if f in by:
                    both.append((d.name, f, by["genetic"]["portrayal"], by[f]["portrayal"]))
        for k, field in FIELD.items():
            g, w = NAME[k], listed.get((NAME[k], d.name))
            if field not in by:
                if w:
                    out.append((g, d.name, facts["title"]))
                continue
            row = {"group": g, "imdb_id": d.name, "unit": NA, "title": facts["title"],
                   "period": w["period"] if w else NA, "layer": layer[field],
                   "experiment": tags["human_experimentation"], "portrayal": by[field]["portrayal"],
                   "work_portrayal": by[field]["portrayal"], "outcome": by[field]["intervention_outcome"], "people": [],
                   "genetic": "yes" if "genetic" in by else "no", "other": "medical_research" in by and "medical" in by,
                   "enhance": w["changes_healthy_people"] if w else NA}
            for p in derived["practitioners"]:
                if p["field"] == field:
                    add_person(row, p, who[p["participant"]]["expertise"], who[p["participant"]]["collectivity"])
            everything.append(row)
            if w:
                rows.append(row)
    print("listed but the field does not drive the settled coding:", out)
    print("listed, never coded:", sorted((g, i) for g, i in listed if not (MED / i).exists()))
    return rows, everything, both


RESULTS = []


def report(cut, rows, key, values):
    c = Counter(r[key] for r in rows)
    n = sum(c[v] for v in values)
    left = {k: v for k, v in c.items() if k not in values}
    if n:
        print(f"{cut:58} n={n:4} " + "  ".join(f"{v} {c[v]:3} ({100 * c[v] / n:3.0f}%)" for v in values), left or "")
        RESULTS.extend({"cut": cut, "question": key, "value": v, "count": c[v], "n": n, "share": f"{c[v] / n:.3f}"} for v in values)


def people(cut, rows, keep=lambda p: True):
    votes, n, heads, raw = Counter(), 0, 0, Counter()
    for r in rows:
        f = [p["framing"] for p in r["people"] if p["framing"] in FRAMINGS and keep(p)]
        if f:
            n, heads = n + 1, heads + len(f)
            raw.update(f)
            for x in f:
                votes[x] += 1 / len(f)
    if n:
        print(f"{cut:58} works={n:4} people={heads:4} " + "  ".join(f"{v} {100 * votes[v] / n:3.0f}%" for v in FRAMINGS), dict(raw))
        RESULTS.extend({"cut": cut, "question": "person", "value": v, "count": raw[v], "n": n, "share": f"{votes[v] / n:.3f}"} for v in FRAMINGS)


def main():
    med, everything, both = medicine()
    groups = {"genetics": genetics(), "treating": [r for r in med if r["group"] == "treating"],
              "research": [r for r in med if r["group"] == "research"]}
    print("\nPORTRAYAL")
    for g, rows in groups.items():
        report(g, rows, "portrayal", PORTRAYALS)
    whole = list({r["imdb_id"]: r for r in groups["genetics"]}.values())
    report("genetics, one per work", whole, "work_portrayal", PORTRAYALS)
    for g in ("treating", "research"):
        report(f"{g}, every work with it", [r for r in everything if r["group"] == g], "portrayal", PORTRAYALS)
        report(f"{g}, no genetics in the work", [r for r in groups[g] if r["genetic"] == "no"], "portrayal", PORTRAYALS)
        report(f"{g}, only that activity", [r for r in groups[g] if not r["other"]], "portrayal", PORTRAYALS)
    report("research, without enhancing the healthy", [r for r in groups["research"] if r["enhance"] != "yes"], "portrayal", PORTRAYALS)
    print("\nOUTCOME, one per work")
    for g, rows in (groups | {"genetics": whole}).items():
        report(g, rows, "outcome", PORTRAYALS)
    for key, vals in (("layer", ("central", "relevant")), ("period", ("before 1960", "1960-1989", "1990-2009", "2010 on")), ("experiment", ("yes", "no"))):
        print("\nBY", key)
        for v in vals:
            # the experiment tag is of the whole series, so genetics has one row per work there
            for g, rows in (groups | ({"genetics": whole} if key == "experiment" else {})).items():
                report(f"{g}, {key} {v}", [r for r in rows if r[key] == v], "work_portrayal" if key == "experiment" else "portrayal", PORTRAYALS)
    ordinary = [r for r in groups["research"] if r["enhance"] != "yes" and r["experiment"] == "no"]
    report("research, no enhancing, all consenting", ordinary, "portrayal", PORTRAYALS)
    report("  the same, no genetics in the work", [r for r in ordinary if r["genetic"] == "no"], "portrayal", PORTRAYALS)
    report("research, enhancing the healthy", [r for r in groups["research"] if r["enhance"] == "yes"], "portrayal", PORTRAYALS)
    print("\nPEOPLE")
    for g, rows in groups.items():
        people(g, rows)
        people(f"{g}, central people", rows, lambda p: p["central"] == "yes")
        people(f"{g}, clinicians", rows, lambda p: p["clinician"])
        people(f"{g}, no people experimented on without consent", [r for r in rows if r["experiment"] == "no"])
        people(f"{g}, experimented on without consent", [r for r in rows if r["experiment"] == "yes"])
    print("\nGOOD PEOPLE, BAD SCIENCE: negative storylines with a judged person, and with a hero")
    for g, rows in groups.items():
        neg = [r for r in rows if r["portrayal"] == "negative"]
        hero = [r for r in neg if any(p["framing"] == "hero" for p in r["people"])]
        print(g, len(neg), "negative; with a hero", len(hero))
    print("\nSAME WORK, genetics against the medical activity")
    for f in FIELD.values():
        pairs = [(a, b) for _, x, a, b in both if x == f]
        worse = sum(PORTRAYALS.index(a) > PORTRAYALS.index(b) for a, b in pairs)
        better = sum(PORTRAYALS.index(a) < PORTRAYALS.index(b) for a, b in pairs)
        print(f, "works", len(pairs), "genetics worse", worse, "same", len(pairs) - worse - better, "genetics better", better)
    print("\nWARNINGS, share of works with each (tags-only genetics works left out)")
    found = defaultdict(set)
    for x in table("warnings"):
        found[x["warning"]].add(x["imdb_id"])
    gen = {r["imdb_id"] for r in groups["genetics"]}
    med_w = {}
    for g, f in (("treating", "medical"), ("research", "medical_research")):
        med_w[g] = {r["imdb_id"]: {e["warning"] for e in json.loads((MED / r["imdb_id"] / "warnings.json").read_text(encoding="utf-8"))["entries"] if f in e["field"]} for r in groups[g]}
    any_gen = set().union(*found.values()) & gen
    line = {"any": (len(any_gen) / len(gen), *(sum(bool(s) for s in m.values()) / len(m) for m in med_w.values()))}
    for code in sorted(set(found) | {c for m in med_w.values() for s in m.values() for c in s}):
        line[code] = (len(found[code] & gen) / len(gen), *(sum(code in s for s in m.values()) / len(m) for m in med_w.values()))
    for code, shares in line.items():
        if max(shares) >= 0.07:
            print(f"{code:6}", "  ".join(f"{100 * s:3.0f}%" for s in shares))
        RESULTS.extend({"cut": g, "question": "warning", "value": code, "count": round(s * n), "n": n, "share": f"{s:.3f}"} for g, s, n in zip(groups, shares, (len(gen), *(len(m) for m in med_w.values())), strict=True))
    with (OUT / "shares.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(RESULTS[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(RESULTS)
    with (OUT / "storylines.csv").open("w", encoding="utf-8", newline="") as f:
        cols = ["group", "imdb_id", "unit", "title", "period", "layer", "experiment", "portrayal", "outcome", "framings"]
        w = csv.DictWriter(f, cols, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(r | {"framings": "|".join(p["framing"] for p in r["people"])} for g in groups.values() for r in g)


if __name__ == "__main__":
    main()
