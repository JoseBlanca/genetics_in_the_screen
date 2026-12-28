"""The warnings of genetics, medical research and medical practice side by side: uv run runs/explore/warnings_by_field/figure.py

Exploration, not reviewed (README.md). Writes counts.csv (every warning) and warnings_by_field.svg (those of MIN_SHARE or more in some field)."""

import csv
import json
import sys
from collections import Counter
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code/analysis"))
import framing_bars as B  # noqa: E402
import storyline_portrayal as S  # noqa: E402

HERE, V1 = Path(__file__).resolve().parent, ROOT / "results/why_they_fear_us/v1"
MIN_SHARE = 0.08  # chosen by the session, to keep the figure readable
NOT_ASKED = "not_asked"  # E and F were added after the genetics works were coded
GROUPS = (
    ("Harm to those it is tried on", (("A6", "Untested or flawed: they sicken or die"), ("B5", "Experiments without consent"),
        ("B8", "Dangers hidden, those who know silenced"), ("B6", "Genes, cells or bodies taken and used"))),
    ("What is created gets out of hand", (("A5", "Changed people become monsters"), ("A7", "Creations turn on their makers"), ("A1", "Dangerous creatures escape and kill"),
        ("A2", "Deadly germs escape and spread"))),
    ("Power over others", (("B3", "People or beings made into weapons"), ("B4", "Beings made as property or spare parts"), ("A3", "Germs made into weapons"),
        ("A8", "A superior kind replaces us"))),
    ("How we see each other", (("D1", "Those made or born different are hated"), ("C4", "Family ties confused or broken"), ("C2", "Copies with no self, or who replace us"))),
    ("Care that fails the patient", (("E2", "Care denied or sacrificed"), ("E4", "Patients deceived, trust abused"), ("E1", "Error, carelessness or neglect"),
        ("E3", "Treatment or confinement forced"), ("E5", "Treatment that costs too much or never stops"))),
    ("", (("other", "Other warnings, outside our list"),)),
)
FIELDS = (("genetics", "Genetics", "storylines"), ("research", "Medical research", "works"), ("treating", "Medical practice", "works"))


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def count_genetics() -> tuple[Counter, int]:
    codings = V1 / "inputs/codings"
    storylines = S.make_storylines(S.read_works(codings / "works.csv"), S.read_units(codings / "units.csv"))
    rated = storylines[~storylines["portrayal"].isin(["not_rated"])]
    keys = set(zip(rated["imdb_id"], rated["unit"], strict=True))
    found = {(r["imdb_id"], r["unit"], r["warning"]) for r in read_csv(codings / "warnings.csv") if r["stance"] != "rejected"}
    counts = Counter(w for i, u, w in found if (i, u) in keys)
    kept = {r["warning"]: int(r["n_storylines"]) for r in read_csv(V1 / "fears/warning_counts.csv")}
    if wrong := {w: (n, counts[w]) for w, n in kept.items() if counts[w] != n}:
        raise ValueError(f"not the counts of results/why_they_fear_us/v1/fears: {wrong}")
    return counts, len(keys)


def count_medicine(activity: str, field: str) -> tuple[Counter, int]:
    ids = [r["imdb_id"] for r in read_csv(V1 / "inputs/medicine.csv") if r["activity"] == activity and r["portrayal"] not in ("not_coded", "not_driving")]
    counts: Counter = Counter()
    for i in ids:
        entries = json.loads((ROOT / f"runs/shared/codings/{i}/warnings.json").read_text(encoding="utf-8"))["entries"]
        counts.update({e["warning"] for e in entries if field in e["field"] and e["stance"] != "rejected"})
    return counts, len(ids)


def draw(counts: dict[str, tuple[Counter, int]]) -> str:
    left, col, gap, scale, row, bar = 330, 170, 24, 300, 23, 14  # scale: pixels for 100%
    x_of = {f: left + k * (col + gap) for k, (f, _, _) in enumerate(FIELDS)}
    width = left + 3 * col + 2 * gap + 20
    muted, head = B.Style(size=12, colour=B.MUTED), B.Style(size=13, weight=600)
    parts = [B.format_text(20, 34, "What stories warn of: genetics, medical research and medical practice", B.Style(size=19, weight=600)),
             B.format_text(20, 57, "Films and TV fiction. Share of the stories of each field that carry each warning; a story can carry several.", B.Style(colour=B.MUTED))]
    for f, name, unit in FIELDS:
        parts += [B.format_text(x_of[f], 90, name, B.Style(size=15, weight=600)), B.format_text(x_of[f], 107, f"{counts[f][1]} {unit}", muted)]
    y = 122
    for title, warnings in GROUPS:
        y += 12
        if title:
            parts.append(B.format_text(20, y + 14, title, head))
            y += row
        top = y
        for code, label in warnings:
            parts.append(B.format_text(left - 14, y + 12, label, B.Style(size=13, anchor="end")))
            for f, name, unit in FIELDS:
                found, n = counts[f]
                x = x_of[f]
                if f == "genetics" and code[0] == "E":
                    parts.append(B.format_text(x + 6, y + 12, "not asked", B.Style(size=11, colour=B.MUTED)))
                    continue
                share = found[code] / n
                w = share * scale
                if found[code]:
                    r = min(3, w / 2)
                    tip = escape(f"{name}: {label}, {found[code]} of {n} {unit}")
                    parts.append(f"<path d='M{x} {y} H{x + w - r:.1f} Q{x + w:.1f} {y} {x + w:.1f} {y + r:.1f} V{y + bar - r:.1f} Q{x + w:.1f} {y + bar} {x + w - r:.1f} {y + bar} H{x} Z' "
                                 f"fill='#2a78d6'><title>{tip}</title></path>")
                parts.append(B.format_text(x + w + 6, y + 12, f"{share:.0%}" if found[code] else "0", B.Style(size=12, colour=B.INK if found[code] else B.MUTED)))
            y += row
        parts += [f"<line x1='{x}' x2='{x}' y1='{top - 4}' y2='{y - 4}' stroke='#c9c9c9'/>" for x in x_of.values()]
    y += 22
    for line in (f"Shown: warnings in at least {MIN_SHARE:.0%} of the stories of some field. Warnings that the story shows to be unfounded are left out.",
                 "Not asked: the warnings about care were added after the genetics works were coded.",
                 "Series: one episode each in medicine; in genetics, each coded storyline counts. Some works count in more than one field."):
        parts.append(B.format_text(20, y, line, B.Style(size=11, colour=B.MUTED)))
        y += 16
    return B.format_svg(parts, width=width, height=y + 4)


def main() -> None:
    counts = {"genetics": count_genetics(), "research": count_medicine("research", "medical_research"), "treating": count_medicine("treating", "medical")}
    codes = sorted({w for found, _ in counts.values() for w in found})
    shown = {code for _, warnings in GROUPS for code, _ in warnings}
    due = {w for w in codes if any(found[w] / n >= MIN_SHARE for found, n in counts.values())}
    if shown != due:
        raise ValueError(f"shown and not due: {shown - due}; due and not shown: {due - shown}")
    with (HERE / "counts.csv").open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["warning", "field", "stories_with_it", "stories", "share"])
        for w in codes:
            for field, (found, n) in counts.items():
                asked = field != "genetics" or w[0] not in "EF"
                out.writerow([w, field, *((found[w], n, f"{found[w] / n:.3f}") if asked else (NOT_ASKED, n, NOT_ASKED))])
    (HERE / "warnings_by_field.svg").write_text(draw(counts), encoding="utf-8")


if __name__ == "__main__":
    main()
