"""Draws faults.svg from works.csv and genetics_storylines.csv: how medical research and genetics research are
portrayed, by consent, harm, aim and benefit. Run (after faults.py and genetics.py): uv run <this file>"""
import csv
from collections import Counter
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
VALUES = (("negative", "Negative", "#e34948", "#ffffff"), ("mixed", "Mixed", "#eda100", "#1d1f23"),
          ("neutral", "Neutral", "#8a8984", "#ffffff"), ("positive", "Positive", "#008300", "#ffffff"))
INK, MUTED, RULE = "#1d1f23", "#5c5e63", "#dcdcd8"
FEW = 15  # paler below, as in the v1 figures
CUTS = (
    ("", (("All", {}),)),
    ("Were people used without consent?", (("Yes: forced, deceived or not told", {"wrong": "violated"}), ("None recorded", {"wrong": "not violated"}))),
    ("Was anyone hurt?", (("Yes, in body or mind", {"harm": "harm"}), ("No", {"harm": "no harm"}))),
    ("Does a researcher want to help others?", (("No", {"good_aim": "no helping"}), ("Yes", {"good_aim": "helping"}))),
    ("Does anyone benefit?", (("No", {"benefit": "no"}), ("Yes, in body or mind", {"benefit": "yes"}))),
    ("None of the first three problems", (("No misuse or harm, and a wish to help", {"wrong": "not violated", "harm": "no harm", "good_aim": "helping"}),)),
)
LEFT, PLOT, BAR = 400, 480, 22
WIDTH = LEFT + PLOT + 130


def text(x, y, words, size=13, colour=INK, weight=400, anchor="start"):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{colour}' font-weight='{weight}' "
            f"text-anchor='{anchor}'>{escape(words)}</text>")


def bar(rows, y, name, unit, where):
    n, counts, at = len(rows), Counter(r["portrayal"] for r in rows), LEFT
    assert sum(counts[v] for v, *_ in VALUES) == n
    out = [text(LEFT - 10, y + 15.5, name, 12, MUTED, anchor="end"), f"<g opacity='{0.5 if n < FEW else 1}'>"]
    labels = []
    for value, label, colour, ink in VALUES:
        share = counts[value] / n
        width = share * PLOT
        if width:
            out.append(f"<rect x='{at:.1f}' y='{y}' width='{max(width - 2, 0.5):.1f}' height='{BAR}' fill='{colour}'>"
                       f"<title>{escape(f'{where}, {name}: {label.lower()} {share:.0%} ({counts[value]} of {n})')}</title></rect>")
        if share >= 0.055:
            labels.append(text(at + width / 2 - 1, y + 15.5, f"{share:.0%}", 12, INK if n < FEW else ink, 600, "middle"))
        at += width
    return [*out, "</g>", *labels, text(LEFT + PLOT + 8, y + 15.5, f"{n} {unit}", 11.5, MUTED)]


def main():
    read = lambda name: list(csv.DictReader((HERE / name).open(encoding="utf-8")))
    medical = read("works.csv")
    genetics = [r for r in read("genetics_storylines.csv") if r["research"] == "yes"]
    out = [text(20, 34, "What goes with a bad image of research?", 20, weight=600),
           text(20, 57, "How films and TV fiction portray medical research and genetics research. Each bar adds up to 100%.", 13, MUTED)]
    at = LEFT
    for _, label, colour, _ in VALUES:
        out += [f"<rect x='{at}' y='76' width='13' height='13' rx='2' fill='{colour}'/>", text(at + 19, 87, label)]
        at += 44 + 8 * len(label)
    y = 108
    for heading, cuts in CUTS:
        if heading:
            out += [f"<line x1='20' x2='{WIDTH - 20}' y1='{y}' y2='{y}' stroke='{RULE}'/>", text(20, y + 21, heading, 14, weight=600)]
            y += 32
        for label, want in cuts:
            keep = lambda rows: [r for r in rows if all(r[k] == v for k, v in want.items())]
            out.append(text(20, y + 15.5, label, 13, weight=400 if heading else 600))
            out += bar(keep(medical), y, "Medical", "works", label)
            out += bar(keep(genetics), y + BAR + 3, "Genetics", "storylines", label)
            y += 2 * BAR + 15
        y += 3
    y += 12
    for line in (f"Pale: fewer than {FEW}. Genetics research: someone trained experiments, seeks knowledge, or makes or changes something.",
                 "The coding rules count the harm of an experiment against research, so part of the effect of harm is built in.",
                 "Harm to a being that genetics made is not counted. Exploratory: not weighted by the draws, not reviewed."):
        out.append(text(20, y, line, 11, MUTED))
        y += 16
    svg = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {WIDTH} {y}' width='{WIDTH}' height='{y}' "
           "font-family='system-ui, -apple-system, Segoe UI, sans-serif'>",
           f"<rect width='{WIDTH}' height='{y}' fill='#ffffff'/>", *out, "</svg>"]
    (HERE / "faults.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
