"""Two fields judged in the same work. Writes within_pairs.csv (every work and pair), within_tables.csv (cross-tables) and within_summary.csv.
From the shared codings, which give one portrayal per driving field. run_a and run_b are left out where treating or medical research is a side: they were coded
before the two were separated. `acts_shared`: acts of the coding that belong to both fields. Run: uv run python runs/explore/cross_field/within.py"""
from common import *
from build_table import shared, portrayals, lists, SWAP
from scipy.stats import binomtest
RANK = {"negative": 0, "neutral": 1, "mixed": 1, "positive": 2}
PAIRS = [("nature_study","genetic"),("nature_practice","genetic"),("medical","genetic"),("medical_research","genetic"),("medical","medical_research"),("nature_study","nature_practice"),
         ("nature_study","medical_research"),("psychiatric","genetic"),("psychological","genetic"),("psychiatric","medical"),("psychiatric","psychological"),("reproductive","genetic")]
drawn = collections.defaultdict(set)
for r in rows(HERE/"field_works.csv"):
    if r["drawn"] == "yes" and r["field"] in lists: drawn[r["imdb_id"]].add(r["field"])
out, tab, summ = [], [], []
for a, b in PAIRS:
    P = []
    for i in shared:
        run = shared[i]["meta"]["run"]
        if {a, b} & {"medical", "medical_research"} and run in ("runs/shared/run_a", "runs/shared/run_b"): continue
        p = portrayals(i)
        if a in p and b in p:
            sets = [{x["order"] for x in shared[i]["facts"]["actions"] if f in x["field"]} for f in (a, b)]
            both = len(sets[0] & sets[1]); own = min(len(sets[0] - sets[1]), len(sets[1] - sets[0]))
            why = {x["field"]: x["reason"] for x in shared[i]["judgements"]["portrayal"] if x["unit"] == UNIT}
            P.append((f"{a} / {b}", i, shared[i]["facts"]["title"], run, "|".join(sorted(drawn[i])) or "in_none_of_the_field_lists", p[a], p[b], len(sets[0]), len(sets[1]), both, own, why.get(a, ""), why.get(b, "")))
    out += P; c = collections.Counter((x[5], x[6]) for x in P)
    for v in VALUES: tab.append((f"{a} / {b}", v, *(c[v, w] for w in VALUES)))
    up = sum(RANK[x[5]] > RANK[x[6]] for x in P); down = sum(RANK[x[5]] < RANK[x[6]] for x in P)
    n10 = sum(x[5] != "negative" and x[6] == "negative" for x in P); n01 = sum(x[5] == "negative" and x[6] != "negative" for x in P)
    summ.append((f"{a} / {b}", len(P), up, len(P)-up-down, down, n10, n01, f"{binomtest(up, up+down).pvalue:.2g}" if up+down else "-", c["positive","negative"], sum(x[9] > 0 for x in P), sum(x[10] == 0 for x in P), sum(x[5] != x[6] for x in P if x[9]), sum(x[9] > 0 for x in P)))
write("within_pairs.csv", ("pair","imdb_id","title","run","drawn_for","first","second","acts_first","acts_second","acts_shared","own_acts_of_the_one_with_fewer","reason_first","reason_second"), out)
write("within_tables.csv", ("pair","first",*(f"second_{v}" for v in VALUES)), tab)
H = ("pair","works","first_better","same_level","second_better","only_second_negative","only_first_negative","sign_test_p","first_positive_second_negative","works_with_shared_acts","one_side_has_no_act_of_its_own","differ_among_shared","n_shared")
write("within_summary.csv", H, summ); print(H); [print(s) for s in summ]

# Genetics judged twice, by other coders and with the other sheet: v1 against the shared codings.
two = [(i, WORKS[i]["title"], WORKS[i]["overall_portrayal"], portrayals(i)["genetic"], shared[i]["meta"]["run"]) for i in shared if i in WORKS and "genetic" in portrayals(i) and WORKS[i]["overall_portrayal"] in VALUES]
write("genetics_twice.csv", ("imdb_id","title","v1","shared_sheet","run"), two)
print("genetics twice", len(two), collections.Counter((t[2], t[3]) for t in two)); print(collections.Counter(t[4] for t in two))
# batch 7: genetics works outside v1, all coded with the shared sheet
b7 = collections.Counter(portrayals(i)["genetic"] for i in shared if shared[i]["meta"]["run"] == "runs/shared/run_l" and "genetic" in portrayals(i)); print("batch 7", sum(b7.values()), b7)
