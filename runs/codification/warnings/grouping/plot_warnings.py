"""Bar chart of the general warnings found in the open reading of 86 trial works.

Reads entries.json (the readers' entries) and assigned.json (each entry's code in draft list 1).
Maps the codes to draft 2 of the warnings sheet (the curator's decisions of 2026-12-20, decisions.md
13 and the merges of item 3): forced childbearing moves from B1 to B9; choosing a mate by breeding
joins C3; cloning back dead tyrants joins C5. Writes warning_counts.csv and warnings_bars.svg (each
warning), and group_counts.csv and warnings_groups.svg (the four general classes) here.

Run: uv run runs/codification/warnings/grouping/plot_warnings.py
"""

import csv
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from html import escape
from pathlib import Path

_HERE = Path(__file__).parent

# Entries of B1 that are forced childbearing (B9), read one by one by the session, 2026-12-20:
# a woman made to bear a child for someone's plan.
_B9_WORKS = {
    ("tt0204993", "r1"), ("tt0204993", "r2"),  # Dark Angel
    ("tt4578118", "r1"),  # Rupture
    ("tt0080100", "r1"), ("tt0080100", "r2"),  # The Visitor
    ("tt0459392", "r1"), ("tt0459392", "r2"),  # Hammerhead: Shark Frenzy
    ("tt14444722", "r2"),  # Nemesis (2021)
}
# `X other` entries that draft 2 places in a warning (decisions.md, item 3 of the curator's answers).
_OTHER_TO = {"tt1021759": "C3", "tt0750229": "C5"}

LABELS = {
    "A1": "Dangerous creatures escape and kill",
    "A2": "Deadly germs escape from the lab",
    "A3": "Germs made into weapons",
    "A4": "Weapons that pick victims by their genes",
    "A5": "Altered people become monsters",
    "A6": "Made beings are flawed or die early",
    "A7": "Creations turn on their makers",
    "A8": "A superior kind rules or replaces us",
    "A9": "Powers too dangerous for others",
    "A10": "Altered food harms health",
    "B1": "People bred to serve the powerful",
    "B2": "Some decide who is fit to be born or live",
    "B3": "People made into weapons and soldiers",
    "B4": "People made as property or spare parts",
    "B5": "Experiments on people without consent",
    "B6": "Genes or bodies taken without consent",
    "B7": "Genetic tests used to sort or track people",
    "B8": "Dangers hidden, witnesses silenced",
    "B9": "Women forced to bear children for a plan",
    "C1": "People labelled as born bad",
    "C2": "Copies with no self of their own",
    "C3": "Children as products",
    "C4": "Family ties confused or broken",
    "C5": "Defying death",
    "D1": "The genetically different hated and hunted",
    "D2": "A child rejected for its origin",
    "D3": "People turn on scientists",
    "other": "Other (no warning of the list)",
}
GROUPS = (
    ("A", "What genetics makes will harm us"),
    ("B", "The powerful will use genetics against people"),
    ("C", "Genetics will change how we see people"),
    ("D", "People's reaction"),
    ("o", "Other"),
)
N_WORKS = 86  # the works of the open reading (plan.json); the 12 test works are not in it

# Validated categorical slot 1 of the dataviz palette (light), and a lighter step of the same hue.
_BOTH = "#257de0"
_ONE = "#a9cbf2"
_TEXT, _MUTED, _GRID = "#191919", "#666666", "#e6e6e6"


@dataclass(frozen=True, slots=True)
class WarningCount:
    code: str
    n_works: int
    n_both: int
    titles: tuple[str, ...]


def get_code(code: str, imdb_id: str, reader: str) -> str:
    if code == "B1" and (imdb_id, reader) in _B9_WORKS:
        return "B9"
    if code == "X other":
        return _OTHER_TO.get(imdb_id, "other")
    return code


def count_warnings(entries: Sequence[Mapping], assigned: Sequence[Mapping]) -> tuple[WarningCount, ...]:
    titles = {e["imdb_id"]: e["title"] for e in entries}
    readers: dict[str, dict[str, set[str]]] = {}
    for row in assigned:
        for code in row["codes"]:
            if code == "X out":
                continue  # rule breaks (fear of contagion, heredity in itself): not warnings
            mapped = get_code(code, row["imdb_id"], row["reader"])
            readers.setdefault(mapped, {}).setdefault(row["imdb_id"], set()).add(row["reader"])
    return tuple(
        WarningCount(
            code=code,
            n_works=len(works),
            n_both=sum(len(r) == 2 for r in works.values()),  # noqa: PLR2004 (two readers)
            titles=tuple(sorted(titles[w] for w in works)),
        )
        for code, works in sorted(readers.items())
    )


def format_svg(counts: Sequence[WarningCount]) -> str:
    by_code = {c.code: c for c in counts}
    label_w, bar_w, row_h, head_h, top = 330, 360, 22, 30, 70
    scale = bar_w / max(c.n_works for c in counts)
    rows: list[str] = []
    y = top
    for prefix, heading in GROUPS:
        group = sorted(
            (c for c in counts if (c.code[0] == prefix) or (prefix == "o" and c.code == "other")),
            key=lambda c: (-c.n_works, -c.n_both, c.code),
        )
        if not group:
            continue
        rows.append(f"<text x='12' y='{y + 18}' font-weight='600' fill='{_TEXT}'>{escape(heading)}</text>")
        y += head_h
        for c in group:
            x0 = label_w
            w_both, w_one = c.n_both * scale, (c.n_works - c.n_both) * scale
            tip = escape(f"{LABELS[c.code]}: {c.n_works} works, {c.n_both} found by both readers. "
                         + "; ".join(c.titles))
            rows.append(f"<g><title>{tip}</title>")
            rows.append(f"<text x='{label_w - 10}' y='{y + 15}' text-anchor='end' fill='{_TEXT}'>"
                        f"{escape(LABELS[c.code])}</text>")
            if w_both:
                rows.append(f"<rect x='{x0}' y='{y + 4}' width='{w_both:.1f}' height='14' rx='2' fill='{_BOTH}'/>")
            if w_one:
                gap = 2 if w_both else 0
                rows.append(f"<rect x='{x0 + w_both + gap:.1f}' y='{y + 4}' width='{max(w_one - gap, 1):.1f}' "
                            f"height='14' rx='2' fill='{_ONE}'/>")
            rows.append(f"<text x='{x0 + w_both + w_one + 6:.1f}' y='{y + 15}' fill='{_MUTED}'>"
                        f"{c.n_works}</text></g>")
            y += row_h
        y += 8
    height = y + 30
    width = label_w + bar_w + 60
    grid = "".join(
        f"<line x1='{label_w + t * scale:.1f}' x2='{label_w + t * scale:.1f}' y1='{top}' y2='{y - 8}' "
        f"stroke='{_GRID}'/><text x='{label_w + t * scale:.1f}' y='{y + 8}' text-anchor='middle' "
        f"fill='{_MUTED}' font-size='11'>{t}</text>"
        for t in range(0, max(c.n_works for c in counts) + 1, 5)
    )
    legend = (
        f"<rect x='{label_w}' y='44' width='12' height='12' rx='2' fill='{_BOTH}'/>"
        f"<text x='{label_w + 18}' y='54' fill='{_TEXT}'>found by both readers</text>"
        f"<rect x='{label_w + 175}' y='44' width='12' height='12' rx='2' fill='{_ONE}'/>"
        f"<text x='{label_w + 193}' y='54' fill='{_TEXT}'>by one reader only</text>"
    )
    title = (f"<text x='12' y='24' font-size='16' font-weight='600' fill='{_TEXT}'>What the works warn about: "
             f"works out of {N_WORKS}</text>")
    note = (f"<text x='12' y='{height - 6}' font-size='11' fill='{_MUTED}'>Open reading of {N_WORKS} trial works "
            "by two readers (test run, draft list). The trial over-represents eugenics and early works.</text>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' "
            f"font-family='system-ui, sans-serif' font-size='13'><rect width='100%' height='100%' fill='#ffffff'/>"
            f"{title}{legend}{grid}{''.join(rows)}{note}</svg>\n")


def count_groups(entries: Sequence[Mapping], assigned: Sequence[Mapping]) -> dict[str, int]:
    """Works with at least one warning of each class, by either reader (`other` and `X out` left out)."""
    works: dict[str, set[str]] = {prefix: set() for prefix, _ in GROUPS if prefix != "o"}
    for row in assigned:
        for code in row["codes"]:
            if code == "X out":
                continue
            mapped = get_code(code, row["imdb_id"], row["reader"])
            if mapped != "other":
                works[mapped[0]].add(row["imdb_id"])
    return {prefix: len(ids) for prefix, ids in works.items()}


def format_group_svg(n_by_group: Mapping[str, int]) -> str:
    label_w, bar_w, row_h, top = 330, 360, 34, 56
    scale = bar_w / N_WORKS
    rows: list[str] = []
    y = top
    for prefix, heading in sorted(((p, h) for p, h in GROUPS if p in n_by_group), key=lambda g: -n_by_group[g[0]]):
        n = n_by_group[prefix]
        rows.append(f"<g><title>{escape(heading)}: {n} of {N_WORKS} works</title>"
                    f"<text x='{label_w - 10}' y='{y + 19}' text-anchor='end' fill='{_TEXT}'>{escape(heading)}</text>"
                    f"<rect x='{label_w}' y='{y + 6}' width='{n * scale:.1f}' height='18' rx='2' fill='{_BOTH}'/>"
                    f"<text x='{label_w + n * scale + 6:.1f}' y='{y + 19}' fill='{_MUTED}'>{n}</text></g>")
        y += row_h
    grid = "".join(
        f"<line x1='{label_w + t * scale:.1f}' x2='{label_w + t * scale:.1f}' y1='{top}' y2='{y}' stroke='{_GRID}'/>"
        f"<text x='{label_w + t * scale:.1f}' y='{y + 16}' text-anchor='middle' fill='{_MUTED}' font-size='11'>{t}</text>"
        for t in range(0, N_WORKS + 1, 10)
    )
    height, width = y + 70, label_w + bar_w + 50
    title = (f"<text x='12' y='24' font-size='16' font-weight='600' fill='{_TEXT}'>What the works warn about: "
             f"works out of {N_WORKS}</text>")
    note = (f"<text x='12' y='{height - 24}' font-size='11' fill='{_MUTED}'>A work counts in each class it warns "
            "about. Open reading of the trial works (test run).</text>"
            f"<text x='12' y='{height - 8}' font-size='11' fill='{_MUTED}'>The trial over-represents eugenics and "
            "early works.</text>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' "
            f"font-family='system-ui, sans-serif' font-size='13'><rect width='100%' height='100%' fill='#ffffff'/>"
            f"{title}{grid}{''.join(rows)}{note}</svg>\n")


def write_csv(counts: Sequence[WarningCount], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["code", "warning", "n_works", "n_both_readers", "works"])
        for c in counts:
            out.writerow([c.code, LABELS[c.code], c.n_works, c.n_both, "|".join(c.titles)])


def main() -> None:
    with (_HERE / "entries.json").open(encoding="utf-8") as f:
        entries = json.load(f)
    with (_HERE / "assigned.json").open(encoding="utf-8") as f:
        assigned = json.load(f)
    counts = count_warnings(entries, assigned)
    write_csv(counts, _HERE / "warning_counts.csv")
    (_HERE / "warnings_bars.svg").write_text(format_svg(counts), encoding="utf-8")
    n_by_group = count_groups(entries, assigned)
    with (_HERE / "group_counts.csv").open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["class", "n_works", "of_works"])
        for prefix, heading in GROUPS:
            if prefix in n_by_group:
                out.writerow([heading, n_by_group[prefix], N_WORKS])
    (_HERE / "warnings_groups.svg").write_text(format_group_svg(n_by_group), encoding="utf-8")
    print(f"{len(counts)} warnings, {len({e['imdb_id'] for e in entries})} works with entries")


if __name__ == "__main__":
    main()
