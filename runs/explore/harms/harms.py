"""Which harms the stories show, in genetics, in treating patients and in medical research (the curator, 2026-12-27).
A storyline shows a harm when an act of the field, or something these acts caused down the chain, harms somebody so.
Prints the tables, writes harms.csv and harms.svg. Run: uv run runs/explore/harms/harms.py"""
import csv
import json
import statistics
import sys
from collections import defaultdict
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "code"))
import research_storylines as R

V1 = ROOT / "results/why_they_fear_us/v1/inputs"
KINDS = (("life", "Death", "somebody dies"), ("body", "Body", "injury, illness, transformation"),
         ("mind", "Mind", "sanity, memory, sense of self"), ("liberty", "Freedom", "locked up, controlled"),
         ("bonds", "Bonds", "family, love, friendship"), ("standing", "Standing", "rights, status, reputation"),
         ("wealth", "Property", "money, goods, work seized"), ("genome", "Genome", "genes altered for the worse"),
         ("reproduction", "Reproduction", "having children"))
FIELDS = (("genetics", "Genetics", "#257de0", "storylines"), ("treating", "Medical treatment", "#00b894", "works"),
          ("research", "Medical research", "#f47230", "works"))


def harms(acts, orders, skip=frozenset()):
    return {d for a in acts if a.order in orders for p in a.patients if p.participant not in skip
            for d, v in p.outcomes if v == "harm"}


def describe(field, imdb_id, unit, title, portrayal, acts, own, narrow):
    """`own`: orders of the field's acts that happened; `narrow`: a stricter choice of them, for the comparisons."""
    made = {p.participant for a in acts if a.order in own for p in a.patients if p.role == "product"}
    direct, later = harms(acts, own), harms(acts, R._find_effects(acts, own))
    return {"field": field, "imdb_id": imdb_id, "unit": unit, "title": title, "portrayal": portrayal, "n_acts": len(own),
            "direct": direct, "all": direct | later, "narrow_n": len(narrow),
            "narrow": harms(acts, narrow | R._find_effects(acts, narrow)),
            "not_made": harms(acts, own | R._find_effects(acts, own), made)}


def medical():
    for work in csv.DictReader((V1 / "medicine.csv").open(encoding="utf-8")):
        if work["portrayal"] in ("not_driving", "not_coded"):
            continue
        folder = R.MEDICAL_CODINGS / work["imdb_id"]
        actions = R._read_actions(folder / "facts.json")
        acts = R._parse_acts(actions, folder / "facts.json")
        field = {"treating": "medical", "research": "medical_research"}[work["activity"]]
        own = frozenset(a["order"] for a in actions if field in R._parse_set(a["field"]) and a["success"] != "stopped")
        people = {p["participant"] for p in json.loads((folder / "derived.json").read_text())["practitioners"] if p["field"] == field}
        narrow = frozenset(a.order for a in acts if a.order in own and a.doers & people)
        yield describe(work["activity"], work["imdb_id"], "not_applicable", work["title"], work["portrayal"], acts, own, narrow)


def genetics():
    tables = V1 / "codings"
    works, units = (R._read_table(tables / f"{n}.csv", ("imdb_id",)) for n in ("works", "units"))
    genetic, trained = R._read_genetic(tables / "actions.csv"), R._read_trained(tables / "participants.csv")
    people = defaultdict(set)
    for p in R._read_table(tables / "practitioners.csv", ("participant",)):
        people[p["imdb_id"], p["unit"]].add(p["participant"])
    for s in R._get_storylines(works, units):
        path = R.CODINGS / s.imdb_id / "facts.json"
        acts = [a for a in R._parse_acts(R._read_actions(path), path) if s.unit in (R.NA, a.unit)]
        who = people[s.imdb_id, s.unit]
        own = [a for a in acts if genetic[s.imdb_id, a.order] and a.happened and a.doers & who]
        narrow = frozenset(a.order for a in own if R._is_research(a, trained[s.imdb_id] & who))
        yield describe("genetics", s.imdb_id, s.unit, s.title, s.portrayal, acts, frozenset(a.order for a in own), narrow)


def share(rows, key, kind):
    return sum(kind in r[key] for r in rows) / len(rows)


def text(x, y, words, size=13, colour="#1d1f23", weight=400, anchor="start"):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{colour}' font-weight='{weight}' "
            f"text-anchor='{anchor}'>{escape(words)}</text>")


def draw(groups):
    left, plot, bar, width, muted = 260, 560, 15, 900, "#5c5e63"
    out = [text(20, 34, "What harms do the stories show?", 20, weight=600),
           text(20, 57, "Share of the stories where the field's acts, or what they lead to, do each kind of harm to somebody.", 13, muted)]
    x = 20
    for key, label, colour, unit in FIELDS:
        words = f"{label} ({len(groups[key])} {unit})"
        out += [f"<rect x='{x}' y='76' width='13' height='13' rx='2' fill='{colour}'/>", text(x + 19, 87, words)]
        x += 50 + 7 * len(words)
    out += [f"<rect x='20' y='100' width='13' height='13' rx='2' fill='{muted}'/>", text(39, 111, "done by the field's own acts", 12, muted),
            f"<rect x='220' y='100' width='13' height='13' rx='2' fill='{muted}' opacity='0.4'/>", text(239, 111, "only in what followed from them", 12, muted)]
    y, top = 134, 128
    marks = []
    for kind, label, note in KINDS:
        marks += [text(20, y + 20, label, 14, weight=600), text(20, y + 37, note, 11.5, muted)]
        for key, name, colour, _ in FIELDS:
            rows = groups[key]
            direct, total = share(rows, "direct", kind), share(rows, "all", kind)
            tip = escape(f"{label}, {name}: {total:.0%}; by the field's own acts {direct:.0%}")
            marks.append(f"<g><title>{tip}</title><rect x='{left}' y='{y}' width='{direct * plot:.1f}' height='{bar}' fill='{colour}'/>"
                         f"<rect x='{left + direct * plot:.1f}' y='{y}' width='{(total - direct) * plot:.1f}' height='{bar}' fill='{colour}' opacity='0.4'/></g>")
            marks.append(text(left + total * plot + 6, y + 12, f"{total:.0%}", 11.5))
            y += bar + 2
        y += 14
    grid = [f"<line x1='{left + g * plot}' x2='{left + g * plot}' y1='{top}' y2='{y - 8}' stroke='#dcdcd8'/>" for g in (0, .25, .5, .75, 1)]
    ticks = [text(left + g * plot, y + 6, f"{g:.0%}", 11, muted, anchor="middle") for g in (0, .25, .5, .75, 1)]
    y += 32
    foot = []
    for line in ("A story counts once for each kind of harm it shows, however many people suffer it. Genetics: every storyline where somebody practises it,",
                 "in research or not. An illness's own harm is not the treatment's. Exploratory: not weighted by the draws, not reviewed."):
        foot.append(text(20, y, line, 11, muted))
        y += 16
    return "\n".join([f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{y}' viewBox='0 0 {width} {y}' font-family='system-ui, -apple-system, Segoe UI, sans-serif'>",
                      f"<rect width='{width}' height='{y}' fill='#ffffff'/>", *out, *grid, *marks, *ticks, *foot, "</svg>"]) + "\n"


def main():
    rows = [*genetics(), *medical()]
    print("no act of the field, left out:", {k: sum(r["field"] == k and not r["n_acts"] for r in rows) for k, *_ in FIELDS})
    rows = [r for r in rows if r["n_acts"]]
    groups = {k: [r for r in rows if r["field"] == k] for k, *_ in FIELDS}
    sets = [("all harms", groups, "all"), ("direct", groups, "direct"), ("made beings left out", groups, "not_made"),
            ("genetics: research acts only; medicine: acts of its practitioners only", {k: [r for r in v if r["narrow_n"]] for k, v in groups.items()}, "narrow"),
            ("negative stories", {k: [r for r in v if r["portrayal"] == "negative"] for k, v in groups.items()}, "all"),
            ("stories not negative", {k: [r for r in v if r["portrayal"] != "negative"] for k, v in groups.items()}, "all")]
    for name, chosen, key in sets:
        print(f"\n{name}: " + ", ".join(f"{k} n={len(v)}" for k, v in chosen.items()))
        for kind, *_ in KINDS:
            print(f"  {kind:13}" + "".join(f"{share(v, key, kind):8.0%}" for v in chosen.values()))
        print("  none         " + "".join(f"{sum(not r[key] for r in v) / len(v):8.0%}" for v in chosen.values()))
        print("  mean kinds   " + "".join(f"{statistics.mean(len(r[key]) for r in v):8.1f}" for v in chosen.values()))
    print("median acts of the field:", {k: statistics.median(r["n_acts"] for r in v) for k, v in groups.items()})
    both = {r["imdb_id"] for r in groups["treating"]} & {r["imdb_id"] for r in groups["research"]}
    print("works in both medical groups:", len(both))
    with (HERE / "harms.csv").open("w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(["field", "imdb_id", "unit", "title", "portrayal", "n_acts", "direct", "all"])
        out.writerows([*(r[c] for c in ("field", "imdb_id", "unit", "title", "portrayal", "n_acts")),
                       *("|".join(sorted(r[c])) or "none" for c in ("direct", "all"))] for r in rows)
    (HERE / "harms.svg").write_text(draw(groups), encoding="utf-8")


if __name__ == "__main__":
    main()
