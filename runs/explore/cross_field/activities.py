"""Where each of the 560 rated works stands under the revised definitions of research and application (runs/activity/sheet.md), and the distributions.
Coded: the 320 works read for it. Derived: the other 240, from their coded acts. An act's chance of being research, or application, is the share of acts of the
same kind that the coders of the 320 gave to it (`feature`: experiment, aims to know, aims to identify, kind of act). A work's trace is its strongest act:
yes >= .5, unclear .2 to .5, none < .2 (cuts guessed; checked below on the 320).
Writes works_560.csv, activity_distributions.csv, activity_paired.csv, activity_checks.md. Run: uv run python runs/explore/cross_field/activities.py"""
import random
from common import *

SEED, DRAWS = 20261229, 4000
ans = activity_answers()
def acts_of(i): return [a for a in facts(i)["actions"] if a["order"] in GENETIC[i]]
KIND = {i: [(feature(a), a["order"]) for a in acts_of(i)] for i in RATED}
def rates(skip=None):
    t = collections.defaultdict(lambda: [0, 0.0, 0.0])
    for i in ans:
        if i == skip or i not in KIND: continue
        for f, o in KIND[i]:
            t[f][0] += 1
            for k, name in ((1, "research"), (2, "application")): t[f][k] += sum(o in d[name]["acts"] for d in ans[i])/len(ans[i])
    return t
ALL = rates()
def trace(i, k, t):
    s = max((t[f][k]/t[f][0] if f in t and t[f][0] >= 5 else 0.5 for f, _ in KIND[i]), default=0)
    return "yes" if s >= .5 else "unclear" if s >= .2 else "none"

# The 25 works with no act by a practitioner: read by the session in the coded acts and the coders' reasons (one reader, provisional).
NEITHER = {**dict.fromkeys("tt0067525 tt0084726 tt0094668 tt0149027 tt0298296 tt0338470 tt0557346 tt0623974 tt2063243 tt2374144".split(), "application_only"),
           **dict.fromkeys("tt0094929 tt1089502 tt11815960 tt3260022 tt10367074 tt4575932".split(), "fits_neither"),
           **dict.fromkeys("tt0003890 tt0074292 tt0079758 tt0502907 tt0779668 tt1190080 tt1554803 tt2299206 tt26785742".split(), "unclear")}
state, basis = {}, {}
for i in RATED:
    g = v1_group(i)
    if g == "both":
        r, a = SETTLED[i]["research"], SETTLED[i]["application"]; basis[i] = "coded"
        state[i] = "both_judged" if r in VALUES and a in VALUES else "application_only" if r == "not_shown" and a in VALUES else "research_only" if a == "not_shown" else "application_cannot_tell"
    elif g == "neither": state[i], basis[i] = NEITHER[i], "session_reading"
    else:
        r, a = trace(i, 1, ALL), trace(i, 2, ALL); basis[i] = "derived"
        state[i] = "application_only" if (r, a) == ("none", "yes") else "probably_both" if (r, a) == ("yes", "yes") else "unclear"
out = [(i, WORKS[i]["title"], WORKS[i]["year"], v1_group(i), state[i], basis[i], WORKS[i]["overall_portrayal"],
        SETTLED[i]["research"] if v1_group(i) == "both" else "not_coded", SETTLED[i]["application"] if v1_group(i) == "both" else "not_coded",
        trace(i, 1, ALL), trace(i, 2, ALL)) for i in RATED]
write("works_560.csv", ("imdb_id","title","year","v1_group","state","basis","genetics_as_a_whole","research","application","trace_research","trace_application"), out)
table = collections.Counter((r[3], r[4], r[5]) for r in out)
print(len(out)); [print(n, k) for k, n in sorted(table.items())]

BOTH = [r for r in out if r[4] == "both_judged"]
dist = []
def add(name, basis_, vals):
    c = collections.Counter(vals); n = sum(c.values()); dist.append((name, basis_, n, *(c[v] for v in VALUES), *(f"{c[v]/n:.3f}" if n else "-" for v in VALUES)))
add("research: all works judged for it", "coded", [r[7] for r in out if r[7] in VALUES])
add("application: all works judged for it", "coded", [r[8] for r in out if r[8] in VALUES])
add("both: research", "coded", [r[7] for r in BOTH]); add("both: application", "coded", [r[8] for r in BOTH]); add("both: genetics as a whole", "coded", [r[6] for r in BOTH])
add("research alone", "coded", [r[7] for r in out if r[4] == "research_only"])
add("application alone", "coded", [r[8] for r in out if r[4] == "application_only" and r[5] == "coded"])
add("application alone", "derived: the judgement of genetics as a whole", [r[6] for r in out if r[4] == "application_only" and r[5] != "coded"])
add("probably both, not judged apart", "genetics as a whole", [r[6] for r in out if r[4] == "probably_both"])
add("unclear which", "genetics as a whole", [r[6] for r in out if r[4] == "unclear"])
add("fits neither", "genetics as a whole", [r[6] for r in out if r[4] == "fits_neither"])
add("all 560", "genetics as a whole", [r[6] for r in out])

# Is the judgement of the whole that of the only activity shown? And how well does the trace find the works without research?
def agree(sel, k): return sum(r[k] == r[6] for r in sel), len(sel)
only_a = [r for r in out if r[4] == "application_only" and r[5] == "coded"]; only_r = [r for r in out if r[4] == "research_only"]
checks = [f"- Only application shown and judged: it equals the judgement of the whole in {agree(only_a, 8)}", f"- Only research shown: {agree(only_r, 7)}",
          f"- Both shown: application equals the whole in {agree(BOTH, 8)}, research in {agree(BOTH, 7)}"]
for k, name, col in ((1, "research", 7), (2, "application", 8)):
    c = collections.Counter(("shown" if SETTLED[i][name] != "not_shown" else "not shown", trace(i, k, rates(i))) for i in RATED if v1_group(i) == "both")
    checks.append(f"- Trace of {name}, each work left out of its own rates: {dict(c)}")

# All applications, all 560: the works not judged apart get application's value with the chances seen among the works judged for it, given the whole.
rng = random.Random(SEED)
pool = [(r[6], r[8]) for r in out if r[8] in VALUES]; rpool = [(r[6], r[7]) for r in out if r[7] in VALUES]
def impute(pairs, need, known):
    sims = []
    for _ in range(DRAWS):
        b = [pairs[rng.randrange(len(pairs))] for _ in pairs]; by = collections.defaultdict(list)
        for w, v in b: by[w].append(v)
        vals = [known[rng.randrange(len(known))] for _ in known]
        vals += [rng.choice(by[w]) if by[w] else w for w in (need[rng.randrange(len(need))] for _ in need)]
        c = collections.Counter(vals); sims.append([c[v]/len(vals) for v in VALUES])
    return [(sum(s[k] for s in sims)/DRAWS, *(sorted(s[k] for s in sims)[int(q*DRAWS)] for q in (.025, .975))) for k in range(4)]
need_a = [r[6] for r in out if r[8] not in VALUES and r[4] in ("application_only", "probably_both")]
need_a2 = need_a + [r[6] for r in out if r[4] == "unclear"]
need_r = [r[6] for r in out if r[7] not in VALUES and r[4] == "probably_both"]
for name, pairs, need, known in (("all applications: judged + sure to have it", pool, need_a, [r[8] for r in out if r[8] in VALUES]), ("the same + unclear", pool, need_a2, [r[8] for r in out if r[8] in VALUES]),
                          ("all research: judged + probable", rpool, need_r, [r[7] for r in out if r[7] in VALUES])):
    e = impute(pairs, need, known); n = len(need)+len(known)
    dist.append((name, f"estimated for {len(need)}", n, *("-",)*4, *(f"{m:.3f} ({lo:.2f}-{hi:.2f})" for m, lo, hi in e)))
write("activity_distributions.csv", ("group","basis","works",*VALUES,*(f"share_{v}" for v in VALUES)), dist)
cross = collections.Counter((r[7], r[8]) for r in BOTH)
write("activity_paired.csv", ("research",*(f"application_{v}" for v in VALUES)), [(v, *(cross[v, a] for a in VALUES)) for v in VALUES])
(HERE/"activity_checks.md").write_text("\n".join(checks)+"\n", encoding="utf-8")
print("\n".join(checks)); [print(d) for d in dist]
