"""The problems (warnings) in the cells of cells.py, by the kind of harm: uv run runs/explore/harm_cells/warnings_cells.py

A story of nature or medicine counts under the warnings attached to its field. A genetics storyline counts under a warning, in research or in technology, when one
of the acts the coders gave for the warning is an act of that cell or something it caused. The kind of a warning is that of the harm in the acts given for it, by the
rules of cells.py, the most deliberate when there are several; in nature and medicine also in acts that were stopped, since refused care is coded so. A warning
only voiced, or with harm of unclear intention, done outside the work, or in none of its acts, is `not told`. Writes warning_counts.csv."""

import csv
from collections import Counter, defaultdict

import cells as C
from cells import FIELD, HERE, INPUTS, as_set


def reach(actions: list, start: frozenset[int]) -> set[int]:
    reached = set(start)
    while new := {a["order"] for a in actions if a["order"] not in reached and set(a["caused_by"]) & reached}:
        reached |= new
    return reached


KINDS = (C.SOUGHT, C.ACCEPTED, C.UNFORESEEN)  # the most deliberate first
NOT_TOLD = "not told"


def main() -> None:
    genetic = C.read_warnings(INPUTS / "codings/warnings.csv")
    counts, n, why = Counter(), Counter(), Counter()
    for cell, work, unit, _, actions, people, own, field_own, workers in C.read_stories():
        n[cell] += 1
        inside = reach(actions, own)
        told = C.get_warnings(cell, work, unit, genetic)
        if cell not in FIELD:
            told = [entry for entry in told if entry[1] & inside]
        if cell in FIELD:  # every act somebody does, the stopped ones too
            start = frozenset(a["order"] for a in actions if C.doers_of(a))
            field_own = frozenset(a["order"] for a in actions if FIELD[cell] in as_set(a["field"]))
        else:
            start = own
        kinds = defaultdict(set)
        for order, kind, _, _ in C.list_harms(actions, start, field_own, people, workers, C.read_changed(work, cell), treating=cell == "medical practice"):
            kinds[order].add(kind)
        found = defaultdict(set)
        for warning, acts, how in told:
            all_kinds = {k for o in acts for k in kinds[o]}
            mine = [k for k in KINDS if k in all_kinds] if how != "voiced" else []
            found[warning].add(mine[0] if mine else NOT_TOLD)
            why[cell, "voiced" if how == "voiced" else f"{len(mine)} kinds" if mine else "unclear" if C.UNCLEAR in all_kinds else "outside" if all_kinds else "no harm in its acts"] += 1
        counts.update((cell, warning, next(k for k in (*KINDS, NOT_TOLD) if k in mine)) for warning, mine in found.items())
        counts.update((cell, warning, "any") for warning in found)
    print(*sorted(why.items()), sep="\n")
    codes = sorted({w for _, w, _ in counts})
    with (HERE / "warning_counts.csv").open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(("warning", "harm_is", "cell", "stories_with_it", "stories", "share"))
        out.writerows((w, k, c, counts[c, w, k], n[c], f"{counts[c, w, k] / n[c]:.3f}") for w in codes for k in ("any", *KINDS, NOT_TOLD) for c in C.CELLS)
    for warning in codes:
        if any(counts[c, warning, "any"] / n[c] >= 0.1 for c in C.CELLS):  # noqa: PLR2004
            print(warning, *("/".join(f"{100 * counts[c, warning, k] / n[c]:.0f}" for k in (*reversed(KINDS), NOT_TOLD)) for c in C.CELLS), sep="\t")


if __name__ == "__main__":
    main()
