"""The proposed figure: figure.csv (tensions) and subtype_answers.csv (what is at issue in two of them) as bars of entries, siding with the
first good at the left, unsettled in the middle, with the second good at the right. Writes figure.svg and figure_subtypes.csv.
Run after resolutions.py: uv run runs/explore/moral_resolutions/figure.py"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILL = {"pole_1_loss": "#1c5cab", "pole_1_no_loss": "#86b6ef", "compromise": "#8f8e89", "open": "#dcdbd6", "tragic": "#4a4a47",
        "pole_2_no_loss": "#f0a582", "pole_2_loss": "#b8430f"}
NAME = {"pole_1_loss": "first good, loss shown", "pole_1_no_loss": "first good, no loss recorded", "compromise": "compromise", "open": "left open",
        "tragic": "tragic", "pole_2_no_loss": "second good, no loss recorded", "pole_2_loss": "second good, loss shown"}
WHITE = {"pole_1_loss", "pole_2_loss", "tragic", "compromise"}
SUB = [("MT-A2", "subtype", "origins", "Known: somebody's origins"), ("MT-A2", "subtype", "hidden_fact", "Known: another hidden fact"),
       ("MT-A2", "subtype", "inquiry", "Known: a finding or data"), ("MT-A2", "subtype", "health", "Known: a diagnosis or risk"),
       ("MT-A1", "ground", "child_or_love", "Making: to have or recover someone"), ("MT-A1", "ground", "heal", "Making: to heal"),
       ("MT-A1", "ground", "improve", "Making: to improve people"), ("MT-A1", "ground", "security", "Making: for security")]
LEFT, WIDTH, ROW, W = 300, 560, 30, 960
INK, MUTED = "#1a1a1a", "#5c5c5c"
rows = list(csv.DictReader((HERE / "figure.csv").open(encoding="utf-8")))
answers = {(r["code"], r["axis"], r["value"]): r for r in csv.DictReader((HERE / "subtype_answers.csv").open(encoding="utf-8")) if r["rows"] == "all"}
subs = [{"label": label, **answers[c, a, v]} for c, a, v, label in SUB]
with (HERE / "figure_subtypes.csv").open("w", encoding="utf-8", newline="") as out:
    w = csv.DictWriter(out, list(subs[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(subs)
p, y = [], 104


def text(x, y, s, size=12, anchor="start", fill=INK, weight=400):
    p.append(f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' text-anchor='{anchor}' fill='{fill}' font-weight='{weight}'>{s}</text>")


def bar(label, r, y):
    n = sum(int(r[k]) for k in FILL)
    text(LEFT - 12, y + 15, label, 12.5, "end")
    x = LEFT
    for k in FILL:
        v = int(r[k])
        if not v:
            continue
        width = WIDTH * v / n
        p.append(f"<g><title>{label}: {NAME[k]}, {v} of {n}</title><rect x='{x + 1:.1f}' y='{y}' width='{width - 2:.1f}' height='20' rx='2' fill='{FILL[k]}'/></g>")
        text(x + width / 2, y + 14.5, v, 11, "middle", "#ffffff" if k in WHITE else INK)
        x += width
    text(LEFT + WIDTH + 14, y + 15, f"{n} in {r['works']} works", 11.5, fill=MUTED)


text(20, 30, "How stories about genetics resolve a conflict between two goods", 18, weight=600)
x = 20
for i, k in enumerate(FILL):
    if i == 4:
        x = 20
    yy = 50 + 20 * (i // 4)
    p.append(f"<rect x='{x}' y='{yy}' width='12' height='12' rx='2' fill='{FILL[k]}'/>")
    text(x + 18, yy + 10.5, NAME[k], 12)
    x += 18 + 6.6 * len(NAME[k]) + 26
text(20, y + 12, "A. The twelve tensions (first good / second good)", 13.5, weight=600)
y += 26
for r in rows:
    bar(r["tension"][0].upper() + r["tension"][1:], r, y)
    y += ROW
y += 18
text(20, y + 12, "B. Two of them by what is at issue", 13.5, weight=600)
y += 26
for r in subs:
    bar(r["label"], r, y)
    y += ROW
y += 16
for line in ("Each bar is all the entries of a row; the numbers are entries. The side is the one the story endorses, not the one that wins.",
             "In B, the first good is not knowing, or the natural order. One reader set the kinds with the answers hidden.",
             "B leaves out 26 “making” entries with other or rarer purposes; figure_subtypes.csv and subtype_answers.csv have the numbers.",
             "Left out: one entry whose story has no ending. “No loss recorded” does not mean that the story shows none."):
    text(20, y, line, 11.5, fill=MUTED)
    y += 17
svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{W + 40}' height='{y}' viewBox='0 0 {W + 40} {y}' font-family='Helvetica, Arial, sans-serif'><rect width='100%' height='100%' fill='#ffffff'/>" + "\n".join(p) + "</svg>\n"
(HERE / "figure.svg").write_text(svg, encoding="utf-8")
