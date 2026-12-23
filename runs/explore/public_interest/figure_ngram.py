"""Figure of the US books (Ngram) alone: each topic per year, three-year running median, as a share of its
own highest year. Reads ngram_us.csv; writes ngram_by_year.csv and ngram_over_time.svg."""
from pathlib import Path
import pandas as pd
from terms import NGRAM

OUT = Path(__file__).parent
g = pd.read_csv(OUT / "ngram_us.csv")
t = g.groupby(["year", "topic"]).per_million_words.sum().unstack()[list(NGRAM)]
t = t.rolling(3, center=True, min_periods=2).median()  # median: single years hold glitches
t.round(5).to_csv(OUT / "ngram_by_year.csv", lineterminator="\n")
first_half = t.apply(lambda v: v[v >= v.max() / 2].index[0])
order = sorted(NGRAM, key=lambda k: (first_half[k], t[k].idxmax()))
PW, PH, GY, L, T = 800, 62, 20, 215, 100
W, H = L + PW + 40, T + len(order) * (PH + GY) + 24
bottom = T + len(order) * (PH + GY) - GY
X = lambda yr: L + (yr - 1900) / 122 * PW
s = []
for yr in range(1900, 2021, 10):
    s.append(f"<line x1='{X(yr):.1f}' x2='{X(yr):.1f}' y1='{T}' y2='{bottom}' stroke='{'#d4d4d4' if yr % 20 == 0 else '#eeeeee'}'/>")
    for y in (T - 10, bottom + 18):
        s.append(f"<text x='{X(yr):.1f}' y='{y}' font-size='11.5' text-anchor='middle' fill='#6b6b6b'>{yr}</text>")
for i, topic in enumerate(order):
    y0 = T + i * (PH + GY)
    v, top = t[topic], t[topic].max()
    peak = v.idxmax()
    Y = lambda a: y0 + PH * (1 - a / top)
    line = " ".join(f"{X(k):.1f},{Y(a):.1f}" for k, a in v.items())
    s.append(f"<text x='{L - 14}' y='{y0 + 30}' font-size='14' font-weight='600' text-anchor='end' fill='#1a1a1a'>{topic}</text>"
             f"<text x='{L - 14}' y='{y0 + 47}' font-size='11.5' text-anchor='end' fill='#5c5c5c'>peak {peak}, {top:.2f} per million</text>")
    s.append(f"<polygon points='{X(1900):.1f},{y0 + PH} {line} {X(2022):.1f},{y0 + PH}' fill='#2a78d6' fill-opacity='0.14'/>")
    s.append(f"<line x1='{L}' x2='{L + PW}' y1='{y0 + PH}' y2='{y0 + PH}' stroke='#b8b8b8'/>")
    s.append(f"<polyline points='{line}' fill='none' stroke='#2a78d6' stroke-width='2' stroke-linejoin='round'/>")
    s.append(f"<circle cx='{X(peak):.1f}' cy='{y0}' r='4' fill='#2a78d6' stroke='#fff' stroke-width='2'/>")
    s += [f"<rect x='{X(k) - 3.3:.1f}' y='{y0}' width='6.6' height='{PH}' fill='transparent'><title>{topic}, {k}: {a:.3f} per million words ({a / top:.0%} of peak)</title></rect>" for k, a in v.items()]
head = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' font-family='system-ui, sans-serif'>"
        f"<rect width='{W}' height='{H}' fill='#fff'/><text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>When US books talked about each topic, 1900-2022</text>"
        "<text x='20' y='54' font-size='12.5' fill='#5c5c5c'>Google Books Ngram, US English, three-year running median. Each row is scaled to its own peak (dot), so heights cannot be compared "
        "between rows.</text><text x='20' y='71' font-size='12.5' fill='#5c5c5c'>Ordered by the year each topic first reaches half its peak.</text>")
(OUT / "ngram_over_time.svg").write_text(head + "\n".join(s) + "</svg>\n", encoding="utf-8")
print(pd.DataFrame({"peak": t.idxmax(), "max": t.max(), "first>=half": t.apply(lambda v: v[v >= v.max() / 2].index[0]), "last>=half": t.apply(lambda v: v[v >= v.max() / 2].index[-1]), "last/peak": t.iloc[-3:].mean() / t.max(), "min after peak": t.apply(lambda v: v[v.idxmax():].min()/v.max())}).round(2).to_string())
