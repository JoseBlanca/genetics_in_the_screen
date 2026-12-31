"""Can the coding tell how a work portrays genetic research from how it portrays the application of genetics?

An audit, not a result: it writes no portrayal of either activity. See README.md for what the tables mean.

Reads the snapshot `results/why_they_fear_us/v1/inputs/`; through `code/harm_cells.py`, `works/codings/*/facts.json` (the
snapshot does not have which act caused which); and, for the test on medicine, `runs/shared/codings/` and the files of the
two independent coders in `runs/shared/run_*/judgements/`. Writes the CSV tables beside this script.

Run: uv run runs/explore/research_vs_application/audit.py
"""

import csv
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))
import harm_cells as H  # noqa: E402
import research_storylines as R  # noqa: E402

HERE = Path(__file__).resolve().parent
INPUTS = ROOT / "results/why_they_fear_us/v1/inputs"
SHARED = ROOT / "runs/shared"
VALUES = ("negative", "mixed", "neutral", "positive")
RESEARCH, APPLICATION = "research", "application"
CELLS = {H.Cell.GENETIC_RESEARCH: RESEARCH, H.Cell.GENETIC_TECHNOLOGY: APPLICATION}
NOT_JUDGED, NO_SIGN = "no_judged_act", "no_signed_act"
SEED, N_RANDOM = 20261228, 20
# Works chosen by hand for the pilot, and why; the reasons are in pilot.md.
CHOSEN = {
    "tt2177461": "research_better", "tt1021759": "research_better", "tt0964586": "research_better",
    "tt3314228": "research_better", "tt0095525": "application_better", "tt0359013": "application_better",
    "tt18413900": "application_better", "tt0272880": "which_activity", "tt0805576": "which_activity",
    "tt0056931": "which_activity",
}  # fmt: skip


def read(name: str) -> list[dict[str, str]]:
    with (INPUTS / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(name: str, header: tuple[str, ...], rows: list[tuple]) -> None:
    with (HERE / name).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def balance(acts: list[tuple[str, int]]) -> str:
    """The coders' judgements of some acts put together by the project's own check (judgements_format.md, D2-D4)."""
    if not acts:
        return NOT_JUDGED
    good = bad = 0
    for judgement, direction in acts:
        if judgement == "contested" and direction:
            good, bad = good + 1, bad + 1
        elif judgement in ("endorsed", "condemned") and direction:
            favourable = (judgement == "endorsed") == (direction > 0)
            good, bad = good + favourable, bad + (not favourable)
    if not good + bad:
        return NO_SIGN
    if min(good, bad) >= (good + bad) / 3:
        return "mixed"
    return "positive" if good > bad else "negative"


def calc_kappa(pairs: list[tuple]) -> tuple[int, float, float]:
    n = len(pairs)
    observed = sum(a == b for a, b in pairs) / n
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    chance = sum(first[key] * second[key] for key in first) / n**2
    return n, observed, (observed - chance) / (1 - chance)


def audit_genetics() -> tuple[dict[str, set[str]], dict[str, dict[str, str]]]:
    works = read("codings/works.csv")
    units = read("codings/units.csv")
    rated = {w["imdb_id"]: w["overall_portrayal"] for w in works if w["overall_portrayal"] != "not_rated"}
    print(f"coded {len(works)}, rated {len(rated)}, not rated {len(works) - len(rated)}")
    unequal = sum(row["overall_portrayal"] != row["science_valence"] for row in (*works, *units))
    print(f"overall_portrayal and science_valence differ in {unequal} of {len(works)} works and {len(units)} units")

    in_cell: dict[str, set[str]] = {RESEARCH: set(), APPLICATION: set()}
    for row in read("harm_cells.csv"):
        if row["cell"] in CELLS and row["counted"] == "yes":
            in_cell[CELLS[H.Cell(row["cell"])]].add(row["imdb_id"])
    research, application = in_cell[RESEARCH], in_cell[APPLICATION]
    groups = {
        "both": research & application,
        "research_only": research - application,
        "application_only": application - research,
        "neither": rated.keys() - research - application,
    }
    print(f"research {len(research)}, application {len(application)}", {k: len(v) for k, v in groups.items()})
    write(
        "works_by_activity.csv",
        ("activities", "works", *(f"whole_work_{value}" for value in VALUES)),
        [(g, len(ids), *(sum(rated[i] == v for i in ids) for v in VALUES)) for g, ids in groups.items()],
    )
    outcome = Counter(
        (w["overall_portrayal"], w["intervention_outcome"]) for w in works if w["imdb_id"] in rated
    )
    write("portrayal_by_outcome.csv", ("portrayal", "outcome", "works"), [(*k, n) for k, n in sorted(outcome.items())])

    judged = {
        (row["imdb_id"], int(row["ref"]), row["unit"]): (row["value"], int(row["direction"]))
        for row in read("codings/judgements.csv")
        if row["element"] == "action"
    }
    found: dict[str, dict[str, list]] = defaultdict(dict)
    n_acts, n_judged = Counter[str](), Counter[str]()
    tally, kinds = Counter[str](), Counter[str]()
    applied: set[str] = set()  # works with an application act other than telling, hiding or stopping
    works_of = defaultdict[str, set[str]](set)
    for story in H.read_genetics_stories(INPUTS / "codings", ROOT / "works/codings"):
        if not story.own:
            continue
        cell = CELLS[story.cell]
        here = [judged[key] for o in story.own if (key := (story.imdb_id, o, story.unit)) in judged]
        n_acts[cell] += len(story.own)
        n_judged[cell] += len(here)
        found[story.imdb_id].setdefault(cell, []).extend(here)
        if cell == APPLICATION:
            kinds.update(act.kind for act in story.acts if act.order in story.own)
            applied.update(
                story.imdb_id
                for act in story.acts
                if act.order in story.own and act.kind not in ("reveal", "conceal", "halt")
            )
        if cell == RESEARCH:
            for act in story.acts:
                if act.order in story.own:
                    other = act.purposes - {"know", "not_stated", R.NA}
                    tally["with another purpose too"] += bool(other)
                    tally["creates or modifies a being"] += act.kind in ("create", "modify")
                    if not other:
                        works_of["an act only to learn or test"].add(story.imdb_id)
                    if not other and not act.experimental:
                        works_of["an act only to learn, no experiment"].add(story.imdb_id)
    print("acts", dict(n_acts), "judged", dict(n_judged))
    print("research acts:", dict(tally), "| works with", {k: len(v) for k, v in works_of.items()})
    print("application acts by kind:", dict(kinds.most_common()))
    print(f"works with application only as telling, hiding or stopping: {len(application - applied)}",
          f"({len((application & research) - applied)} of those with both)")  # fmt: skip
    balances = {i: {cell: balance(acts) for cell, acts in cells.items()} for i, cells in sorted(found.items())}
    table = Counter((balances[i][RESEARCH], balances[i][APPLICATION]) for i in groups["both"])
    write("act_balance_NOT_PORTRAYAL.csv", ("research_acts", "application_acts", "works"), [(*k, n) for k, n in sorted(table.items())])
    unusable = sum(n for pair, n in table.items() if {NOT_JUDGED, NO_SIGN} & set(pair))
    print(f"works with both: no usable act judgement for one or both activities in {unusable} of {len(groups['both'])}")
    return groups, balances


def audit_medicine() -> None:
    """In medicine the coders gave treating and research a portrayal each: do the acts give it back?"""
    fields = {"medical": "treating", "medical_research": "research"}
    listed = {row["imdb_id"] for row in read("medicine.csv")}
    rows = []
    for folder in sorted((SHARED / "codings").iterdir()):
        if not (folder / "derived.json").exists():
            continue
        told = {one["field"]: one["portrayal"] for one in load(folder / "derived.json")["by_field"]}
        if not fields.keys() <= told.keys():
            continue
        coding = load(folder / "judgements.json")
        value = {j["ref"]: j["value"] for j in coding["judgements"] if j["element"] == "action"}
        direction = {(d["ref"], d["field"]): d["direction"] for d in coding["directions"] if d["element"] == "action"}
        row = [folder.name, "yes" if folder.name in listed else "no"]
        for field in fields:
            own = [
                a["order"] for a in load(folder / "facts.json")["actions"]
                if field in R.parse_set(a["field"]) and a["success"] != "stopped" and a["order"] in value
            ]  # fmt: skip
            row += [told[field], balance([(value[o], int(direction.get((o, field), 0))) for o in own])]
        rows.append(tuple(row))
    header = ("imdb_id", "in_medical_lists", "treating", "treating_from_acts", "research", "research_from_acts")
    write("medicine_test.csv", header, rows)
    for name, some in (("all", rows), ("in the medical lists", [r for r in rows if r[1] == "yes"])):
        differ = [r for r in some if r[2] != r[4]]
        right = [r for r in some if r[2] == r[3] and r[4] == r[5]]
        print(
            f"medicine, {name}: {len(some)} works with both; the two portrayals differ in {len(differ)}; from the acts,"
            f" treating right {sum(r[2] == r[3] for r in some)}, research {sum(r[4] == r[5] for r in some)},"
            f" both {len(right)}, both where they differ {sum(r in right for r in differ)}"
        )

    pairs, coders = [], defaultdict[str, dict[str, dict[str, str]]](dict)
    for path in sorted(SHARED.glob("run_*/judgements/*/tt*.judgements.json")):
        if coder := re.fullmatch(r".*-c([12])", path.parent.name):
            told = {p["field"]: p["value"] for p in load(path)["portrayal"] if p["unit"] == R.NA}
            coders[f"{path.parts[-4]} {path.name}"][coder[1]] = told
    for both in coders.values():
        if len(both) == 2 and all(fields.keys() <= told.keys() for told in both.values()):
            pairs.append(tuple((both[c]["medical"], both[c]["medical_research"]) for c in "12"))
    n, same, kappa = calc_kappa(pairs)
    print(f"two independent coders, same pair of values: {same:.3f} of {n} codings, kappa {kappa:.2f}")


def draw_pilot(both: set[str]) -> None:
    title = {w["imdb_id"]: (w["title"], w["year"], w["n_units"]) for w in read("codings/works.csv")}
    drawn = random.Random(SEED).sample(sorted(both - CHOSEN.keys()), N_RANDOM)
    rows = [(i, *title[i], why) for i, why in CHOSEN.items()] + [(i, *title[i], "random") for i in sorted(drawn)]
    write("pilot_works.csv", ("imdb_id", "title", "year", "n_units", "why"), rows)
    missing = [i for i, *_ in rows if not (ROOT / f"works/dossiers/{i}.md").exists()]
    print(f"pilot: {len(rows)} works; without a dossier: {missing or 'none'}; series in units: {sum(r[3] != '0' for r in rows)}")


def main() -> None:
    groups, _ = audit_genetics()
    audit_medicine()
    draw_pilot(groups["both"])


if __name__ == "__main__":
    main()
