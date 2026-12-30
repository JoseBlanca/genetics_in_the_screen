"""R009 counts: checks every entry against the raw codings, then writes the tables. Reads ../moral_resolutions only.
Run: uv run runs/explore/moral_resolution_figure/analyse.py"""
import csv, itertools, json, math, random
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
R7, ROOT = HERE.parent / "moral_resolutions", HERE.parents[2]
THIN = 10
NAMES = {"MT-A1": ("Natural order or new creation", "natural order", "new creation"), "MT-A2": ("Truth veiled or known", "veiled", "known"),
         "MT-B1": ("Outsiders or one’s own people", "outsiders", "one’s own"), "MT-B2": ("One person or another", "the one", "the other"),
         "MT-B3": ("One person or the many", "the one", "the many"), "MT-C1": ("Someone’s dignity or their use", "dignity", "use"),
         "MT-D1": ("Others or oneself", "others", "oneself"), "MT-D2": ("Protection or freedom", "protection", "freedom"),
         "MT-D3": ("Family or oneself", "family", "oneself"), "MT-D4": ("Tradition or freedom", "tradition", "freedom"),
         "MT-E3": ("Punishment or mercy", "punishment", "mercy"), "WK": ("Received or rival knowledge", "received", "rival")}


def load(p):
    return list(csv.DictReader(p.open(encoding="utf-8")))


def save(name, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def wilson(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)


def pc(x):
    return f"{100 * x:.1f}"


E = load(R7 / "entries.csv")
# 1. against the raw codings: same set of entries, same answer and loss
raw = {}
for p in (ROOT / "works/codings").glob("*/conflicts.json"):
    for n, x in enumerate(json.loads(p.read_text(encoding="utf-8"))["entries"]):
        if x["code"].startswith("MT-") or x["code"] == "WK":
            raw[f"{p.parent.name}#{n}"] = (x["code"], x["answer"], x["other"]["remainder"], x["mode"])
mine = {r["entry"]: (r["code"], r["answer"], r["remainder"], r["mode"]) for r in E}
missing, wrong = set(raw) - set(mine), [e for e in mine if raw.get(e) != mine[e]]
print("raw", len(raw), "table", len(mine), "in raw only", len(missing), "different", len(wrong))
assert not wrong and not missing
sided = [r for r in E if r["answer"] in ("pole_1", "pole_2")]
assert all((r["remainder"] in ("yes", "no")) == (r in sided) for r in E)
count = Counter("side" if r in sided else r["answer"] for r in E)
A = [("all", 556, len(E), ""), *[(k, 556, count[k], pc(count[k] / len(E))) for k in ("side", "compromise", "open", "tragic", "no_ending")]]
A += [(f"side: loss {k}", 402, sum(r["remainder"] == v for r in sided), pc(sum(r["remainder"] == v for r in sided) / len(sided)))
      for k, v in (("recorded", "yes"), ("not recorded", "no"))]
save("panel_a.csv", [dict(zip(("group", "denominator", "n", "percent"), a)) for a in A])
print(A)


# 2. by tension and side, three weightings
def shares(rows):
    """loss share with one vote per entry, per storyline and per work (vote split among the rows given)."""
    out = []
    for key in (lambda r: r["entry"], lambda r: (r["imdb_id"], r["unit"]), lambda r: r["imdb_id"]):
        size = Counter(map(key, rows))
        out.append(sum(1 / size[key(r)] for r in rows if r["remainder"] == "yes") / len(size))
    return out


def boot(rows, times=4000):
    by = defaultdict(list)
    for r in rows:
        by[r["imdb_id"]].append(r["remainder"] == "yes")
    g, rng, v = list(by.values()), random.Random(20261230), []
    for _ in range(times):
        s = [x for w in rng.choices(g, k=len(g)) for x in w]
        v.append(sum(s) / len(s))
    v.sort()
    return v[int(times * 0.025)], v[int(times * 0.975)]


B, T = [], []
for code in [None, *NAMES]:
    R = [r for r in sided if code in (None, r["code"])]
    name = NAMES[code] if code else ("All twelve", "first good", "second good")
    for side in ("both", "pole_1", "pole_2"):
        S = [r for r in R if side in ("both", r["answer"])]
        row = {"code": code or "ALL", "tension": name[0], "endorsed": {"both": "either", "pole_1": name[1], "pole_2": name[2]}[side],
               "loss": sum(r["remainder"] == "yes" for r in S), "sided": len(S), "works": len({r["imdb_id"] for r in S}), "thin": "yes" if len(S) < THIN else "no"}
        if S:
            e, s, w = shares(S)
            lo, hi = wilson(row["loss"], len(S))
            blo, bhi = boot(S)
            X = [r for r in S if r["mode"] != "implicit"]
            row |= {"percent": pc(e), "low": pc(lo), "high": pc(hi), "boot_low": pc(blo), "boot_high": pc(bhi), "percent_storylines": pc(s), "percent_works": pc(w),
                    "loss_not_implicit": sum(r["remainder"] == "yes" for r in X), "sided_not_implicit": len(X)}
        else:
            row |= dict.fromkeys(("percent", "low", "high", "boot_low", "boot_high", "percent_storylines", "percent_works"), "no entries") | {"loss_not_implicit": 0, "sided_not_implicit": 0}
        T.append(row)
        if side == "both":
            B.append(row)
save("table_by_side.csv", T)
save("panel_b.csv", B)
for t in T:
    print(t["code"], t["endorsed"], f"{t['loss']}/{t['sided']} w{t['works']}", t["percent"], t["low"], t["high"], "| boot", t["boot_low"], t["boot_high"], "| st", t["percent_storylines"], "wk", t["percent_works"], "| no impl", t["loss_not_implicit"], t["sided_not_implicit"])

# 3. reversals
cell = {(t["code"], i): t for t, i in zip(T, itertools.cycle((0, 1, 2)))}
val = lambda t, k: float(t[k])
rev = []
nice = [c for c in NAMES if cell[c, 0]["thin"] == "no"]
for k, label in (("percent_works", "one vote per work"), ("percent_storylines", "one vote per storyline")):
    for a, b in itertools.combinations(nice, 2):
        x, y = cell[a, 0], cell[b, 0]
        if (val(x, "percent") - val(y, "percent")) * (val(x, k) - val(y, k)) < 0:
            rev.append({"check": f"order of two tensions, {label}", "a": a, "b": b, "a_was": x["percent"], "b_was": y["percent"], "a_now": x[k], "b_now": y[k]})
    for c in nice:
        t, o = cell[c, 0], cell["ALL", 0]
        if (val(t, "percent") - val(o, "percent")) * (val(t, k) - val(o, k)) < 0:
            rev.append({"check": f"side of the overall line, {label}", "a": c, "b": "ALL", "a_was": t["percent"], "b_was": o["percent"], "a_now": t[k], "b_now": o[k]})
    for c in ("ALL", *NAMES):
        x, y = cell[c, 1], cell[c, 2]
        if x["sided"] and y["sided"] and (val(x, "percent") - val(y, "percent")) * (val(x, k) - val(y, k)) < 0:
            rev.append({"check": f"first good against second within the tension, {label}", "a": f"{c} {x['endorsed']}", "b": f"{c} {y['endorsed']}", "a_was": x["percent"], "b_was": y["percent"], "a_now": x[k], "b_now": y[k]})
without = lambda t: t["loss_not_implicit"] / t["sided_not_implicit"] * 100
for a, b in itertools.combinations(nice, 2):
    x, y = cell[a, 0], cell[b, 0]
    if (val(x, "percent") - val(y, "percent")) * (without(x) - without(y)) < 0:
        rev.append({"check": "order of two tensions, without goods nobody defends", "a": a, "b": b, "a_was": x["percent"], "b_was": y["percent"], "a_now": f"{without(x):.1f}", "b_now": f"{without(y):.1f}"})
for c in nice:
    x, y = cell[c, 1], cell[c, 2]
    o = val(cell["ALL", 0], "percent")
    if (val(x, "percent") - o) * (val(y, "percent") - o) < 0:
        rev.append({"check": "the two endorsed sides fall on opposite sides of the overall line", "a": f"{c} {x['endorsed']} {x['loss']}/{x['sided']}", "b": f"{c} {y['endorsed']} {y['loss']}/{y['sided']}", "a_was": cell[c, 0]["percent"], "b_was": f"{o}", "a_now": x["percent"], "b_now": y["percent"]})
save("reversals.csv", rev)
print("\nREVERSALS")
for r in rev:
    print(r)

# 4. having or recovering somebody
a1 = {r["entry"]: r for r in E if r["code"] == "MT-A1"}
P = {r["entry"]: r for r in load(HERE / "readings_purpose.csv")}
L = {r["entry"]: r for r in load(HERE / "readings_loss.csv")}
love = {r["entry"] for r in a1.values() if r["ground"] == "child_or_love"}
order = {e for e, r in a1.items() if r["answer"] == "pole_1"}
assert set(P) <= set(a1) and love <= set(P) and len(love) == 15
assert {e for e in order if a1[e]["remainder"] == "yes"} == {e for e, r in L.items() if r["set"] in ("love", "order")}
assert all(e in mine and mine[e][2] == "yes" for e in L)
is_ = lambda k, ok: {e for e, r in P.items() if r[k] in ok}
Y, U = ("yes",), ("yes", "unsure")
three = ("recover_dead", "prevent_death", "become_parent")
groups = {"original grouping (R007)": love,
          "recovering someone already dead, clear cases": is_("recover_dead", Y), "recovering someone already dead, with doubtful ones": is_("recover_dead", U),
          "recovering someone dead, original 15 only": is_("recover_dead", Y) & love,
          "preventing an impending death, clear cases": is_("prevent_death", Y), "preventing an impending death, with doubtful ones": is_("prevent_death", U),
          "becoming a parent, clear cases": is_("become_parent", Y), "becoming a parent, with doubtful ones": is_("become_parent", U),
          "any of the three, clear cases": set().union(*(is_(k, Y) for k in three)), "any of the three, with doubtful ones": set().union(*(is_(k, U) for k in three))}
out = []
for g, s in groups.items():
    i, o = s & order, order - s
    los = lambda q: sum(a1[e]["remainder"] == "yes" for e in q)
    dec = lambda q: sum(e in L and L[e]["decision"] == "yes" for e in q)
    out.append({"group": g, "entries": len(s), "side_with_order": len(i), "loss": los(i), "rest_side_with_order": len(o), "rest_loss": los(o),
                "percent": pc(los(i) / len(i)), "rest_percent": pc(los(o) / len(o)), "loss_is_cost_of_choice": dec(i), "rest_loss_is_cost_of_choice": dec(o)})
save("sensitivity.csv", out)
print()
for r in out:
    print(list(r.values()))
print("overlaps in the 15", Counter(tuple(k for k in (*three, "other") if P[e][k] == "yes") for e in love))
kinds = []
for s in ("love", "order", "sample"):
    q = [r for r in L.values() if r["set"] == s]
    kinds.append({"set": s, "losses_read": len(q), "cost_of_the_choice": sum(r["decision"] == "yes" for r in q),
                  "only_harm_of_the_making": sum(r["decision"] == "no" and r["consequence"] == "yes" and r["unclear"] == "no" for r in q),
                  "unclear": sum(r["decision"] == "no" and r["unclear"] == "yes" for r in q), "first_death_also_shown": sum(r["motive"] == "yes" for r in q)})
save("loss_kinds.csv", kinds)
print(*kinds, sep="\n")
# the sample can be drawn again
pool = sorted(e for e, r in mine.items() if r[2] == "yes" and r[0] != "MT-A1")
random.seed(20261230)
assert set(random.sample(pool, 24)) == {e for e, r in L.items() if r["set"] == "sample"} and len(pool) == 146

# 5. origins
O = {r["entry"]: r for r in load(HERE / "readings_origins.csv")}
org = {r["entry"]: r["answer"] for r in E if r["code"] == "MT-A2" and r["subtype"] == "origins"}
g = lambda a: {"pole_2": "knowing", "pole_1": "not knowing"}.get(a, a)
assert set(O) == {e for e, a in org.items() if a != "pole_1"} and all(g(org[e]) == O[e]["answer_group"] for e in O)
print(Counter(map(g, org.values())), Counter(r["route"] for r in O.values()))

# 6. the companion table as text
md = ["| Tension | Either side | First good endorsed | Second good endorsed | One vote per work | Without goods nobody defends |", "|---|---|---|---|---|---|"]
frac = lambda t: f"{t['loss']}/{t['sided']}" + (f" ({int(100 * t['loss'] / t['sided'] + 0.5)}%)" if t["thin"] == "no" else "")
for c in sorted(NAMES, key=lambda c: (cell[c, 0]["thin"] == "yes", -float(cell[c, 0]["percent"]))) + ["ALL"]:
    t, x, y = (cell[c, i] for i in range(3))
    md.append(f"| {t['tension']} | {frac(t)} | {x['endorsed']}: {frac(x)} | {y['endorsed']}: {frac(y)} | {round(float(t['percent_works']))}% | {t['loss_not_implicit']}/{t['sided_not_implicit']} |")
(HERE / "table_by_side.md").write_text("Loss recorded / conflicts endorsing that side. No percentage is given below 10.\n\n" + "\n".join(md) + "\n", encoding="utf-8")
