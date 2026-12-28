"""The main figure and the supplement, from the tables of this folder. Run after analysis.py: uv run runs/explore/technology_subject_and_fear/figures.py"""
from html import escape

import pandas as pd
from common import OUT

LOSS, USE, BOTH, NONE = "#1c5cab", "#eb6834", "#3d3c39", "#e4e3df"
GOOD, MIXED, BAD = "#4a3aa7", "#c9c5ee", "#c2417c"
INK, SOFT, GRID = "#0b0b0b", "#52514e", "#e4e3df"
cells = pd.read_csv(OUT / "cells.csv")
four = pd.read_csv(OUT / "four_states.csv")
whose = pd.read_csv(OUT / "whose_loss_of_control.csv")
con = pd.read_csv(OUT / "contrasts.csv")
imp = pd.read_csv(OUT / "what_explains.csv")
per = pd.read_csv(OUT / "by_period.csv")


class Svg:
    def __init__(self, w, h, title, desc):
        self.w, self.h = w, h
        self.out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Helvetica, Arial, sans-serif" role="img"><title>{escape(title)}</title><desc>{escape(desc)}</desc><rect width="{w}" height="{h}" fill="#ffffff"/>']

    def text(self, x, y, s, size=11, fill=INK, anchor="start", weight="normal"):
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(s))}</text>')

    def rect(self, x, y, w, h, fill):
        self.out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" fill="{fill}"/>')

    def line(self, x1, y1, x2, y2, stroke=GRID, width=1.0, dash=""):
        self.out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{width}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>')

    def dot(self, x, y, fill, hollow=False, r=4.5):
        self.out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{"#ffffff" if hollow else fill}" stroke="{fill if hollow else "#ffffff"}" stroke-width="{1.8 if hollow else 1.5}"/>')

    def key(self, x, y, items):
        for colour, label in items:
            self.rect(x, y - 9, 10, 10, colour)
            self.text(x + 15, y, label, 11, SOFT)
            x += 27 + 5.7 * len(label)

    def save(self, name):
        (OUT / name).write_text("\n".join([*self.out, "</svg>"]) + "\n")


def cell(t, s, m, o):
    return cells[(cells["sample"] == "v1") & (cells.technique == t) & (cells.subject == s) & (cells["mode"] == m) & (cells.outcome == o)].iloc[0]


GROUPS = [("engineering", "human", "modified", "People, modified by engineering"), ("engineering", "human", "created", "People, created by engineering"), ("cloning", "human", "created", "People, cloned"),
          ("engineering", "human mixed", "any", "Part-human beings, engineered"), ("engineering", "animal", "modified", "Animals, modified by engineering"), ("engineering", "animal", "created", "Animals, created by engineering"), ("cloning", "animal", "created", "Animals, cloned")]


def main_figure():
    v = Svg(960, 800, "Loss of control and use of made and changed beings, by technique and by kind of being", "A: share of beings with each concern in the events and in the warnings. B: whether both concern the same being. C: how the works judge a being's breaking free and its harm.")
    v.text(20, 26, "A", 15, weight="bold")
    v.text(40, 26, "Two concerns about a made or changed being", 13, weight="bold")
    v.key(40, 46, [(LOSS, "loss of control over it"), (USE, "use of it by others")])
    for x0, title, sub, a, b in ((300, "In the events", "it harms others or breaks free; others use or confine it", "loss_facts", "use_facts"), (640, "In what the work warns of", "warnings linked to acts it takes part in", "loss_neutral", "use_neutral")):
        X = lambda p, x0=x0: x0 + 280 * p  # noqa: E731
        v.text(x0, 70, title, 12, weight="bold")
        v.text(x0, 85, sub, 10, SOFT)
        for p in (0, 0.25, 0.5, 0.75, 1):
            v.line(X(p), 95, X(p), 95 + 36 * len(GROUPS))
            v.text(X(p), 110 + 36 * len(GROUPS), f"{p:.0%}" if p in (0, 1) else f"{100 * p:.0f}", 10, SOFT, "middle")
        for i, (t, s, m, label) in enumerate(GROUPS):
            y = 113 + 36 * i
            for o, colour, dy in ((a, LOSS, -6), (b, USE, 6)):
                r = cell(t, s, m, o)
                v.line(X(r.low), y + dy, X(r.high), y + dy, colour, 2)
                v.dot(X(r.share), y + dy, colour, hollow=r.works < 30)
            if x0 == 300:
                v.text(40, y, label, 11)
                v.text(40, y + 13, f"{r.beings} beings, {r.works} works", 10, SOFT)
    v.text(300, 385, "Share of beings, each work with one vote; lines: 95% intervals, works redrawn; hollow: fewer than 30 works", 10, SOFT)
    y0 = 425
    v.text(20, y0, "B", 15, weight="bold")
    v.text(40, y0, "Both concerns, about the same being (events)", 13, weight="bold")
    v.key(40, y0 + 20, [(LOSS, "loss of control"), (BOTH, "both"), (USE, "use"), (NONE, "neither")])
    rows = [("engineering", "human", "People, engineered"), ("cloning", "human", "People, cloned"), ("engineering", "human mixed", "Part-human, engineered"), ("engineering", "animal", "Animals, engineered"), ("cloning", "animal", "Animals, cloned"), ("any", "standing: person", "All with a person's mind"), ("any", "standing: sentient", "All that only feel")]
    for i, (t, s, label) in enumerate(rows):
        r = four[(four["sample"] == "v1") & (four.measure == "facts") & (four.technique == t) & (four.subject == s)].iloc[0]
        y = y0 + 38 + 38 * i + (8 if t == "any" else 0)
        v.text(40, y + 11, label, 11)
        v.text(40, y + 24, f"{r.beings} beings, {r.works} works", 10, SOFT)
        x = 190
        for k, colour in (("loss of control alone", LOSS), ("both", BOTH), ("instrumentalisation alone", USE), ("neither", NONE)):
            w = 270 * r[k]
            v.rect(x, y, w - 2, 20, colour)
            if w > 26:
                v.text(x + w / 2 - 1, y + 14, f"{100 * r[k]:.0f}", 10, INK if colour in (NONE, USE) else "#ffffff", "middle")
            x += w
    v.text(500, y0, "C", 15, weight="bold")
    v.text(520, y0, "How the works judge it when it breaks free or does harm", 13, weight="bold")
    v.key(520, y0 + 20, [(GOOD, "endorsed"), (MIXED, "contested or unmarked"), (BAD, "condemned"), (NONE, "not judged")])
    i = 0
    for event, title in (("breaks free", "Breaks free"), ("turns on its maker", "Harms its maker"), ("harms anybody", "Harms anybody")):
        y = y0 + 48 + 92 * i
        v.text(520, y, title, 11, weight="bold")
        for j, (who, label) in enumerate((("standing: person", "a person's mind"), ("standing: sentient", "only feels"))):
            r = whose[(whose["sample"] == "v1") & (whose.event == event) & (whose.who == who)].iloc[0]
            yy = y + 8 + 32 * j
            v.text(520, yy + 10, label, 11)
            v.text(520, yy + 22, f"{r.beings} in {r.works} works", 10, SOFT)
            x = 640
            for k, colour in (("endorsed", GOOD), ("contested, both or unmarked", MIXED), ("condemned", BAD), ("not_judged", NONE)):
                w = 290 * r[k]
                v.rect(x, yy, w - 2, 20, colour)
                if w > 26:
                    v.text(x + w / 2 - 1, yy + 14, f"{100 * r[k]:.0f}", 10, "#ffffff" if colour in (GOOD, BAD) else INK, "middle")
                x += w
        i += 1
    v.text(520, y0 + 338, "By rule a creature with no will of its own is not judged but left unmarked,", 10, SOFT)
    v.text(520, y0 + 351, "and its maker is judged: compare the shares endorsed, not the rest.", 10, SOFT)
    v.save("figure_main.svg")


def supplement():
    v = Svg(960, 1010, "Contrasts, what the models explain, and change over time", "S1 contrasts in points; S2 deviance explained out of sample; S3 shares by period")
    v.text(20, 26, "S1", 14, weight="bold")
    v.text(48, 26, "Differences in points, as they are and holding other things equal", 13, weight="bold")
    v.text(48, 42, "Filled: as they are. Hollow: holding the other features equal (first sample only). Grey: second sample (batch 7), as they are.", 10, SOFT)
    names = [("H1 technique: cloning less engineering, human beings", "People: cloning less engineering"), ("H1 technique: cloning less engineering, animals", "Animals: cloning less engineering"), ("H2 subject: animal less human", "Animals less people"), ("H2 subject: animal less human, both persons", "Animals less people, both with a person's mind"), ("H3 standing: person less sentient, all but plants", "A person's mind less only feeling"), ("H3 standing: person less sentient, animals", "The same, animals only"), ("H5 creation: created less modified, human beings", "People: created less modified")]
    for c, (o, title) in enumerate((("loss_facts", "Loss of control, events"), ("use_facts", "Use, events"), ("loss_neutral", "Loss of control, warnings"), ("use_neutral", "Use, warnings"))):
        x0 = 300 + 165 * c
        X = lambda d, x0=x0: x0 + 72 + 1.15 * d  # noqa: E731
        v.text(x0 + 72, 66, title, 11, anchor="middle", weight="bold")
        for d in (-50, 0, 50):
            v.line(X(d), 74, X(d), 74 + 44 * len(names), "#a9a8a2" if d == 0 else GRID)
            v.text(X(d), 88 + 44 * len(names), f"{d:+d}" if d else "0", 10, SOFT, "middle")
        for i, (n, label) in enumerate(names):
            y = 92 + 44 * i
            f = con[(con.contrast == n) & (con.outcome == o)]
            one, two = f[f["sample"] == "v1"], f[f["sample"] == "batch 7"]
            colour = LOSS if o.startswith("loss") else USE
            for r, dy, hollow, col in [(one.iloc[0], -9, False, colour), (one.iloc[-1], 1, True, colour)] + ([(two.iloc[0], 11, False, "#8b8a84")] if len(two) else []):
                v.line(X(max(r.low, -60)), y + dy, X(min(r.high, 60)), y + dy, col, 1.8)
                v.dot(X(r.points), y + dy, col, hollow, 3.6)
            if c == 0:
                r = one.iloc[0]
                v.text(48, y, label, 11)
                v.text(48, y + 13, f"{r.works_b} and {r.works_a} works" + (f"; second sample {two.iloc[0].works_b} and {two.iloc[0].works_a}" if len(two) else ""), 10, SOFT)
    y0 = 450
    v.text(20, y0, "S2", 14, weight="bold")
    v.text(48, y0, "How much each set of features explains in works not used to fit (percent of deviance)", 13, weight="bold")
    v.text(48, y0 + 16, "Filled: that set alone. Hollow: what it adds when all the others are already there.", 10, SOFT)
    blocks = list(dict.fromkeys(imp.block))
    for c, (o, title) in enumerate((("loss_facts", "Loss of control, events"), ("use_facts", "Use, events"), ("loss_neutral", "Loss of control, warnings"), ("use_neutral", "Use, warnings"))):
        x0 = 200 + 190 * c
        X = lambda d, x0=x0: x0 + 25 + 650 * d  # noqa: E731
        v.text(x0 + 80, y0 + 38, title, 11, anchor="middle", weight="bold")
        for d in (0, 0.1, 0.2):
            v.line(X(d), y0 + 46, X(d), y0 + 46 + 24 * len(blocks), "#a9a8a2" if d == 0 else GRID)
            v.text(X(d), y0 + 60 + 24 * len(blocks), f"{100 * d:.0f}", 10, SOFT, "middle")
        for i, b in enumerate(blocks):
            r = imp[(imp.outcome == o) & (imp.block == b)].iloc[0]
            y = y0 + 58 + 24 * i
            colour = LOSS if o.startswith("loss") else USE
            v.line(X(r.alone_low), y - 3, X(r.alone_high), y - 3, colour, 1.8)
            v.dot(X(r.alone), y - 3, colour, r=3.6)
            if b != "all together":
                v.line(X(r.added_low), y + 5, X(r.added_high), y + 5, colour, 1.2)
                v.dot(X(r.added_last), y + 5, colour, True, 3.2)
            if c == 0:
                v.text(48, y + 4, b, 11)
    y0 = 770
    v.text(20, y0, "S3", 14, weight="bold")
    v.text(48, y0, "By period (events; both samples together; hollow: fewer than 15 works)", 13, weight="bold")
    v.key(560, y0, [(LOSS, "loss of control"), (USE, "use")])
    periods = list(dict.fromkeys(per.period))
    for c, (g, title) in enumerate((("engineering, human", "People, engineered"), ("cloning, human", "People, cloned"), ("engineering or cloning, animal", "Animals"), ("standing: person", "A person's mind"), ("standing: sentient", "Only feels"))):
        x0 = 60 + 180 * c
        Y = lambda p: y0 + 190 - 140 * p  # noqa: E731
        v.text(x0 + 70, y0 + 28, title, 11, anchor="middle", weight="bold")
        for p in (0, 0.5, 1):
            v.line(x0, Y(p), x0 + 145, Y(p))
            if c == 0:
                v.text(x0 - 5, Y(p) + 4, f"{100 * p:.0f}%", 10, SOFT, "end")
        for o, colour, dx in (("loss_facts", LOSS, -4), ("use_facts", USE, 4)):
            f = per[(per.group == g) & (per["sample"] == "v1 and batch 7") & (per.outcome == o)].set_index("period").loc[periods]
            pts = [(x0 + 18 + 36 * i + dx, r) for i, r in enumerate(f.itertuples())]
            for (xa, a), (xb, b) in zip(pts, pts[1:], strict=False):
                v.line(xa, Y(a.share), xb, Y(b.share), colour, 1.4)
            for x, r in pts:
                v.line(x, Y(r.low), x, Y(r.high), colour, 1.2)
                v.dot(x, Y(r.share), colour, r.works < 15, 3.6)
        for i, (lab, r) in enumerate(zip(["<1980", "80-99", "00-09", "10 on"], f.itertuples(), strict=True)):
            v.text(x0 + 18 + 36 * i, y0 + 205, lab, 9.5, SOFT, "middle")
            v.text(x0 + 18 + 36 * i, y0 + 218, r.works, 9.5, SOFT, "middle")
    v.text(48, y0 + 232, "Under each period: number of works.", 10, SOFT)
    v.save("figure_supplement.svg")


main_figure()
supplement()
