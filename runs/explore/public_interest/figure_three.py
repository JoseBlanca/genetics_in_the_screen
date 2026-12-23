"""Each topic in US books, in fiction books and in our films and series: which does fiction anticipate,
follow or ignore. Books: Google Ngram, median year of each five. Films: share of the period's works in
scope with the theme's tag (snapshot inputs/population.csv; a series is one work, as in themes_over_time);
before 1970 the works are too few for five years, so they are merged (before 1960, 1960s).
Writes three_lines.csv, three_lines.svg. Each line is scaled to its own highest period."""
import json, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "code"), str(ROOT / "code/analysis")]
import themes_over_time as T
from webget import get
from terms import NGRAM

OUT = Path(__file__).parent
MIN_TAGGED = 40  # works with the tag in all; fewer: the film line is drawn dashed (guessed, not measured)
# topic: (words in all US books, words in fiction books, film tag, what the film tag is)
TOPICS = {
    "Eugenics": (NGRAM["Eugenics"], ["eugenics", "eugenic", "race suicide"], "eugenics"),
    "Radiation and mutants": (NGRAM["Radiation and heredity"], ["mutant", "mutants"], "mutants"),
    "Germ weapons": (NGRAM["Germ weapons"], ["germ warfare", "biological warfare", "biological weapon",
                     "biological weapons", "bioweapon", "bioweapons"], "bioweapon"),
    "Recombinant DNA debate": (NGRAM["Recombinant DNA debate"], ["recombinant DNA", "gene splicing"], ""),
    "Genetic engineering": (NGRAM["Genetic engineering"], ["genetic engineering", "genetically engineered",
                            "genetic manipulation"], "genetic_engineering"),
    "Test-tube babies": (NGRAM["Test-tube babies"], NGRAM["Test-tube babies"], "donor_conception"),
    "Cloning people": (NGRAM["Cloning people"], ["cloning"], "cloning"),
    "Genetic testing": (NGRAM["Genetic testing"], ["genetic testing", "genetic test", "genetic screening"], "genetic_testing"),
    "GM food and crops": (NGRAM["GM food and crops"], ["genetically modified food", "GMO", "GMOs", "GM food", "GM crops"], "gmo"),
}
def read_words(terms, corpus):
    got = json.loads(get("https://books.google.com/ngrams/json", {"content": ",".join(terms), "year_start": 1900,
        "year_end": 2022, "corpus": corpus, "smoothing": 0, "case_insensitive": "true"}))
    use = [s["timeseries"] for s in got if s["type"] in ("CASE_INSENSITIVE", "NGRAM")]
    v = pd.Series([sum(x) * 1e6 for x in zip(*use)], index=range(1900, 2023))
    return v.groupby(v.index // 5 * 5).median()
entries, _ = T.select_in_scope(T.read_population(ROOT / "results/why_they_fear_us/v1/inputs/population.csv"))
works = T.make_works(entries)
works["period"] = works.year.map(lambda y: 1900 if y < 1960 else 1960 if y < 1970 else min(y // 5 * 5, 2020))
n = works.groupby("period").size()
place = {p: p + 2.5 for p in n.index} | {1900: float(works[works.year < 1960].year.median()), 1960: 1965.0, 2020: 2022.0}
rows = []
for topic, (books, fiction, tag) in TOPICS.items():
    for line, v in (("US books", read_words(books, "en-US")), ("Fiction books", read_words(fiction, "en-fiction"))):
        rows += [(topic, line, p, min(p + 2.5, 2021), x, "") for p, x in v.items()]
    if tag:
        k = works[works.themes.map(lambda t: tag in t)].groupby("period").size().reindex(n.index, fill_value=0)
        rows += [(topic, "Films and series", p, place[p], k[p] / n[p], f"{k[p]}/{n[p]}") for p in n.index]
t = pd.DataFrame(rows, columns=["topic", "line", "period", "x", "value", "works"])
t["of_peak"] = t.value / t.groupby(["topic", "line"]).value.transform("max")
t.round(5).to_csv(OUT / "three_lines.csv", index=False, lineterminator="\n")

COL = {"US books": "#2a78d6", "Fiction books": "#eb6834", "Films and series": "#1a1a1a"}
PW, PH, GY, L, TOP = 800, 84, 26, 262, 132
W, H = L + PW + 40, TOP + len(TOPICS) * (PH + GY) + 24
bottom = TOP + len(TOPICS) * (PH + GY) - GY
X = lambda yr: L + (yr - 1900) / 125 * PW
s = []
for yr in range(1900, 2021, 10):
    s.append(f"<line x1='{X(yr):.1f}' x2='{X(yr):.1f}' y1='{TOP}' y2='{bottom}' stroke='#e8e8e8'/>")
    s += [f"<text x='{X(yr):.1f}' y='{y}' font-size='11.5' text-anchor='middle' fill='#6b6b6b'>{yr}</text>" for y in (TOP - 10, bottom + 18)]
for i, (topic, (_, _, tag)) in enumerate(TOPICS.items()):
    y0 = TOP + i * (PH + GY)
    sub = t[t.topic == topic]
    n_tag = sum(int(w.split("/")[0]) for w in sub.works if w)
    note = f"film tag “{tag.replace('_', ' ')}”, {n_tag} works" if tag else "no film tag"
    s.append(f"<text x='{L - 14}' y='{y0 + 40}' font-size='14' font-weight='600' text-anchor='end' fill='#1a1a1a'>{topic}</text>"
             f"<text x='{L - 14}' y='{y0 + 57}' font-size='11' text-anchor='end' fill='#5c5c5c'>{note}</text>"
             f"<line x1='{L}' x2='{L + PW}' y1='{y0 + PH}' y2='{y0 + PH}' stroke='#b8b8b8'/>")
    for line, colour in COL.items():
        g = sub[sub.line == line]
        if g.empty:
            continue
        pts = [(X(a), y0 + PH * (1 - b)) for a, b in zip(g.x, g.of_peak)]
        dash = " stroke-dasharray='5 4'" if line == "Films and series" and n_tag < MIN_TAGGED else ""
        s.append(f"<polyline points='{' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)}' fill='none' stroke='{colour}' stroke-width='2' stroke-linejoin='round'{dash}/>")
        for (x, y), p, v, o, w in zip(pts, g.period, g.value, g.of_peak, g.works):
            films = line == "Films and series"
            tip = f"{topic}, {line}, {'before 1960' if films and p == 1900 else '1960s' if films and p == 1960 else p}: " + (f"{w} works ({v:.0%})" if films else f"{v:.3f} per million words") + f", {o:.0%} of peak"
            fill = "#fff" if films and p < 1970 else colour
            r, stroke = (3, colour) if films else (4, "#fff") if o == 1 else (0, "none")
            s.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/><circle cx='{x:.1f}' cy='{y:.1f}' r='8' fill='transparent'><title>{tip}</title></circle>")
key = "".join(f"<line x1='{20 + 140 * k}' x2='{44 + 140 * k}' y1='91' y2='91' stroke='{c}' stroke-width='2.5'/><text x='{50 + 140 * k}' y='95' font-size='12.5' fill='#1a1a1a'>{name}</text>" for k, (name, c) in enumerate(COL.items()))
head = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' font-family='system-ui, sans-serif'><rect width='{W}' height='{H}' fill='#fff'/>"
        "<text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Does fiction anticipate, follow or ignore?</text>"
        "<text x='20' y='53' font-size='12.5' fill='#5c5c5c'>Five-year periods; each line is scaled to its own highest period, so compare when, not how much. Books: Google Ngram. Films: share of our works with the tag.</text>"
        f"<text x='20' y='70' font-size='12.5' fill='#5c5c5c'>Hollow film points: before 1960 and the 1960s, merged ({n[1900]} and {n[1960]} works). Dashed: fewer than {MIN_TAGGED} works with the tag.</text>" + key)
(OUT / "three_lines.svg").write_text(head + "\n".join(s) + "</svg>\n", encoding="utf-8")
half = t[t.of_peak >= .5].groupby(["topic", "line"], sort=False).period.min().unstack()
peak = t[t.of_peak == 1].groupby(["topic", "line"], sort=False).period.min().unstack()
print("first period at half of peak\n", half.to_string(), "\npeak\n", peak.to_string(), W, H)
print(t[t.line == "Films and series"].pivot(index="topic", columns="period", values="works").to_string())
