"""Spoken contributions in the UK Parliament holding each phrase, per five years -> hansard_uk.csv.
A span with no hits is not split further; where a span is split, its parts must add up to it."""
import csv, json, sys, time, urllib.error
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "code"))
from webget import get
from terms import HANSARD, PERIODS
Q = "queryParameters."
def count(query, first, last, tries=4):
    try:
        return ask(query, first, last)
    except urllib.error.HTTPError as err:  # the server answers 500 now and then
        print("HTTP", err.code, query, first, last, "tries left", tries - 1, flush=True)
        if err.code < 500 or tries == 1:
            raise
        time.sleep(15)
        return count(query, first, last, tries - 1)
def ask(query, first, last):
    r = json.loads(get("https://hansard-api.parliament.uk/search.json", {Q + "searchTerm": query,
        Q + "startDate": f"{first}-01-01", Q + "endDate": f"{last}-12-31", Q + "take": 1}))
    return r["TotalContributions"]
def split(query, periods, total):
    if total == 0 or len(periods) == 1:
        return {p: total for p in periods}
    m = len(periods) // 2
    a, b = periods[:m], periods[m:]
    na, nb = (count(query, s[0][0], s[-1][1]) for s in (a, b))
    if na + nb != total:
        print("MISMATCH", query, a[0][0], b[-1][1], total, na, nb, flush=True)
    return split(query, a, na) | split(query, b, nb)
rows = []
for topic, term in [("all", "the")] + [(t, x) for t, xs in HANSARD.items() for x in xs]:
    q = term if " " not in term else f'"{term}"'
    if topic == "all":  # the whole span at once is too heavy: the server answers 500
        got = {p: count(q, *p) for p in PERIODS}
    else:
        got = {}  # by 25 years: the server often answers 500 to the whole span
        for i in range(0, len(PERIODS), 5):
            span = PERIODS[i:i + 5]
            got |= split(q, span, count(q, span[0][0], span[-1][1]))
    print(topic, term, list(got.values()), flush=True)
    rows += [(topic, term, p[0], n) for p, n in got.items()]
with open(Path(__file__).parent / "hansard_uk.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["topic", "term", "period_start", "n_contributions"]); w.writerows(rows)
