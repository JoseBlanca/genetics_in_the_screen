"""The two cloning waves: the idea and the real possibility. Fetches (cached) the yearly shares of a few
phrases in US English books and in English fiction; writes cloning_waves.csv and cloning_waves.svg.
Three-year running median; each row scaled to its own peak."""
import json, sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "code"))
from webget import get

OUT = Path(__file__).parent
ROWS = [  # label, second line, corpus, terms
    ("The idea, all US books", "“clonal man”, “cloning of man”", "en-US", ["clonal man", "cloning of man"]),
    ("Fiction books", "“cloning”", "en-fiction", ["cloning"]),
    ("All US books", "“human cloning”", "en-US", ["human cloning"]),
    ("The policy, all US books", "“reproductive cloning”, bans…", "en-US",
     ["reproductive cloning", "therapeutic cloning", "ban on human cloning", "ban human cloning", "cloning ban"]),
]
FIRST, LAST = 1950, 2022
cols = {}
for label, _, corpus, terms in ROWS:
    got = json.loads(get("https://books.google.com/ngrams/json", {"content": ",".join(terms), "year_start": 1900,
        "year_end": 2022, "corpus": corpus, "smoothing": 0, "case_insensitive": "true"}))
    series = [s for s in got if s["type"] in ("CASE_INSENSITIVE", "NGRAM")]
    print(label, [s["ngram"] for s in series])
    cols[label] = [sum(v) * 1e6 for v in zip(*(s["timeseries"] for s in series))]
t = pd.DataFrame(cols, index=pd.RangeIndex(1900, 2023, name="year")).rolling(3, center=True, min_periods=2).median().loc[FIRST:]
t.round(5).to_csv(OUT / "cloning_waves.csv", lineterminator="\n")
PW, PH, GY, L, T = 760, 80, 24, 235, 100
W, H = L + PW + 40, T + len(ROWS) * (PH + GY) + 24
bottom = T + len(ROWS) * (PH + GY) - GY
X = lambda yr: L + (yr - FIRST) / (LAST - FIRST) * PW
s = []
for yr in range(FIRST, LAST, 10):
    s.append(f"<line x1='{X(yr):.1f}' x2='{X(yr):.1f}' y1='{T}' y2='{bottom}' stroke='#e2e2e2'/>")
    s += [f"<text x='{X(yr):.1f}' y='{y}' font-size='11.5' text-anchor='middle' fill='#6b6b6b'>{yr}</text>" for y in (T - 10, bottom + 18)]
s.append(f"<line x1='{X(1997):.1f}' x2='{X(1997):.1f}' y1='{T}' y2='{bottom}' stroke='#6b6b6b' stroke-dasharray='4 3'/>"
         f"<text x='{X(1997) - 6:.1f}' y='{T + 12}' font-size='11.5' text-anchor='end' fill='#4a4a4a'>1997 Dolly announced</text>")
for i, (label, words, *_ ) in enumerate(ROWS):
    y0 = T + i * (PH + GY)
    v, top = t[label], t[label].max()
    peak = v.idxmax()
    line = " ".join(f"{X(k):.1f},{y0 + PH * (1 - a / top):.1f}" for k, a in v.items())
    s.append(f"<text x='{L - 14}' y='{y0 + 28}' font-size='14' font-weight='600' text-anchor='end' fill='#1a1a1a'>{label}</text>"
             f"<text x='{L - 14}' y='{y0 + 46}' font-size='11.5' text-anchor='end' fill='#4a4a4a'>{words}</text>"
             f"<text x='{L - 14}' y='{y0 + 62}' font-size='11.5' text-anchor='end' fill='#6b6b6b'>peak {peak}, {top:.2g} per million</text>")
    s.append(f"<polygon points='{X(FIRST):.1f},{y0 + PH} {line} {X(LAST):.1f},{y0 + PH}' fill='#2a78d6' fill-opacity='0.14'/>"
             f"<line x1='{L}' x2='{L + PW}' y1='{y0 + PH}' y2='{y0 + PH}' stroke='#b8b8b8'/>"
             f"<polyline points='{line}' fill='none' stroke='#2a78d6' stroke-width='2' stroke-linejoin='round'/>"
             f"<circle cx='{X(peak):.1f}' cy='{y0}' r='4' fill='#2a78d6' stroke='#fff' stroke-width='2'/>")
    s += [f"<rect x='{X(k) - 5:.1f}' y='{y0}' width='10' height='{PH}' fill='transparent'><title>{label}, {k}: {a:.4f} per million words ({a / top:.0%} of peak)</title></rect>" for k, a in v.items()]
head = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' font-family='system-ui, sans-serif'>"
        f"<rect width='{W}' height='{H}' fill='#fff'/><text x='20' y='32' font-size='19' font-weight='600' fill='#1a1a1a'>Cloning people: first an idea, then a real possibility</text>"
        "<text x='20' y='54' font-size='12.5' fill='#5c5c5c'>Google Books Ngram, three-year running median. Each row is scaled to its own peak (dot), so heights cannot be compared between rows.</text>")
(OUT / "cloning_waves.svg").write_text(head + "\n".join(s) + "</svg>\n", encoding="utf-8")
print(t.loc[[1968, 1970, 1972, 1974, 1976, 1978, 1980, 1985, 1990, 1996, 1998, 2002, 2010, 2020]].div(t.max()).round(3).T.to_string(), W, H)
