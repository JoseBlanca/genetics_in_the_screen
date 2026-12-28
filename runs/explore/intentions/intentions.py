"""What practitioners seek, in seeking knowledge and in applying it: uv run runs/explore/intentions/intentions.py

Exploration, not reviewed; the rules are in README.md. A row per practitioner, story and cell of code/harm_cells.py. Writes people.csv, counts.csv."""

import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))
import harm_cells as C  # noqa: E402
import research_storylines as R  # noqa: E402

HERE, INPUTS = Path(__file__).resolve().parent, ROOT / "results/why_they_fear_us/v1/inputs"
PRESTIGE = {"reputation", "ambition"}  # motives of the acts
SELFISH = {"commercial": "money", "power": "power", "personal": "private goal", "revenge": "revenge", "malevolent": "to harm"}
CAUSE = {"ideological": "ideology", "military": "army"}  # neither for oneself nor plainly to help
UNSELFISH = {"benevolent": "to help", "curiosity": "knowledge"}


def as_set(value: object) -> set[str]:
    return {value} if isinstance(value, str) else set(value)


def read_aims(story: C.Story, genetic: dict) -> dict[str, tuple[set[str], str]]:
    """The aims and the framing of each practitioner of the story's field."""
    if story.cell.value.startswith("genetic"):
        return genetic[story.imdb_id, story.unit]
    field = R.FIELD_OF[C._ACTIVITIES[story.cell]]
    people = json.loads((R.MEDICAL_CODINGS / story.imdb_id / "derived.json").read_text(encoding="utf-8"))["practitioners"]
    return {p["participant"]: (as_set(p["research_purpose"]), p["framing"]) for p in people if p["field"] == field}


def read_all() -> list[C.Story]:
    listed = [s for table, cell in (("nature.csv", C.Cell.NATURE_RESEARCH), ("medicine.csv", C.Cell.MEDICAL_RESEARCH), ("medicine.csv", C.Cell.MEDICAL_PRACTICE))
              for s in C._read_listed_stories(INPUTS / table, R.MEDICAL_CODINGS, cell)]
    return [s for s in (*listed, *C.read_genetics_stories(INPUTS / "codings", R.CODINGS)) if s.own]


def main() -> None:
    genetic = defaultdict(dict)
    with (INPUTS / "codings/practitioners.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            genetic[r["imdb_id"], r["unit"]][r["participant"]] = (set(r["research_purpose"].split("|")), r["framing"])
    rows = []
    for story in read_all():
        folder = R.CODINGS if story.cell.value.startswith("genetic") else R.MEDICAL_CODINGS
        facts = {a["order"]: a for a in json.loads((folder / story.imdb_id / "facts.json").read_text(encoding="utf-8"))["actions"]}
        orders = {a.order for a in story.acts}
        for who, (aims, framing) in read_aims(story, genetic).items():
            mine = [a for a in story.acts if a.order in story.own and who in a.doers]
            if not mine:
                continue
            motives = {m for o in orders if who in as_set(facts[o]["agents"]) for m in as_set(facts[o]["motive"])} - {"not_stated", "not_applicable"}
            of_field = {m for a in mine if who in as_set(facts[a.order]["agents"]) for m in as_set(facts[a.order]["motive"])} - {"not_stated", "not_applicable"}
            hides = any(facts[o]["act"] == "conceal" and who in as_set(facts[o]["agents"]) for o in orders)
            for_self = {SELFISH[a] for a in aims & SELFISH.keys()} | ({"prestige"} if of_field & PRESTIGE else set())
            unselfish = {UNSELFISH[a] for a in aims & UNSELFISH.keys()}
            cause = {CAUSE[a] for a in aims & CAUSE.keys()}
            mix = ("both" if for_self and unselfish else "only for others or knowledge" if unselfish and not cause else "only for oneself" if for_self and not cause
                   else "a cause" if cause else "not stated")
            rows.append((story.cell.value, story.imdb_id, story.unit, story.title, who, framing, mix, *("|".join(sorted(x)) for x in (unselfish, for_self, cause, motives)), "yes" if hides else "no"))
    with (HERE / "people.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([("cell", "imdb_id", "unit", "title", "who", "framing", "mix", "unselfish", "for_oneself", "cause", "motives", "hides"), *rows])
    cells = [c.value for c in C.Cell]
    n = Counter(r[0] for r in rows)
    counts = Counter()
    for r in rows:
        counts.update((r[0], "mix", x) for x in [r[6]])
        counts.update((r[0], "aim", x) for col in (7, 8, 9) for x in r[col].split("|") if x)
        counts[r[0], "hides", "yes"] += r[11] == "yes"
    print("people", {c: n[c] for c in cells}, "stories", {c: len({r[1:3] for r in rows if r[0] == c}) for c in cells})
    out = []
    for kind, name in sorted({k[1:] for k in counts}, key=lambda k: (k[0], -sum(counts[c, *k] for c in cells))):
        out += [(kind, name, c, counts[c, kind, name], n[c], f"{counts[c, kind, name] / n[c]:.3f}") for c in cells]
        print(f"{kind:6}{name:30}", *(f"{100 * counts[c, kind, name] / n[c]:4.0f}%" for c in cells))
    with (HERE / "counts.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([("kind", "name", "cell", "people", "of", "share"), *out])


if __name__ == "__main__":
    main()
