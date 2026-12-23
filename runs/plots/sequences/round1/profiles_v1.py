"""The seven outlines as profiles, and the stories matched against them.

A profile is a list of stages in order. A stage has steps, which may come in any order inside it. A step is
(name, required or not, alternatives), an alternative being "AGENTS verbs PATIENTS" with "|" between options, in
medium terms (or fine ones, for a role); * is anyone. A story fits when every required step is found, partly when one
is missing. The ending is open: what happens there is reported, not asked for.
Run: uv run runs/plots/sequences/profiles.py"""
import re, statistics as st
from collections import Counter
from align import A, B, T, rng
from common import HERE, TERMS

CORE, OPT = True, False
MAKING = "makes|copies|alters|breeds"
ENDS = {"destroyed": ["* kills|defeats MADE|BORN", "MADE|BORN dies *"], "accepted": ["* accepts MADE|BORN"], "rejected": ["* rejects MADE|BORN"],
        "captive": ["* confines MADE|BORN"], "free": ["MADE|BORN escapes *", "* frees MADE|BORN"], "healed": ["* heals *"]}
PROFILES = {
 "The creature gets loose": [
  [("made", CORE, [f"MAKER|CHANCE {MAKING} MADE|ORIGINAL"])],
  [("loose", CORE, ["MADE escapes *", "* frees MADE", "RIVAL steals MADE"]), ("hidden or found out", OPT, ["MAKER hides MADE", "HERO|KIN|PEOPLE learns_origin|learns_secret MADE", "HERO warns MAKER"]),
   ("attacks people", CORE, ["MADE kills|harms|hunts PEOPLE|HERO|KIN|ORIGINAL"])],
  [("turns on its makers", OPT, ["MADE kills|harms MAKER|RIVAL"])]],
 "The made germ": [
  [("germ made", CORE, ["MAKER makes|alters GERM"])],
  [("loose", OPT, ["GERM escapes *", "* frees|steals GERM"]), ("infects", CORE, ["GERM infects *"])],
  [("the truth about it", OPT, ["HERO|PEOPLE|POWER learns_secret|learns_origin|warns MAKER|GERM", "MAKER reveals *"]), ("cure", CORE, ["* heals PEOPLE|HERO|KIN|MADE"])]],
 "The child who doesn't know": [
  [("made", CORE, [f"MAKER|CHANCE {MAKING} MADE|ORIGINAL"])],
  [("raised as one's own", CORE, ["MAKER|KIN accepts MADE"]), ("origin hidden", CORE, ["* hides MADE"])],
  [("learns what it is", CORE, ["MADE learns_origin MADE", "* reveals MADE"])],
  [("turns against the parent", OPT, ["MADE|ORIGINAL rejects|harms|kills|defies MAKER|KIN"])]],
 "The dead person copied": [
  [("a death", CORE, ["ORIGINAL dies *", "* kills ORIGINAL"])],
  [("copied", CORE, ["* copies ORIGINAL"])],
  [("loved as the lost one", OPT, ["MAKER|KIN accepts MADE"]), ("condemned", OPT, ["PEOPLE|POWER|KIN rejects MAKER|MADE"]), ("found out", OPT, ["* learns_origin|reveals MADE"])]],
 "Changed into a menace": [
  [("altered", CORE, ["* alters CHANGED"])],
  [("transforms", CORE, ["CHANGED transforms *"])],
  [("attacks", CORE, ["CHANGED kills|harms|hunts|uses|confines PEOPLE|HERO|KIN|MAKER|POWER"]), ("found out", OPT, ["HERO|KIN|PEOPLE|POWER learns_secret|learns_origin *"]), ("spreads", OPT, ["GERM infects *"])]],
 "The killer with bad blood": [
  [("the blood under suspicion", OPT, ["* tests|hides BORN", "PEOPLE warns KIN"]), ("kills", CORE, ["BORN kills *"])],
  [("found out", CORE, ["HERO|KIN|PEOPLE|POWER learns_secret|learns_origin BORN"])],
  [("strikes again", OPT, ["BORN kills|harms|confines *"])],
  [("stopped", CORE, ["* kills|confines|defeats BORN", "BORN dies *"])]],
 "Made for a purpose, and rebels": [
  [("made", CORE, [f"MAKER|POWER {MAKING} MADE|ORIGINAL"]), ("used or held", CORE, ["MAKER|POWER uses|confines MADE"])],
  [("learns the truth", OPT, ["MADE learns_origin|learns_secret MADE|MAKER|POWER"])],
  [("rebels", CORE, ["MADE defies|escapes|rejects|defeats|kills|harms MAKER|POWER"])]],
}

def fits_role(t, options):
    if options == "*": return True
    o = options.split("|"); return t in o or (t != "-" and TERMS[t]["medium"] in o)
def hit(e, alts):
    for alt in alts:
        a, v, p = alt.split(" ")
        if fits_role(e[0], a) and TERMS[e[1]]["medium"] in v.split("|") and fits_role(e[2], p): return True
    return False
def match(story, stages):
    """The best split of the events into consecutive stretches, one for each stage."""
    n = len(story); best = {0: (0, {})}
    for stage in stages:
        new = {}
        for i, (s, found) in best.items():
            for j in range(i, n + 1):
                got = {}
                for name, core, alts in stage:
                    k = next((k for k in range(i, j) if k not in got.values() and hit(story[k], alts)), None)
                    if k is not None: got[name] = k
                sc = s + sum(3 if core else 1 for name, core, _ in stage if name in got)
                if j not in new or sc > new[j][0]: new[j] = (sc, {**found, **got})
        best = new
    return max(best.values(), key=lambda t: t[0])[1]
def ending(story):
    for e in reversed(story):
        for name, alts in ENDS.items():
            if hit(e, alts): return name
    return "open"
def judge(story, stages):
    found = match(story, stages); steps = [s for stage in stages for s in stage]
    missing = [n for n, core, _ in steps if core and n not in found]
    n_core = sum(c for _, c, _ in steps)
    return ("fits" if not missing else "partly" if len(missing) == 1 and n_core > 2 else "no"), found, missing
def fine(s): return [(e["agent"], e["verb"], e["patient"]) for e in s["events"]]
def read_nine():
    out = {}
    for b in (HERE / "examples.md").read_text(encoding="utf-8").split("\n## ")[1:]:
        out[b.split(" (")[0]] = [tuple(x) for x in re.findall(r"^- (\S+) (\S+) (\S+)", b, re.M)]
    return out

if __name__ == "__main__":
    S = {i: fine(s) for i, s in A.items()}; D = {i: fine(s) for i, s in B.items()}; pool = [e for x in S.values() for e in x]
    fit = {}
    for name, stages in PROFILES.items():
        R = {i: judge(x, stages) for i, x in S.items()}; fit[name] = {i for i in S if R[i][0] == "fits"}
        rand = [sum(judge([rng.choice(pool) for _ in x], stages)[0] == "fits" for x in S.values()) for _ in range(200)]
        order = [sum(judge(rng.sample(x, len(x)), stages)[0] == "fits" for x in S.values()) for _ in range(200)]
        same = sum((judge(D[i], stages)[0] == "fits") == (i in fit[name]) for i in D); both = sum(judge(D[i], stages)[0] == "fits" and i in fit[name] for i in D); either = sum(judge(D[i], stages)[0] == "fits" or i in fit[name] for i in D)
        print(f"\n## {name}: {len(fit[name])} fit; random stories {st.mean(rand):.1f}; same events, order shuffled {st.mean(order):.1f}; second reading agrees on {same}/18 (fits in both {both}, in either {either})")
        for i in S:
            if R[i][0] == "fits": print("   ", T[i], "|", ", ".join(R[i][1]), "| ends", ending(S[i]))
        print("    partly:", "; ".join(f"{T[i]} (no {R[i][2][0]})" for i in S if R[i][0] == "partly"))
    c = Counter(sum(i in f for f in fit.values()) for i in S); print("\nprofiles per story", sorted(c.items()))
    print("none:", "; ".join(T[i] for i in S if not any(i in f for f in fit.values())))
    print("several:", "; ".join(f"{T[i]} = " + " + ".join(n for n, f in fit.items() if i in f) for i in S if sum(i in f for f in fit.values()) > 1))
    print("\n## The nine, not used to build the profiles")
    for t, x in read_nine().items():
        r = {n: judge(x, p) for n, p in PROFILES.items()}
        print("   ", t, "| fits:", [n for n in r if r[n][0] == "fits"], "| partly:", [f"{n} (no {r[n][2][0]})" for n in r if r[n][0] == "partly"], "| ends", ending(x))
