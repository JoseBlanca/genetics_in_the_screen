"""figure_main.svg (technologies and dangers through time, one scale) and figure_supplement.svg (which technologies carry
each concern, and each technology's concerns), from the tables of analysis.py. Text stays text.
Run: uv run runs/explore/new_technologies_old_fears/figures.py"""
from pathlib import Path

import pandas as pd

D = Path(__file__).parent
INK, MUTED, GRID, MARK = "#1a1a1a", "#5c5c5c", "#e4e4e4", "#1c5cab"
RAMP = ["#f4f8fd", "#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf", "#184f95", "#0d366b"]  # one hue, light to dark
TOP = 55  # per cent at the darkest shade
DECADES = ["before 1970", "1970s", "1980s", "1990s", "2000s", "2010s", "2020s"]
BROAD = {"before 1980": "to 1979", "1980-99": "1980–99", "2000-09": "2000–09", "2010 on": "2010 on"}


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace("'", "’")


def text(x, y, s, size=11, fill=INK, anchor="start", weight="400"):
    return f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' font-weight='{weight}'>{esc(s)}</text>"


def shade(share, top=TOP):
    t = min(share * 100 / top, 1) * (len(RAMP) - 1)
    i = min(int(t), len(RAMP) - 2)
    a, b = (tuple(int(RAMP[k][j : j + 2], 16) for j in (1, 3, 5)) for k in (i, i + 1))
    return "#" + "".join(f"{round(p + (q - p) * (t - i)):02x}" for p, q in zip(a, b)), t / (len(RAMP) - 1) > 0.5


def cell(x, y, w, h, share, tip, few):
    colour, dark = shade(share)
    ink = "#ffffff" if dark else INK
    edge = f" stroke='{MUTED}' stroke-dasharray='2 2' stroke-width='0.8'" if few else ""
    return [f"<rect x='{x + 1:.1f}' y='{y + 1:.1f}' width='{w - 2:.1f}' height='{h - 2:.1f}' rx='2' fill='{colour}'{edge}><title>{esc(tip)}</title></rect>",
            text(x + w / 2, y + h / 2 + 4, f"{100 * share:.0f}", 10.5, ink, "middle")]


def svg(width, height, body, name):
    head = f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' viewBox='0 0 {width} {height}' font-family='Helvetica, Arial, sans-serif'>"
    (D / name).write_text("\n".join([head, f"<rect width='{width}' height='{height}' fill='#ffffff'/>", *body, "</svg>"]) + "\n", encoding="utf-8")


def legend(x, y, label):
    out = [text(x, y - 5, label, 9.5, MUTED)]
    for k in range(12):
        out.append(f"<rect x='{x + k * 13}' y='{y}' width='13' height='9' fill='{shade((k + 0.5) / 12 * TOP / 100)[0]}'/>")
    return [*out, text(x, y + 20, "0%", 9.5, MUTED), text(x + 156, y + 20, f"{TOP}% or more", 9.5, MUTED, "end")]


def main_figure():
    shares = pd.read_csv(D / "shares_by_period.csv")
    shares = shares[shares.scheme == "decade"]
    change = pd.read_csv(D / "change_by_category.csv").set_index(["kind", "category"])
    var = pd.read_csv(D / "change_variants.csv").set_index("variant")
    left, cw, ch, gap = 270, 56, 25, 34
    px, pw = left + 7 * cw + gap, 210
    width = px + pw + 40
    sx = lambda v: px + pw * (v + 0.25) / 0.5  # noqa: E731
    out = [text(16, 28, "Which technologies, and which dangers, does genetics fiction imagine?", 17, weight="700"),
           text(16, 47, "Percentage of the works of each period; a work can have several. The same 560 works and the same colour scale in both panels.", 11, MUTED), *legend(width - 196, 74, "% of the period’s works")]
    y = 104
    for letter, title, kind, skip in (("A", "The technologies we imagine", "technology", {"Method not named"}), ("B", "The dangers we imagine", "concern", {"Outside the list", "Fear turned on science"})):
        t = shares[(shares.kind == kind) & ~shares.category.isin(skip)]
        order = change.loc[kind].share_all.sort_values(ascending=False).index
        out += [text(16, y, letter, 15, weight="700"), text(34, y, title, 14, weight="700")]
        y += 18
        n = t.groupby("period").works.first()
        for j, p in enumerate(DECADES):
            x = left + j * cw + (0 if j else -6)
            out += [text(x + cw / 2, y, p, 10, INK, "middle", "700"), text(x + cw / 2, y + 13, f"n = {n[p]}", 9.5, MUTED, "middle")]
        out += [text(px + pw / 2, y, "Change, 1970–89 to 2010 on", 10, INK, "middle", "700"), text(px + pw / 2, y + 13, "points, with 95% interval", 9.5, MUTED, "middle")]
        y += 20
        y0 = y
        for c in order:
            out.append(text(left - 14, y + ch / 2 + 4, c, 11, INK, "end"))
            for j, p in enumerate(DECADES):
                r = t[(t.category == c) & (t.period == p)].iloc[0]
                out += cell(left + j * cw + (0 if j else -6), y, cw, ch, r.share, f"{c}, {p}: {r.works_with} of {r.works} works ({r.share:.0%}; {r.low:.0%}–{r.high:.0%})", r.works < 30)
            r = change.loc[(kind, c)]
            cy, clear = y + ch / 2, r.low > 0 or r.high < 0
            out += [f"<line x1='{sx(max(r.low, -0.25)):.1f}' x2='{sx(min(r.high, 0.25)):.1f}' y1='{cy}' y2='{cy}' stroke='{MARK}' stroke-width='2'/>",
                    f"<circle cx='{sx(r.difference):.1f}' cy='{cy}' r='4' fill='{MARK if clear else '#ffffff'}' stroke='{MARK}' stroke-width='1.8'><title>{esc(c)}: {100 * r.difference:+.0f} points ({100 * r.low:+.0f} to {100 * r.high:+.0f})</title></circle>"]
            y += ch
        for v in (-0.2, -0.1, 0, 0.1, 0.2):
            out.insert(1, f"<line x1='{sx(v):.1f}' x2='{sx(v):.1f}' y1='{y0}' y2='{y}' stroke='{'#8a8a8a' if v == 0 else GRID}'/>")
            out.append(text(sx(v), y + 13, f"{100 * v:+.0f}" if v else "0", 9.5, MUTED, "middle"))
        y += 46
    out += [text(16, y, "C", 15, weight="700"), text(34, y, "How much each set changes", 14, weight="700"),
            text(34, y + 16, "F_ST between periods: the share of the variation among works that lies between periods, less what the sample sizes alone would give. 0 = no change detected.", 10.5, MUTED)]
    y += 32
    lines = [("MAIN: 12 technologies, 12 concerns, decades from 1970", "Decades from 1970: the dangers of panel B", True), ("the goods harmed (10), coded without the list of warnings", "The goods harmed instead of the dangers", False),
             ("weighted by the draws", "Weighted to the whole catalogue", False), ("films only", "Films only", False), ("genetics central", "Works where genetics is central", False), ("from 1980", "Decades from 1980", False), ("the ends only: 1970-1989, 2010 on", "Only the ends: 1970–89 against 2010 on", False)]
    fx = lambda v: left + 6 * cw * (v + 0.02) / 0.08 * 1.35  # noqa: E731
    ytop = y + 4
    out += [f"<circle cx='{fx(0.041)}' cy='{y - 6}' r='4.5' fill='{MARK}'/>", text(fx(0.041) + 9, y - 2, "technologies", 10.5), f"<circle cx='{fx(0.041) + 96}' cy='{y - 6}' r='4.5' fill='#eb6834'/>", text(fx(0.041) + 105, y - 2, "dangers (or goods)", 10.5)]
    for v, label, first in lines:
        r = var.loc[v]
        y += 26
        out.append(text(left - 14, y + 2, label, 11, INK, "end", "700" if first else "400"))
        for a, b, c, colour, dy in ((r.fst_first, r.first_low, r.first_high, MARK, -4.5), (r.fst_second, r.second_low, r.second_high, "#eb6834", 4.5)):
            out += [f"<line x1='{fx(max(b, -0.02)):.1f}' x2='{fx(min(c, 0.057)):.1f}' y1='{y + dy - 1}' y2='{y + dy - 1}' stroke='{colour}' stroke-width='2'/>", f"<circle cx='{fx(a):.1f}' cy='{y + dy - 1}' r='4' fill='{colour}'><title>{a:.3f} ({b:.3f} to {c:.3f})</title></circle>"]
    for v in (-0.02, 0, 0.02, 0.04):
        out.insert(1, f"<line x1='{fx(v):.1f}' x2='{fx(v):.1f}' y1='{ytop}' y2='{y + 10}' stroke='{'#8a8a8a' if v == 0 else GRID}'/>")
        out.append(text(fx(v), y + 24, f"{v:.2f}" if v else "0", 9.5, MUTED, "middle"))
    y += 50
    for s in ("Dashed cells: fewer than 30 works, too few to read. Rows by frequency from 1970 on. Filled dots in A and B: the interval leaves out 0, before any correction for the 24 rows.",
              "Coded works of the project’s genetics corpus (v1), plain counts. Dangers a story shows to be unfounded are left out. Series are dated by their first year.",
              "Not separable in the coding: insemination from IVF, genome editing from older engineering, artificial wombs."):
        out.append(text(16, y, s, 10, MUTED))
        y += 14
    svg(width, int(y + 6), out, "figure_main.svg")


def supplement():
    a = pd.read_csv(D / "associations.csv")
    prof = pd.read_csv(D / "profile_change.csv").sort_values("fst", ascending=False)
    chosen = {}
    for kind, col in (("vehicles of the concern", "concern"), ("concerns tied to the technology", "technology")):
        p = prof[prof.what == kind]
        chosen[col] = [*p.of.head(3), *p.of.tail(3)]
    left, cw, ch, colgap = 214, 47, 21, 34
    bw = left + 4 * cw + colgap
    width = 16 + 3 * bw
    out = [text(16, 28, "Do fears move from one technology to another?", 17, weight="700"), *legend(width - 196, 30, "%")]
    y = 62
    for letter, title, sub, col, other, value, denominator in (
        ("A", "Which technologies carry each concern", "% of the works with the concern whose warning is traced to that technology. Upper row: the three concerns whose technologies change most; lower row: the three that change least.", "concern", "technology", "share_of_concern_works", "works_with_concern"),
        ("B", "Which concerns each technology carries", "% of the works with the technology that trace that concern to it. Upper row: the three technologies whose concerns change most; lower row: the three that change least.", "technology", "concern", "share_of_technology_works", "works_with_technology")):
        out += [text(16, y, letter, 15, weight="700"), text(34, y, title, 14, weight="700"), text(34, y + 16, sub, 10.5, MUTED)]
        y += 42
        for i, c in enumerate(chosen[col]):
            x0 = 16 + (i % 3) * bw + left
            y0 = y + (i // 3) * (6 * ch + 78)
            g = a[a[col] == c]
            q = prof[prof.of == c].iloc[0]
            top = g.groupby(other).works_where_tied.sum().sort_values(ascending=False).head(6).index
            out += [text(x0 + 4 * cw, y0, c, 11.5, INK, "end", "700"), text(x0 + 4 * cw, y0 + 13, f"change 1980–2026: F_ST {q.fst:.3f}; by chance up to {q.chance_95:.3f}", 9, MUTED, "end")]
            n = g.groupby("period")[denominator].first()
            for j, (p, lab) in enumerate(BROAD.items()):
                out += [text(x0 + (j + 0.5) * cw, y0 + 28, lab, 9.5, INK, "middle"), text(x0 + (j + 0.5) * cw, y0 + 39, f"n = {n[p]}", 9, MUTED, "middle")]
            for k, o in enumerate(top):
                yy = y0 + 43 + k * ch
                out.append(text(x0 - 6, yy + ch / 2 + 4, o, 9.8, INK, "end"))
                for j, p in enumerate(BROAD):
                    r = g[(g[other] == o) & (g.period == p)].iloc[0]
                    if n[p]:
                        out += cell(x0 + j * cw, yy, cw, ch, r[value], f"{c} – {o}, {p}: {r.works_where_tied} of {n[p]} works", n[p] < 15)
        y += 2 * (6 * ch + 78) + 22
    for s in ("Dashed cells: fewer than 15 works. The six most frequent rows of each block. A warning is traced through the acts the coders gave for it, or else through the acts that caused those; a warning can have several technologies.",
              "The change is measured over 1980–99, 2000–09 and 2010 on, with all the rows. Eleven concerns and eleven technologies had enough works to be ranked."):
        out.append(text(16, y, s, 10, MUTED))
        y += 14
    svg(width, int(y + 6), out, "figure_supplement.svg")


main_figure()
supplement()
