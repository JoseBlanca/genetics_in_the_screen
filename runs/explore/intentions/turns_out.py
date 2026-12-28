"""What practitioners meant and how the work of the field turns out, as the coders judged it: uv run runs/explore/intentions/turns_out.py

Exploration, not reviewed; the rules are in README.md. Reads meant_and_done.csv (outcomes.py). Writes turns_out.csv, turns_out_counts.csv."""

import csv
import json
from collections import Counter

from intentions import C, HERE, INPUTS, R

CENTRAL = "yes"
OUTCOMES = ("positive", "mixed", "neutral", "negative", "not_applicable")
INTENTIONS = ("good", "mixed", "selfish or to harm", "not stated")


def read_outcomes() -> dict[tuple[str, str], str]:
    """How the work of the field turns out, by column and work."""
    found = {}
    with (INPUTS / "codings/works.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            for cell in ("genetic_research", "genetic_technology"):
                found[cell, r["imdb_id"]] = r["intervention_outcome"]
    for cell, activity in C._ACTIVITIES.items():
        for folder in R.MEDICAL_CODINGS.iterdir():
            path = folder / "derived.json"
            if path.exists():
                for field in json.loads(path.read_text(encoding="utf-8"))["by_field"]:
                    if field["field"] == R.FIELD_OF[activity]:
                        found[cell.value, folder.name] = field["intervention_outcome"]
    return found


def main() -> None:
    outcomes = read_outcomes()
    with (HERE / "meant_and_done.csv").open(encoding="utf-8", newline="") as f:
        people = list(csv.DictReader(f))
    rows = [(*(p[k] for k in ("cell", "imdb_id", "unit", "title", "who", "central", "framing", "aims", "intention", "harm")), outcomes[p["cell"], p["imdb_id"]]) for p in people]
    with (HERE / "turns_out.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([("cell", "imdb_id", "unit", "title", "who", "central", "framing", "aims", "intention", "harm", "turns_out"), *rows])
    out = []
    for name, keep in (("all", lambda r: True), ("central", lambda r: r[5] == CENTRAL), ("central, one storyline works", lambda r: r[5] == CENTRAL and r[2] == R.NA)):
        kept = [r for r in rows if keep(r)]
        counts = Counter((r[0], r[8], r[10]) for r in kept)
        print(f"\n## {name}\n{'':50}", *(f"{o:>15}" for o in OUTCOMES), "    n works")
        for cell in C.Cell:
            for i in INTENTIONS:
                mine = [r for r in kept if (r[0], r[8]) == (cell.value, i)]
                if mine:
                    out += [(name, cell.value, i, o, counts[cell.value, i, o], len(mine)) for o in OUTCOMES]
                    print(f"{cell.value:22}{i:28}", *(f"{100 * counts[cell.value, i, o] / len(mine):14.0f}%" for o in OUTCOMES), f"{len(mine):5} {len({r[1] for r in mine}):5}")
    print(Counter(r[10] for r in rows))
    with (HERE / "turns_out_counts.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([("people_counted", "cell", "intention", "turns_out", "people", "of"), *out])


if __name__ == "__main__":
    main()
