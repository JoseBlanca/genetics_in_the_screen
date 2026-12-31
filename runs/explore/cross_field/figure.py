"""Draws the proposed replacement for the supplemental figure of the fields (fields_portrayal.svg) and a second, exploratory one (by_conduct.svg), with figure_counts.csv.
One work, one vote in each bar. Run last: uv run python runs/explore/cross_field/figure.py"""
from html import escape
from math import sqrt
from common import *
COL = {"negative": ("#dc3c3d", "#ffffff"), "mixed": ("#f2a600", "#191919"), "neutral": ("#c2c2c2", "#191919"), "positive": ("#008a17", "#ffffff")}
INK, SOFT, LINE = "#191919", "#5c6166", "#d3d7da"
def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z*z/n; m = p + z*z/(2*n); h = z*sqrt(p*(1-p)/n + z*z/(4*n*n)); return (m-h)/d, (m+h)/d
def tally(vs): c = collections.Counter(vs); return [c[v] for v in VALUES]
FW = [r for r in rows(HERE/"field_works.csv") if r["drawn"] == "yes"]; fld = lambda f: tally(r["portrayal"] for r in FW if r["field"] == f)
W = rows(HERE/"works_560.csv"); T = next(r for r in rows("runs/explore/genetic_therapy/counts.csv") if r["works"] == "genetic therapy"); M = {(r["field"], r["works_with"]): [int(r[v]) for v in VALUES] for r in rows(HERE/"mind_groups.csv")}
A = [("Natural history", "watching and studying wild nature", fld("nature_study")), ("Applied knowledge of nature", "farming, conservation, animal care", fld("nature_practice")), None,
     ("Medical research", "studies and trials", fld("medical_research")), ("Clinical medicine", "treating patients", fld("medical")), None,
     ("Psychiatry", "care and experiments together", fld("psychiatric")), ("Psychology", "90 works, being coded", None), None,
     ("Genetic research", "works judged for research", tally(w["research"] for w in W if w["research"] in VALUES)), ("Genetic applications", "works judged for application", tally(w["application"] for w in W if w["application"] in VALUES)),
     ("Genetic therapy *", "judged on its own", [int(T[v]) for v in VALUES])]
ok, no = "care, and no experiment, no act without consent, no other end", "experiment, act without consent or other end"; g = "genetics, application or whole"
B = [("Clinical medicine", "ordinary care only", M["clinical medicine", ok]), ("Clinical medicine", "with force, experiment or other ends", M["clinical medicine", no]), None,
     ("Psychiatry", "ordinary care only", M["psychiatry", ok]), ("Psychiatry", "with force, experiment or other ends", M["psychiatry", no]), None,
     ("Genetics", "without any of these", M[g, "no experiment, no act without consent, no other end"]), ("Genetics", "with force, experiment or other ends", M[g, no])]
def draw(name, title, sub, items, notes):
    X, BW, H, y = 262, 430, 20, 108; s = []; t = lambda x, y, c, size=12, col=INK, w=400, a="start": s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" font-weight="{w}" text-anchor="{a}">{escape(c)}</text>')
    t(16, 28, title, 16, w=600); t(16, 47, sub, 12, SOFT); x = X
    for v in VALUES: s.append(f'<rect x="{x}" y="64" width="11" height="11" rx="2" fill="{COL[v][0]}"/>'); t(x+16, 74, v.capitalize(), 12); x += 92
    t(X+BW+14, 90, "works", 11, SOFT); t(X+BW+62, 90, "negative (95% interval)", 11, SOFT); top = y - 8
    body = []
    for it in items:
        if it is None: y += 14; continue
        body.append((y, it)); y += 38
    for q in range(0, 101, 25): gx = X + BW*q/100; s.append(f'<line x1="{gx:.1f}" y1="{top}" x2="{gx:.1f}" y2="{y-10}" stroke="{LINE}" stroke-width="1"/>'); t(gx, y+5, f"{q}%", 11, SOFT, a="middle")
    for y0, (lab, small, c) in body:
        t(16, y0+9, lab, 13, w=600); t(16, y0+23, small, 11, SOFT)
        if c is None: s.append(f'<rect x="{X}" y="{y0}" width="{BW}" height="{H}" fill="#ffffff" stroke="{LINE}" stroke-dasharray="4 3"/>'); t(X+BW/2, y0+14, "no judgements yet", 11, SOFT, a="middle"); continue
        n = sum(c); x = X; lo, hi = wilson(c[0], n)
        for v, k in zip(VALUES, c):
            w = BW*k/n
            if k: s.append(f'<rect x="{x:.1f}" y="{y0}" width="{max(w-2, 1):.1f}" height="{H}" fill="{COL[v][0]}"><title>{escape(lab)}: {k} of {n} {v} ({k/n:.0%})</title></rect>')
            if w > 8*len(str(k)) + 8: t(x+w/2-1, y0+14.5, str(k), 11.5, COL[v][1], a="middle")
            x += w
        t(X+BW+46, y0+14.5, str(n), 12, a="end"); t(X+BW+62, y0+14.5, f"{c[0]/n:.0%} ({100*lo:.0f}–{100*hi:.0f})", 12)
    y += 28
    for nt in notes: t(16, y, nt, 11, SOFT); y += 16
    (HERE/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 890 {y:.0f}" width="890" height="{y:.0f}" font-family="Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>' + "\n".join(s) + "</svg>\n")
draw("fields_portrayal.svg", "How films and series portray each field", "Share of the works; the numbers in the bars are works", A,
     ["Genetics: the works where each activity was judged apart, out of 560. 285 works are in both research and applications.",
      "* Treating or preventing a disease or a mutation with a genetic technique; organs from clones included. It is part of the genetic applications,",
      "   but was judged in a separate reading, with its own rules, so its works are not a subset of the bar above.",
      "A few works are in more than one field: the bars are not independent samples.",
      "The fields were coded under rules that differ in part: see the README."])
draw("by_conduct.svg", "The same split by conduct in three fields (exploratory)", "Works grouped by what they show, not by a separate judgement of care and abuse", B,
     ["Force: somebody treated against their will, deceived or unaware. Other ends: control, reform, punishment, gain, a weapon.",
      "Works of medicine and psychiatry that show neither ordinary care nor any of these are left out (5 and 8).", "Genetics: works with an intervention; the application's judgement, or that of the whole where it was not judged apart."])
out = [(f, a, b, sum(c), *c, *(f"{q:.3f}" for i in (0, 3) for q in (c[i]/sum(c), *wilson(c[i], sum(c))))) for f, I in (("fields", A), ("conduct", B)) for a, b, c in (i for i in I if i and i[2])]
write("figure_counts.csv", ("figure","bar","detail","works",*VALUES,"negative_share","negative_low","negative_high","positive_share","positive_low","positive_high"), out); [print(o) for o in out]
