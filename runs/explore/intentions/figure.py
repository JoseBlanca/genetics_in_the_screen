"""Draw intention_outcome.svg from by_work_counts.csv (by_work.py): uv run runs/explore/intentions/figure.py"""

import csv
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "code/analysis"))
import framing_bars as B  # noqa: E402

COLUMNS = (("nature_research", "Naturalists"), ("medical_research", "Medical research"), ("genetic_research", "Genetic research"), ("medical_practice", "Medical practice"), ("genetic_technology", "Genetic technology"))
SIDES = (("Seeking knowledge (science)", 0, 2), ("Applying it (technology)", 3, 4))
GROUPS = (("all mean well", ("All mean", "well")), ("somebody selfish or to harm", ("Somebody", "is selfish")))
OUTCOMES = (("positive", "Turns out well", "#008300"), ("neutral", "Neither", "#8a8984"), ("mixed", "Good and harm alike", "#eda100"), ("negative", "Turns out harmful", "#e34948"))
LEFT, COL, GAP, SPLIT, BAR, TOP, HEIGHT, MIN_LABEL = 60, 150, 28, 26, 68, 190, 300, 0.06
X_OF = [LEFT + k * (COL + GAP) + (SPLIT if k > 2 else 0) for k in range(5)]  # noqa: PLR2004
WIDTH = X_OF[-1] + COL + 24


def main() -> None:
    counts, size = {}, {}
    with (HERE / "by_work_counts.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            counts[r["cell"], r["group"], r["turns_out"]], size[r["cell"], r["group"]] = int(r["works_with_it"]), int(r["works"])
    middle = B.Style(size=12, anchor="middle")
    parts = [B.format_text(20, 34, "Do good intentions turn out well?", B.Style(size=20, weight=600)),
             B.format_text(20, 57, "How the work of the field turns out in films and TV fiction, when all its central practitioners mean well and when somebody does not.", B.Style(colour=B.MUTED))]
    x = 20
    for _, name, colour in OUTCOMES:
        parts += [f"<rect x='{x}' y='78' width='13' height='13' rx='2' fill='{colour}'/>", B.format_text(x + 19, 89, name)]
        x += 50 + round(6.8 * len(name))
    for title, first, last in SIDES:
        parts += [B.format_text(X_OF[first], 128, title, B.Style(size=14, weight=600)), f"<line x1='{X_OF[first]}' x2='{X_OF[last] + COL}' y1='135' y2='135' stroke='#8a8a8a'/>"]
    for tick in (0, 0.5, 1):
        y = TOP + (1 - tick) * HEIGHT
        parts += [f"<line x1='{LEFT - 6}' x2='{WIDTH - 24}' y1='{y}' y2='{y}' stroke='{B.RULE}'/>", B.format_text(LEFT - 12, y + 4, f"{tick:.0%}", B.Style(size=11, colour=B.MUTED, anchor="end"))]
    for x0, (cell, name) in zip(X_OF, COLUMNS, strict=True):
        parts.append(B.format_text(x0, 158, name, B.Style(size=14, weight=600)))
        for k, (group, words) in enumerate(GROUPS):
            x, y, n = x0 + k * (COL - BAR), float(TOP + HEIGHT), size[cell, group]
            for outcome, label, colour in reversed(OUTCOMES):  # harmful at the bottom, on one base line
                share = counts[cell, group, outcome] / n
                if not share:
                    continue
                y -= share * HEIGHT
                tip = escape(f"{name}, {group}: {label.lower()}, {share:.0%} ({counts[cell, group, outcome]} of {n} works)")
                parts.append(f"<rect x='{x}' y='{y:.1f}' width='{BAR}' height='{max(share * HEIGHT - 2, 0.5):.1f}' fill='{colour}'><title>{tip}</title></rect>")
                if share >= MIN_LABEL:
                    ink = B.INK if outcome == "mixed" else "#ffffff"
                    parts.append(B.format_text(x + BAR / 2, y + share * HEIGHT / 2 + 4, f"{share:.0%}", B.Style(size=14, weight=600, colour=ink, anchor="middle")))
            parts += [B.format_text(x + BAR / 2, TOP + HEIGHT + 20 + 15 * i, line, middle) for i, line in enumerate(words)]
            parts.append(B.format_text(x + BAR / 2, TOP + HEIGHT + 53, f"{n} works", B.Style(size=11, colour=B.MUTED, anchor="middle")))
    left_out = {c: sum(v for (cell, g), v in size.items() if cell == c and g == "not stated for some") for c, _ in COLUMNS}
    y = TOP + HEIGHT + 86
    for line in ("Intentions from the practitioners' own point of view. To mean well: to help, to know, to serve a cause (eugenics too), to defend one's country, or for a loved one.",
                 "Selfish: money, power, prestige, revenge, to harm, to invade, or a private goal; also when mixed with good intentions. Knowledge for its own sake and for fame cannot be told apart.",
                 "How it turns out: the coders' judgement of the field's work in the whole story, not of each person's acts.",
                 "A work counts once in a column, and a genetics work can be in both of its columns.",
                 "Left out: works without a central practitioner, and those where the intention of somebody central is not stated and nobody is selfish",
                 f"({', '.join(f'{n.lower()} {left_out[c]}' for c, n in COLUMNS)})."):
        parts.append(B.format_text(20, y, line, B.Style(size=11, colour=B.MUTED)))
        y += 16
    (HERE / "intention_outcome.svg").write_text(B.format_svg(parts, width=WIDTH, height=y + 4), encoding="utf-8")


if __name__ == "__main__":
    main()
