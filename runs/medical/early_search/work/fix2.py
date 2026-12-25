"""Scratch: corrects how some rows of records1/records2 say they were found, and two synopses. Run after make2.py."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
KNOWN = "No search led to it: the film was known beforehand and its Wikipedia page was then read"
INF = "https://www.themoviedb.org/keyword/11829-infertility/movie?sort_by=primary_release_date.asc"
FIX = dict(
    tt0020635=dict([(8, "Italian Wikipedia full-text search: \"fecondazione artificiale\" film")]),
    tt0061675=dict([(8, "TMDB keyword page: infertility; web search in Japanese: 炎と女 吉田喜重 1967 人工授精"), (6, "https://movie.jorudan.co.jp/film/22303/ " + INF)]),
    tt0080468=dict([(8, KNOWN)]),
    tt0075931=dict([(8, KNOWN)]),
    tt0088083=dict([(8, KNOWN + " (a web search in Polish was also made)")]),
    tt0186435=dict([(8, "TMDB keyword pages: surrogate mother, infertility")]),
    tt0624115=dict([(8, "Search of the IMDb title table for words of the subject")]),
    tt0767209=dict([(5, "Rose from Devon and Christina from Stuttgart have their fate linked to that of the wealthy Fiona Dunkerley. A search excerpt speaks of three women and a baby broker."), (6, INF), (7, "https://www.reseemovies.com/movies/757622-the-network")]),
    tt0361532=dict([(5, "Renu cannot conceive again after a miscarriage and advises her husband Anil to hire a prostitute, Chanda, to bear a child. Chanda takes the baby away after the birth and later hands him back.")]),
    tt0057741=dict([(5, "Glenda Banks cannot conceive and, in spite of the doubts of her family, tries for a test-tube baby in 1983. A baby is born.")]),
)
done = set()
for name in ("records1.tsv", "records2.tsv"):
    rows = [line.split("\t") for line in (HERE / name).read_text(encoding="utf-8").splitlines() if line.strip()]
    for r in rows:
        if r[0] in FIX:
            done.add(r[0])
            for i, v in FIX[r[0]].items():
                r[i] = v
    (HERE / name).write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")
assert done == set(FIX), set(FIX) - done
print("corrected", len(done))
