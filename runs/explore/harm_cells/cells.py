"""Harm in research and in practice, for nature, medicine and genetics: uv run runs/explore/harm_cells/cells.py

Exploration, not reviewed; the rules are in README.md. Writes stories.csv (a row per story, cell and kind of harm), counts.csv and tables.md."""

import csv
import json
import sys
from collections import Counter, defaultdict
from collections.abc import Collection, Mapping
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))
import research_storylines as R  # noqa: E402

HERE, INPUTS = Path(__file__).resolve().parent, ROOT / "results/why_they_fear_us/v1/inputs"
CELLS = ("nature research", "medical research", "genetic research", "medical practice", "genetic technology")
SOUGHT, ACCEPTED, UNFORESEEN, OUTSIDE, UNCLEAR = "sought", "accepted as a cost", "unforeseen", "outside the work", "unclear"
NOT_SOUGHT = "not sought"  # unforeseen or accepted, a story with both counting once (the curator, 2026-12-28)
PEOPLE, ANIMALS = "people", "animals"
NOT_PEOPLE = {"animal", "plant", "microbe", "environment", "thing"}
MADE = {"cloned", "engineered", "altered", "selected", "assembled"}  # origins of the facts sheet
OWN, ALL = "own acts", "with what the story blames on them"
FIELD = {"nature research": "nature_study", "medical research": "medical_research", "medical practice": "medical"}  # the others are genetic
DEFENCE, FORCE = {"protect", "contain"}, {"life", "body", "liberty"}  # its purposes, and what defending oneself takes from the other
FORESIGHT = {"intended": SOUGHT, "foreseen": ACCEPTED, "unforeseen": UNFORESEEN, "not_applicable": UNFORESEEN, "contested": UNCLEAR, "not_stated": UNCLEAR}


def as_set(value: object) -> set[str]:
    return {value} if isinstance(value, str) else set(value)


def doers_of(act: Mapping) -> set[str]:
    return (as_set(act["agents"]) | as_set(act["instigator"])) - {"none"}


def harms_of(act: Mapping) -> list[tuple[str, str, str]]:
    return [(p["id"], o["domain"], o["foresight"]) for p in act["patients"] for o in p["outcomes"] if o["valence"] == "harm"]


def is_defence(act: Mapping, victim: str, harmers: Mapping[str, int], made: Collection[str], practitioners: Collection[str]) -> bool:
    """Harm to life, body or liberty (the caller checks it) done only to protect or contain, to somebody who had done harm before; not when a made being does it to those who made it."""
    if not as_set(act["purpose"]) or as_set(act["purpose"]) - DEFENCE or harmers.get(victim, act["order"]) >= act["order"]:
        return False
    return not (victim in practitioners and doers_of(act) & set(made))


def classify(act: Mapping, victim: str, foresight: str, *, of_field: bool, workers: Collection[str], made: Collection[str], weapons: Collection[str], animals: Collection[str]) -> str:
    """What the harm is for the practice. In the field's own acts, done by those who practise it, their foresight decides. What a being they made or changed
    does, or an animal or nobody, is unforeseen, but for a being made as a weapon that harms others: that was sought. Harm meant or accepted in any other act
    is outside the field's work: a court that punishes a doctor, a doctor who leaves his wife."""
    doers = doers_of(act)
    if of_field and doers & set(workers):
        return FORESIGHT[foresight]
    if doers & set(weapons) and not doers & set(workers) and victim not in workers:
        return SOUGHT
    if not doers or (doers & set(made) and not doers & set(workers)) or doers <= set(animals):
        return UNFORESEEN
    return OUTSIDE if FORESIGHT[foresight] in (SOUGHT, ACCEPTED) else FORESIGHT[foresight]


def is_made(act: Mapping, patient: Mapping, changed: Collection[str]) -> bool:
    """Whether an act of the field makes this being or turns it into something else: a patient who is only treated is not made."""
    return patient["role"] == "product" or (patient["role"] == "affected" and (patient["id"] in changed or act["act"] == "modify" or act["experimental"] == "yes"))


def list_harms(actions: list[Mapping], own: frozenset[int], field_own: frozenset[int], people: Mapping[str, str], workers: Collection[str], changed: Collection[str], *, treating: bool) -> list[tuple[int, str, str, str]]:
    """(act, one of the kinds of `classify`, people or animals, what is harmed) of a story, for the acts `own` of a cell; `field_own`: those of the whole field; `workers`: those who practise it;
    `changed`: the participants that people made or altered."""
    by_order = {a["order"]: a for a in actions}

    def reach(start: frozenset[int]) -> set[int]:
        reached = set(start)
        while new := {o for o, a in by_order.items() if o not in reached and set(a["caused_by"]) & reached}:
            reached |= new
        return reached

    weapon_acts = frozenset(o for o in own if "weapon" in as_set(by_order[o]["purpose"]))
    made = {p["id"] for o in field_own for p in by_order[o]["patients"] if is_made(by_order[o], p, changed)}
    weapons = made & {p["id"] for o in weapon_acts for p in by_order[o]["patients"]}
    after_weapons, animals = reach(weapon_acts), {i for i, who in people.items() if who == ANIMALS}
    harmers: dict[str, int] = {}
    for o in sorted(by_order):
        if harms_of(by_order[o]):
            for d in doers_of(by_order[o]):
                harmers.setdefault(d, o)
    found = []
    for o in sorted(reach(own)):
        act, is_own = by_order[o], o in own
        if treating and not is_own and not doers_of(act):
            continue  # an illness, a complication: no harm of the doctor's (the curator, 2026-12-27)
        for victim, domain, foresight in harms_of(act):
            if domain in FORCE and is_defence(act, victim, harmers, made, workers):
                continue
            kind = classify(act, victim, foresight, of_field=o in field_own, workers=workers, made=made, weapons=weapons if o in after_weapons else (), animals=animals)
            found.append((o, kind, people[victim], domain))
    return found


def find_harms(actions: list[Mapping], own: frozenset[int], *others, blamed: Collection[int], treating: bool) -> set[tuple[str, str, str, str]]:
    """The harms of `list_harms`, with own acts or all in place of the act. Of what followed, only the acts in `blamed`: those the coders gave for a
    warning about the work of the field, so that the story itself blames it (the curator, 2026-12-28)."""
    return {(scope, *h) for o, *h in list_harms(actions, own, *others, treating=treating) if o in own or o in blamed for scope in ((OWN, ALL) if o in own else (ALL,))}


def read_facts(path: Path) -> tuple[list[Mapping], dict[str, str]]:
    facts = json.loads(path.read_text(encoding="utf-8"))
    # an abstract participant (a law, a science) has no kind, and by the sheets no outcome
    people = {p["id"]: ANIMALS if "kind" in p and as_set(p["kind"]) <= NOT_PEOPLE and p["mind"] != "person" else PEOPLE for p in facts["participants"]}
    return facts["actions"], people


def read_warnings(genetic: Path) -> dict[tuple[str, str], list[tuple[str, set[int], str]]]:
    """(warning, its acts, shown or voiced) of each storyline of genetics, but for those the story shows to be unfounded."""
    found = defaultdict(list)
    with genetic.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["stance"] != "rejected":
                found[r["imdb_id"], r["unit"]].append((r["warning"], {int(x) for x in r["acts"].split("|") if x.isdigit()}, r["how"]))
    return found


def get_warnings(cell: str, work: str, unit: str, genetic: Mapping) -> list[tuple[str, set[int], str]]:
    """The warnings of a story about the work of the field."""
    if cell not in FIELD:
        return genetic.get((work, unit), [])
    entries = json.loads((R.MEDICAL_CODINGS / work / "warnings.json").read_text(encoding="utf-8"))["entries"]
    return [(e["warning"], set(e["acts"]), e["how"]) for e in entries if e["stance"] != "rejected" and FIELD[cell] in as_set(e["field"])]


def read_changed(work: str, cell: str) -> set[str]:
    folder = R.CODINGS if cell.startswith("genetic") else R.MEDICAL_CODINGS
    facts = json.loads((folder / work / "facts.json").read_text(encoding="utf-8"))
    return {p["id"] for p in facts["participants"] if "origin" in p and as_set(p["origin"]) & MADE}


def read_workers(work: str, field: str) -> set[str]:
    derived = json.loads((R.MEDICAL_CODINGS / work / "derived.json").read_text(encoding="utf-8"))
    return {p["participant"] for p in derived["practitioners"] if p["field"] == field}


def read_stories() -> list[tuple[str, str, str, str, list, dict, frozenset, frozenset, set]]:
    """cell, work, storyline, title, acts, participants, acts of the cell, acts of the field, those who practise it."""
    medicine, out = INPUTS / "medicine.csv", []
    for activity, cell in (("research", "medical research"), ("treating", "medical practice")):
        for s in R.read_medical_storylines(medicine, R.MEDICAL_CODINGS, activity):
            out.append((cell, s.imdb_id, s.unit, s.title, *read_facts(R.MEDICAL_CODINGS / s.imdb_id / "facts.json"), s.own, s.own, read_workers(s.imdb_id, s.field)))
    with (INPUTS / "nature.csv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["portrayal"] not in ("not_driving", "not_coded"):
                actions, people = read_facts(R.MEDICAL_CODINGS / row["imdb_id"] / "facts.json")
                own = frozenset(a["order"] for a in actions if "nature_study" in as_set(a["field"]) and a["success"] != "stopped")
                out.append(("nature research", row["imdb_id"], R.NA, row["title"], actions, people, own, own, read_workers(row["imdb_id"], "nature_study")))
    for s in R.read_genetics_storylines(INPUTS / "codings", R.CODINGS):
        actions, people = read_facts(R.CODINGS / s.imdb_id / "facts.json")
        actions = [a for a in actions if a["unit"] == s.unit]
        learn = frozenset(a["order"] for a in actions if a["order"] in s.own and (a["experimental"] == "yes" or "know" in as_set(a["purpose"])))
        workers = {d for a in actions if a["order"] in s.own for d in doers_of(a)}  # the own acts of genetics are those of its practitioners
        out += [(cell, s.imdb_id, s.unit, s.title, actions, people, own, s.own, workers) for cell, own in (("genetic research", learn), ("genetic technology", s.own - learn))]
    return [s for s in out if s[6]]


def main() -> None:
    stories, n, counts = read_stories(), Counter(), Counter()
    works, rows, genetic = defaultdict(set), [], read_warnings(INPUTS / "codings/warnings.csv")
    for cell, work, unit, title, actions, people, own, field_own, workers in stories:
        n[cell] += 1
        works[cell].add(work)
        treating = cell == "medical practice"
        blamed = {o for _, acts, _ in get_warnings(cell, work, unit, genetic) for o in acts}
        found = find_harms(actions, own, field_own, people, workers, read_changed(work, cell), blamed=blamed, treating=treating)
        rows += [(cell, work, unit, title, *h) for h in sorted(found)]
        together = {(scope, NOT_SOUGHT, who, harm) for scope, kind, who, harm in found if kind in (UNFORESEEN, ACCEPTED)}
        counts.update((cell, *h) for h in found | together)
        counts.update({(cell, scope, kind, who, "any") for scope, kind, who, _ in found | together})
        settled = {(s, w) for s, k, w, _ in found if k != UNCLEAR}
        counts.update({(cell, s, "only unclear", w, "any") for s, k, w, _ in found if k == UNCLEAR and (s, w) not in settled})
        counts.update({(cell, s, "none", PEOPLE, "any") for s in (OWN, ALL) if not any(h[0] == s and h[2] == PEOPLE for h in found)})
    with (HERE / "stories.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([("cell", "imdb_id", "unit", "title", "scope", "harm_is", "who", "harm"), *rows])
    with (HERE / "counts.csv").open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("cell", "scope", "harm_is", "who", "harm", "stories_with_it", "stories", "share"))
        for key in sorted(counts):
            out.writerow((*key, counts[key], n[key[0]], f"{counts[key] / n[key[0]]:.3f}"))
    lines = ["# Harm in research and in practice", "", "Written by cells.py. Percentages of the stories of each cell.", "", "| cell | stories | works |", "|---|---|---|"]
    lines += [f"| {c} | {n[c]} | {len(works[c])} |" for c in CELLS]
    harms = [h for h, _ in Counter({h: sum(v for k, v in counts.items() if k[4] == h) for h in {k[4] for k in counts} - {"any"}}).most_common()]
    for who in (PEOPLE, ANIMALS):
        for kind in (NOT_SOUGHT, SOUGHT, ACCEPTED, UNFORESEEN, OUTSIDE, UNCLEAR):
            scopes = (OWN, ALL)
            lines += ["", f"## Harm to {who}: {kind}", "", f"| cell | scope | any | {' | '.join(harms)} |", "|---|---|---|" + "---|" * len(harms)]
            lines += [f"| {c} | {s} | " + " | ".join(f"{100 * counts[c, s, kind, who, h] / n[c]:.0f}% ({counts[c, s, kind, who, h]})" for h in ("any", *harms)) + " |" for c in CELLS for s in scopes]
    lines += ["", "## No harm to people, and only harm whose intention is unclear", "", "| cell | scope | none | only unclear |", "|---|---|---|---|"]
    lines += [f"| {c} | {s} | {counts[c, s, 'none', PEOPLE, 'any']} | {counts[c, s, 'only unclear', PEOPLE, 'any']} |" for c in CELLS for s in (OWN, ALL)]
    (HERE / "tables.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
