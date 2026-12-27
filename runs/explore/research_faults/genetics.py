"""The comparison of faults.py on genetics: by the same faults, is genetics still shown worse than medical research?

Genetics: the rated storylines of the v1 snapshot; the causes between acts from works/codings (the snapshot has none).
Its own acts are the genetic acts that happened and that a coded practitioner of the storyline does or orders (acts of
others on mutants or clones are left out). `research`: the storylines where someone trained does such an act that is
experimental, seeks to know, or creates or modifies. Otherwise the definitions of faults.py. Writes genetics_storylines.csv.

Run: uv run runs/explore/research_faults/genetics.py
"""
import contextlib, csv, io, json, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.argv = sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):
    import faults as F

SNAP = F.ROOT / "results/why_they_fear_us/v1/inputs/codings"
VIOLATED = F.VIOLATED | {"proxy_deceived"}


def table(name):
    with (SNAP / f"{name}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split(cell):
    return {x.strip() for x in cell.replace(",", "|").split("|")} - {"none", "", "not_applicable"}


def group(rows, *keys):
    out = defaultdict(list)
    for r in rows:
        out[tuple(r[k] for k in keys)].append(r)
    return out


works = {w["imdb_id"]: w for w in table("works")}
actions, patients = group(table("actions"), "imdb_id"), group(table("patients"), "imdb_id", "order")
practitioners = group(table("practitioners"), "imdb_id", "unit")
trained = {(p["imdb_id"], p["id"]) for p in table("participants") if split(p["expertise"]) & {"scientist", "clinician"}}
units = group(table("units"), "imdb_id")


def describe(i, unit, portrayal):
    who = {p["participant"] for p in practitioners[i, unit]}
    acts = {a["order"]: a for a in actions[i,] if unit in ("not_applicable", *a["unit"].split("|"))}
    causes = {str(a["order"]): {str(c) for c in a["caused_by"]} for a in
              json.loads((F.ROOT / "works/codings" / i / "facts.json").read_text(encoding="utf-8"))["actions"]}
    doers = {o: split(a["agents"]) | split(a["instigator"]) for o, a in acts.items()}
    own = {o for o, a in acts.items() if a["genetic"] == "yes" and a["success"] != "stopped" and doers[o] & who}
    if not own:
        return None
    after = set(own)
    while new := {o for o in acts if o not in after and causes[o] & after}:
        after |= new
    out = lambda p: [x.split(":") for x in p["outcomes"].split("|") if ":" in x]
    hurt = lambda p, v: any(d in F.BODILY and val == v for d, val in out(p))
    consent, subjects, self_exp, subject_harm = set(), set(), False, False
    for o in own:
        for p in patients[i, o]:
            if p["patient"] in split(acts[o]["agents"]) and p["role"] == "affected" and acts[o]["act"] in {"use", "modify"}:
                self_exp = True
            elif p["consent"] not in {"not_applicable", "not_stated"}:
                consent.add(p["consent"])
            if p["role"] in {"affected", "source", "product"}:
                subjects.add(p["patient"])
                subject_harm |= p["role"] != "product" and hurt(p, "harm")
    later = [p for o in after - own for p in patients[i, o]]
    others = any(hurt(p, "harm") and p["patient"] not in subjects for p in later)
    benefit = any(hurt(p, "benefit") for o in after for p in patients[i, o])
    aims = {x for p in practitioners[i, unit] for x in split(p["research_purpose"])}
    research = any(any((i, d) in trained for d in doers[o] & who) and (acts[o]["experimental"] == "yes"
                   or "know" in split(acts[o]["purpose"]) or acts[o]["act"] in {"create", "modify"}) for o in own)
    return {"imdb_id": i, "unit": unit, "title": works[i]["title"], "portrayal": portrayal, "research": "yes" if research else "no",
            "wrong": "violated" if consent & VIOLATED else "not violated",
            "harm": "harm" if subject_harm or others else "no harm",
            "good_aim": "helping" if "benevolent" in aims else "no helping", "benefit": "yes" if benefit else "no",
            "consents": "|".join(sorted(consent))}


rows, left = [], Counter()
for i, w in works.items():
    if w["overall_portrayal"] == "not_rated":
        continue
    for unit, portrayal in [(u["unit"], u["overall_portrayal"]) for u in units[i,]] or [("not_applicable", w["overall_portrayal"])]:
        r = describe(i, unit, portrayal)
        if r:
            rows.append(r)
        else:
            left[portrayal] += 1
print("storylines with no genetic act by a practitioner, left out:", dict(left))
research, medical = [r for r in rows if r["research"] == "yes"], F.rows
SETS = (("medical research", medical), ("genetics, research", research), ("genetics, all", rows))
KEYS = ("wrong", "harm", "good_aim")
for name, rs in SETS:
    F.show(name, rs)
    print("     works:", len({r["imdb_id"] for r in rs}), {k: f"{100 * sum(r[k] == v for r in rs) / len(rs):.0f}%" for k, v in (("wrong", "violated"), ("harm", "harm"), ("good_aim", "no helping"))})
for k in (*KEYS, "benefit"):
    print("--", k)
    for v in sorted({r[k] for r in medical}):
        for name, rs in SETS:
            F.show(f"{v}: {name}", [r for r in rs if r[k] == v])
cell = lambda r: tuple(r[k] for k in KEYS)
print("-- three")
for v in sorted({cell(r) for r in rows}):
    for name, rs in SETS:
        F.show(" / ".join(v) + ": " + name[:18], [r for r in rs if cell(r) == v])


def negative(rs, by_work=False):
    if by_work:
        g = group(rs, "imdb_id").values()
        return sum(sum(r["portrayal"] == "negative" for r in x) / len(x) for x in g) / len(g)
    return sum(r["portrayal"] == "negative" for r in rs) / len(rs)


print("-- genetics negative, had it the faults of medical research (shares of the cells of medicine)")
for name, rs in SETS[1:]:
    for by_work in (False, True):
        got = need = 0
        for v, n in Counter(map(cell, medical)).items():
            here = [r for r in rs if cell(r) == v]
            if here:
                got, need = got + n * negative(here, by_work), need + n
        print(f"{name}, {'a vote per work' if by_work else 'storylines'}: raw {negative(rs, by_work):.0%}, adjusted {got / need:.0%}; medical research {negative(medical):.0%} ({need} of {len(medical)} matched)")
with (Path(__file__).parent / "genetics_storylines.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
