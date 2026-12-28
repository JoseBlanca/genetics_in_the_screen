"""The two figures, from the tables analysis.py writes (text stays text in the SVG).
figure_main.svg: the four priority topics, 1960 on. figure_supplement.svg: all topics with a screen tag, 1900 on,
with the screen per 10,000 IMDb fiction titles too. Run: uv run runs/explore/attention_and_warnings/figures.py"""
import math
from pathlib import Path

import pandas as pd

D = Path(__file__).parent
INK, MUTED, GRID = "#1a1a1a", "#5c5c5c", "#e4e4e4"
US, FICTION, WARN = "#2a78d6", "#eb6834", "#00856a"
FONT = "font-family='Helvetica, Arial, sans-serif'"
books, fine, broad = (pd.read_csv(D / f"{n}.csv") for n in ("books_by_period", "screen_by_period", "screen_by_broad_period"))
imdb = pd.read_csv(D / "screen_per_imdb_titles.csv")
shares = pd.read_csv(D.parents[2] / "results/why_they_fear_us/v1/books_and_films/topics_by_period.csv", keep_default_na=False)
FINE = list(fine.period.unique())
X = {"before 1960": 1943.5, "1960s": 1965.0, "2020 on": 2022.0} | {p: int(p[:4]) + 2.5 for p in FINE[2:-1]}
BROAD = {"before 1980": "to 1979", "1980-99": "1980–99", "2000-09": "2000–09", "2010 on": "2010+"}
C, C2 = "C catalogue works with the topic", "C2 coded works with the topic"
DD, ED = "D coded works with a direct warning", "E topic works with a direct warning"
DT, ET = "D coded works with any warning tied to an act of the topic", "E topic works with any warning tied to an act of the topic"
WARNING = {"Genetic engineering": "monsters; dangerous creatures", "Genetic testing": "tests used to sort or track people",
           "Human cloning": "copies with no self, or taking a place", "Eugenics": "who is fit to be born; bred to serve power",
           "Germ weapons": "germs as weapons, also aimed by genes", "GM food and crops": "altered food that harms"}
V1_NAME = {"Human cloning": "Cloning people"}


def text(x, y, s, size=11, fill=INK, anchor="start", weight="400", extra=""):
    return f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' font-weight='{weight}'{extra}>{s}</text>"


def path(points, colour, width=2, dash=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f"<polyline points='{pts}' fill='none' stroke='{colour}' stroke-width='{width}' stroke-linejoin='round'{dash}/>"


def dot(x, y, colour, hollow, tip, r=3):
    return f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='{'#ffffff' if hollow else colour}' stroke='{colour}' stroke-width='1.5'><title>{tip}</title></circle>"


def frame(x0, y0, w, h, top, first, ticks, unit="%"):
    out = []
    for v in ticks:
        y = y0 + h * (1 - v / top)
        out += [f"<line x1='{x0}' x2='{x0 + w}' y1='{y:.1f}' y2='{y:.1f}' stroke='{'#a8a8a8' if v == 0 else GRID}'/>", text(x0 - 5, y + 3.5, f"{v}{unit}", 9.5, MUTED, "end")]
    if first:
        for yr in range(first, 2021, 20):
            out.append(text(x0 + (yr - first) / (2025 - first) * w, y0 + h + 14, str(yr), 9.5, MUTED, "middle"))
    return out


def series(topic, measure, table=fine):
    return table[(table.topic == topic) & (table.measure == measure)].set_index("period")


def screen_line(topic, measure, sx, sy, colour, band, width=2, dash=""):
    g = series(topic, measure)
    g = g[g["of"] > 0]
    g = g[[X[p] >= sx.first for p in g.index]]
    out = []
    if band:
        up = [(sx(X[p]), sy(100 * v)) for p, v in g.high.items()]
        down = [(sx(X[p]), sy(100 * v)) for p, v in g.low.items()]
        out.append("<polygon points='" + " ".join(f"{a:.1f},{b:.1f}" for a, b in up + down[::-1]) + f"' fill='{colour}' fill-opacity='0.13'/>")
    pts = [(sx(X[p]), sy(100 * v)) for p, v in g.share.items()]
    out.append(path(pts, colour, width, dash))
    if band:
        out += [dot(x, y, colour, r.of < 30, f"{topic}, {p}: {r.n} of {r.of} works ({r.share:.0%}; {r.low:.0%}–{r.high:.0%})")
                for (x, y), (p, r) in zip(pts, ((p, g.loc[p]) for p in g.index), strict=True)]
    return out


def make_figure(topics, first, title, name, with_imdb):
    left, colw, gap, top0 = 166, 196, 44, 132
    rows = [("Attention in books", "share of own highest", "value since " + str(first), 92, 100), ("Attention on screen", "works with the topic,", "% of genetics works", 118, 80)]
    if with_imdb:
        rows.append(("Attention on screen", "works per 10,000", "IMDb fiction titles", 80, None))
    rows += [("Warning on screen", "works with the warning,", "% of coded works", 118, 80), ("Warning, given topic", "works with the warning,", "% of the topic’s coded works", 128, 100)]
    vgap = 46
    width = left + len(topics) * (colw + gap)
    height = top0 + sum(r[3] + vgap for r in rows) + 64
    out = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' viewBox='0 0 {width} {height}' {FONT}>", f"<rect width='{width}' height='{height}' fill='#ffffff'/>",
           text(16, 26, title, 17, weight="700")]
    key = [("line", US, "US books", ""), ("line", FICTION, "Fiction books (English)", ""), ("line", INK, "Screen, whole catalogue", ""), ("line", INK, "Screen, coded works", " stroke-dasharray='4 3'"),
           ("line", WARN, "The topic’s own warning", ""), ("line", WARN, "Any warning tied to the topic’s science", " stroke-dasharray='4 3'")]
    x = 16
    for _, colour, label, dash in key:
        out += [f"<line x1='{x}' x2='{x + 22}' y1='46' y2='46' stroke='{colour}' stroke-width='2.2'{dash}/>", text(x + 27, 50, label, 11)]
        x += 27 + 6.0 * len(label) + 14
    out.append(text(16, 70, "Bands and bars: 95% Wilson intervals. Hollow points: fewer than 30 works in the period. Only the books’ panel is scaled to a maximum; all others are plain percentages" + (" or rates." if with_imdb else "."), 10.5, MUTED))
    for j, t in enumerate(topics):
        x0, y0 = left + j * (colw + gap), top0
        sx = lambda yr, x0=x0: x0 + (yr - first) / (2025 - first) * colw  # noqa: E731
        sx.first = first
        out += [text(x0, 96, t, 13.5, weight="700"), text(x0, 111, ("warning: " + WARNING[t]) if t in WARNING else "no defensible warning", 9.5, MUTED)]
        for i, (head, sub, sub2, h, top) in enumerate(rows):
            if j == 0:
                out += [text(16, y0 + 12, "ABCDE"[i], 13, weight="700"), text(16, y0 + 28, head, 10.5, weight="700"), text(16, y0 + 42, sub, 9.5, MUTED), text(16, y0 + 54, sub2, 9.5, MUTED)]
            if i == 0:
                out += frame(x0, y0, colw, h, 100, first, (0, 50, 100))
                notes = []
                old = shares[(shares.topic == V1_NAME.get(t, t))]
                for corpus, colour in (("US books", US), ("Fiction books", FICTION)):
                    g = old[(old.line == corpus)].assign(x=lambda f: f.x.astype(float), value=lambda f: f.value.astype(float))
                    g = g[g.x >= first]
                    peak = g.value.max()
                    out.append(path([(sx(a), y0 + h * (1 - v / peak)) for a, v in zip(g.x, g.value)], colour))
                    notes.append(f"{peak:.2g}")
                out.append(text(x0 + colw, y0 - 5, f"100% = {notes[0]} (US), {notes[1]} (fiction) per million words", 8.5, MUTED, "end"))
            elif head == "Attention on screen" and top is None:
                g = imdb[(imdb.topic == t)].set_index("period").per_10000_titles
                g = g[[X[p] >= first for p in g.index]]
                hi = max(1, math.ceil(g.max()))
                out += frame(x0, y0, colw, h, hi, first, (0, hi), "")
                out.append(path([(sx(X[p]), y0 + h * (1 - v / hi)) for p, v in g.items()], INK))
                out += [dot(sx(X[p]), y0 + h * (1 - v / hi), INK, False, f"{t}, {p}: {v:.1f} per 10,000", 2.5) for p, v in g.items()]
            elif i < len(rows) - 1:
                sy = lambda v, y0=y0, h=h, top=top: y0 + h * (1 - min(v, top) / top)  # noqa: E731
                out += frame(x0, y0, colw, h, top, first, (0, 20, 40, 60, 80))
                if head == "Attention on screen":
                    out += screen_line(t, C2, sx, sy, INK, band=False, width=1.4, dash=" stroke-dasharray='4 3'") + screen_line(t, C, sx, sy, INK, band=True)
                elif t in WARNING:
                    if not series(t, DT).empty:
                        out += screen_line(t, DT, sx, sy, WARN, band=False, width=1.4, dash=" stroke-dasharray='4 3'")
                    out += screen_line(t, DD, sx, sy, WARN, band=True)
            elif t in WARNING:
                out += frame(x0, y0, colw, h, 100, None, (0, 50, 100))
                for k, (p, label) in enumerate(BROAD.items()):
                    cx = x0 + colw * (k + 0.5) / 4
                    r = series(t, ED, broad).loc[p]
                    pairs = [(r, cx - 7, WARN, False)]
                    if not series(t, ET, broad).empty:
                        pairs.append((series(t, ET, broad).loc[p], cx + 7, WARN, True))
                    for v, px, colour, hollow in pairs:
                        a, b, c = (y0 + h * (1 - z) for z in (v.low, v.high, v.share))
                        dash = " stroke-dasharray='3 2'" if hollow else ""
                        out += [f"<line x1='{px:.1f}' x2='{px:.1f}' y1='{a:.1f}' y2='{b:.1f}' stroke='{colour}' stroke-width='1.5'{dash}/>", dot(px, c, colour, hollow, f"{t}, {p}: {v.n} of {v.of} ({v.share:.0%})", 4)]
                    out += [text(cx, y0 + h + 14, label, 9.5, MUTED, "middle"), text(cx, y0 + h + 27, f"{r.n}/{r.of}", 9.5, INK, "middle")]
                if j == 0:
                    out.append(text(16, y0 + h + 27, "own warning / works", 9.5, MUTED))
            else:
                out.append(text(x0, y0 + h / 2, "not counted: no mapping", 10, MUTED))
            y0 += h + vgap
    foot = ("Books: Google Ngram, median year of each five; to 2022." + (" Eugenics in US books peaked earlier (2.8 per million in 1910–14), outside this chart." if first > 1914 else "") +
            f" Screen: 1304 works in the catalogue, 560 coded; the coders tag topics more freely than the catalogue does.")
    foot2 = "E: filled, the topic’s own warning; hollow, any warning tied to it." if with_imdb else "D: filled, the topic’s own warning; hollow, any warning tied to it. Warnings a story shows to be unfounded are left out."
    out += [text(16, height - 26, foot, 10, MUTED), text(16, height - 11, foot2 + (" Works before 1960 are one point, placed at their median year." if with_imdb else ""), 10, MUTED), "</svg>"]
    (D / name).write_text("\n".join(out) + "\n", encoding="utf-8")


TOPICS = list(fine.topic.unique())
make_figure(TOPICS[:4], 1960, "Attention and warning: genetics in books and in screen fiction", "figure_main.svg", with_imdb=False)
make_figure(TOPICS, 1900, "Attention and warning, all topics with a screen tag", "figure_supplement.svg", with_imdb=True)
