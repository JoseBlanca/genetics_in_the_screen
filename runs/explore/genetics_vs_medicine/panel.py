"""Draws panel.svg from shares.csv: practising doctors, medical researchers and geneticists, by how the
work portrays what they do (left) and how it shows the people (right).

Run (after compare.py): uv run runs/explore/genetics_vs_medicine/panel.py
"""

import csv
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
GROUPS = (("treating", "Practising doctors", "treating patients"),
          ("research", "Medical researchers", "seeking knowledge or cures"),
          ("genetics", "Geneticists", "all works about genetics"))
# worst to best, in the colours of the v1 figures; ink that reads on each
PORTRAYAL = (("negative", "Negative", "#e34948", "#ffffff"), ("mixed", "Mixed", "#eda100", "#1d1f23"),
             ("neutral", "Neutral", "#8a8984", "#ffffff"), ("positive", "Positive", "#008300", "#ffffff"))
PERSON = (("villain", "Villain", "#e34948", "#ffffff"), ("ambivalent", "Ambivalent", "#eda100", "#1d1f23"),
          ("neutral", "Neutral", "#8a8984", "#ffffff"), ("hero", "Hero", "#008300", "#ffffff"))
INK, MUTED = "#1d1f23", "#5c5e63"
LEFT, PLOT, GAP, BAR, ROW, TOP = 230, 380, 50, 40, 82, 150
WIDTH = LEFT + 2 * PLOT + GAP + 24
MIN_LABEL = 0.05  # narrower segments have their number only in the tooltip


def text(x, y, words, size=13, colour=INK, weight=400, anchor="start"):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{colour}' font-weight='{weight}' "
            f"text-anchor='{anchor}'>{escape(words)}</text>")


def panel(shares, x, heading, question, values):
    out = [text(x, 98, heading, 15, weight=600)]
    at = x
    for _, label, colour, _ in values:
        out += [f"<rect x='{at}' y='114' width='12' height='12' rx='2' fill='{colour}'/>", text(at + 17, 124.5, label, 12)]
        at += 36 + 7 * len(label)
    for i, (group, name, _) in enumerate(GROUPS):
        y, at = TOP + i * ROW, x
        rows = {v: shares[group, question, v] for v, *_ in values}
        total = sum(float(r["share"]) for r in rows.values())
        assert abs(total - 1) < 0.005, (group, question, total)
        for value, label, colour, ink in values:
            share = float(rows[value]["share"])
            width = share / total * PLOT
            if width:
                tip = f"{name}: {label.lower()} {share:.0%}"
                out.append(f"<rect x='{at:.1f}' y='{y}' width='{max(width - 2, 0.5):.1f}' height='{BAR}' fill='{colour}'>"
                           f"<title>{escape(tip)}</title></rect>")
                if share >= MIN_LABEL:
                    out.append(text(at + width / 2 - 1, y + BAR / 2 + 5, f"{share:.0%}", 14 if share >= 0.08 else 11, ink, 600, "middle"))
            at += width
        n, people = rows[values[0][0]]["n"], sum(int(r["count"]) for r in rows.values())
        unit = "storylines" if group == "genetics" else "works"
        out.append(text(x, y + BAR + 16, f"{people} people in {n} {unit}" if question == "person" else f"{n} {unit}", 11.5, MUTED))
    return out


def main():
    with (HERE / "shares.csv").open(encoding="utf-8") as f:
        shares = {(r["cut"], r["question"], r["value"]): r for r in csv.DictReader(f)}
    out = [text(20, 34, "Doctors, medical researchers and geneticists on screen", 20, weight=600),
           text(20, 57, "Films and TV fiction. Each bar adds up to 100%.", 13, MUTED)]
    for i, (_, name, what) in enumerate(GROUPS):
        y = TOP + i * ROW
        out += [text(20, y + 18, name, 15, weight=600), text(20, y + 35, what, 12, MUTED)]
    out += panel(shares, LEFT, "How the story portrays their field", "portrayal", PORTRAYAL)
    out += panel(shares, LEFT + PLOT + GAP, "How the story shows the people", "person", PERSON)
    y = TOP + 3 * ROW + 8
    for line in ("People: trained scientists and clinicians who do the work themselves and whom the story judges; each work or storyline has one vote.",
                 "Series: one episode each in medicine; in genetics, each coded storyline counts. A work that shows both treating and research can be in both rows.",
                 "Exploratory: not weighted by the draws, not reviewed."):
        out.append(text(20, y, line, 11, MUTED))
        y += 16
    height = y + 4
    svg = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {WIDTH} {height}' width='{WIDTH}' height='{height}' "
           "font-family='system-ui, -apple-system, Segoe UI, sans-serif'>",
           f"<rect width='{WIDTH}' height='{height}' fill='#ffffff'/>", *out, "</svg>"]
    (HERE / "panel.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
