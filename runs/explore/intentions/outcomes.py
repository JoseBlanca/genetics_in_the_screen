"""What practitioners meant and what came of it for others: uv run runs/explore/intentions/outcomes.py

Exploration, not reviewed; the rules are in README.md. A row per practitioner, story and column. Writes meant_and_done.csv, outcome_counts.csv."""

import csv
import json
from collections import Counter, defaultdict
from dataclasses import replace

import intentions as I
from intentions import C, HERE, INPUTS, R, as_set

GOOD, MIXED, BAD, UNSTATED = "good", "mixed", "selfish or to harm", "not stated"
BAD_AIMS = {"commercial", "power", "revenge", "malevolent"}
GOOD_AIMS = {"benevolent", "curiosity", "ideological"}  # from their own point of view (the curator, 2026-12-28)
LOVED = {"love", "compassion"}
NOTHING, BENEFIT, BOTH, HARM = "neither", "only benefit", "benefit and harm", "only harm"
OUTCOMES = (BENEFIT, BOTH, HARM, NOTHING)


def read_armies() -> dict[tuple[str, str], str]:
    """Whether each person of an army defends or invades, where the plot tells it (armies.csv, read by the session)."""
    with (HERE / "armies.csv").open(encoding="utf-8", newline="") as f:
        return {(r["imdb_id"], who): r["stance"] for r in csv.DictReader(f) for who in r["who"].split("|")}


def judge_intention(aims: set[str], motives: set[str], prestige: bool, army: str) -> str:
    good, bad = bool(aims & GOOD_AIMS), bool(aims & BAD_AIMS) or prestige
    if "military" in aims:  # to defend is good, to invade selfish; when the plot does not tell, the other aims decide (the curator, 2026-12-28)
        good, bad = good or army == "defends", bad or army == "invades"
    if "personal" in aims:  # for a loved one it is good, else for oneself
        if "benevolent" in aims or motives & LOVED:
            good = True
        else:
            bad = True
    return MIXED if good and bad else GOOD if good else BAD if bad else UNSTATED


def judge_outcome(benefit: bool, harm: bool) -> str:
    return BOTH if benefit and harm else BENEFIT if benefit else HARM if harm else NOTHING


def find_outcomes(story: C.Story, who: str, mine: frozenset[int], *, animals: bool, later: bool) -> tuple[bool, set[str]]:
    """Whether somebody else gains, and what the harm to others is, in this person's acts and, with `later`, in what they caused (harm: when the story blames it)."""
    others = replace(story, harms=frozendict({o: tuple(h for h in hs if h.victim != who) for o, hs in story.harms.items()}))
    blamed = {o for w in story.warnings for o in w.acts} if later else set()
    kinds = {f.kind.value for f in C._find_harms(others, mine) if (animals or not f.to_animal) and (f.order in mine or f.order in blamed) and f.kind is not C.Kind.OUTSIDE}
    reach = mine | R.find_effects(story.acts, mine) if later else mine
    gains = any(p.participant != who and (animals or p.participant not in story.animals) and any(v == "benefit" for _, v in p.outcomes)
                for a in story.acts if a.order in reach and a.happened for p in a.patients)
    return gains, kinds


def main() -> None:
    genetic = defaultdict(dict)
    with (INPUTS / "codings/practitioners.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            genetic[r["imdb_id"], r["unit"]][r["participant"]] = (set(r["research_purpose"].split("|")), r["framing"], r["central"])
    rows, armies = [], read_armies()
    for story in I.read_all():
        gen = story.cell.value.startswith("genetic")
        folder = (R.CODINGS if gen else R.MEDICAL_CODINGS) / story.imdb_id
        facts = {a["order"]: a for a in json.loads((folder / "facts.json").read_text(encoding="utf-8"))["actions"]}
        if gen:
            people = genetic[story.imdb_id, story.unit]
        else:
            field = R.FIELD_OF[C._ACTIVITIES[story.cell]]
            people = {p["participant"]: (as_set(p["research_purpose"]), p["framing"], p["central"]) for p in json.loads((folder / "derived.json").read_text(encoding="utf-8"))["practitioners"] if p["field"] == field}
        for who, (aims, framing, central) in people.items():
            mine = frozenset(a.order for a in story.acts if a.order in story.own and who in a.doers)
            if not mine:
                continue
            agent = [a.order for a in story.acts if who in as_set(facts[a.order]["agents"])]
            motives = {m for o in agent for m in as_set(facts[o]["motive"])}
            prestige = any(as_set(facts[o]["motive"]) & I.PRESTIGE for o in agent if o in mine)
            row = [story.cell.value, story.imdb_id, story.unit, story.title, who, central, framing, "|".join(sorted(aims)), judge_intention(aims, motives, prestige, armies.get((story.imdb_id, who), "not told"))]
            for animals, later in ((False, True), (False, False), (True, True)):
                gains, kinds = find_outcomes(story, who, mine, animals=animals, later=later)
                row += [judge_outcome(gains, bool(kinds)), "|".join(sorted(kinds)) or "none"]
            rows.append(tuple(row))
    head = ("cell", "imdb_id", "unit", "title", "who", "central", "framing", "aims", "intention", "outcome", "harm", "outcome_own_acts", "harm_own_acts", "outcome_with_animals", "harm_with_animals")
    with (HERE / "meant_and_done.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([head, *rows])
    counts = Counter()
    for r in rows:
        for k in (9, 11, 13):
            counts[head[k], r[0], r[8], r[k]] += 1
    out = []
    for measure in ("outcome", "outcome_own_acts", "outcome_with_animals"):
        print(f"\n## {measure}\n{'':50}", *(f"{o:>17}" for o in OUTCOMES), "    n")
        for cell in C.Cell:
            for i in (GOOD, MIXED, BAD, UNSTATED):
                n = sum(counts[measure, cell.value, i, o] for o in OUTCOMES)
                out += [(measure, cell.value, i, o, counts[measure, cell.value, i, o], n) for o in OUTCOMES]
                print(f"{cell.value:22}{i:28}", *(f"{100 * counts[measure, cell.value, i, o] / n:16.0f}%" if n else f"{'-':>17}" for o in OUTCOMES), f"{n:5}")
    with (HERE / "outcome_counts.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([("measure", "cell", "intention", "outcome", "people", "of"), *out])
    print("\nharm done by those of good intention, by kind (share of them):")
    for cell in C.Cell:
        g = [r for r in rows if r[0] == cell.value and r[8] == GOOD]
        print(f"{cell.value:22}", {k: f"{100 * sum(k in r[10].split('|') for r in g) / len(g):.0f}%" for k in ("sought", "accepted", "unforeseen", "unclear")}, len(g))


if __name__ == "__main__":
    main()
