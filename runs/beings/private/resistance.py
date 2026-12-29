"""The chain institution -> scientist -> made being, from the settled codings (exploratory; no new blind coding). One row per scientist with power over a made being
(chain_cases.csv, made by chain.py). The 78 who stand or turn against whoever they work for were read one by one by the session, which knew the question
(resistance_reading.csv): for whom they resist, what it does to the being, and which acts are the resistance. The verdicts on those acts, and on the person at the start,
are the settled ones. Writes chain_scientists.csv. Run: uv run runs/beings/private/chain.py && uv run runs/beings/private/resistance.py"""
import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT, OUT = HERE.parents[2], HERE.parent / "results"
ORDER = ["serves_then_against", "against", "forced", "heads", "serves", "own_aims", "not_shown", "not_applicable"]  # a person with several storylines: the first of these
JUDGED = {"endorsed", "condemned", "contested"}
RESIST = {"serves_then_against", "against"}


def one(values):
    """One verdict of several acts: the same, `mixed`, or `not_judged`."""
    v = {x for x in values if x in JUDGED}
    return "not_judged" if not v else v.pop() if len(v) == 1 else "mixed"


def main():
    cases = pd.read_csv(OUT / "chain_cases.csv", keep_default_na=False)
    beings = pd.read_csv(ROOT / "runs/explore/technology_subject_and_fear/beings.csv", keep_default_na=False)
    beings = beings[beings["sample"] == "v1"].drop_duplicates(["imdb_id", "being"]).set_index(["imdb_id", "being"])
    read = pd.read_csv(HERE / "resistance_reading.csv", dtype=str, keep_default_na=False)
    rows = []
    for (i, s), g in cases.groupby(["imdb_id", "scientist"]):
        g = g.sort_values("position", key=lambda c: c.map(ORDER.index), kind="stable")
        folder = ROOT / "works/codings" / i
        facts, judged = (json.loads((folder / f"{n}.json").read_text(encoding="utf-8")) for n in ("facts", "judgements"))
        verdict = {j["ref"]: j["value"] for j in judged["judgements"] if j["element"] == "action"}
        mine = set(g.being)
        on = {a["order"]: a for a in facts["actions"] if s in a["agents"] and any(q["id"] in mine and q["id"] != s and q["role"] != "source" for q in a["patients"])}
        kinds = lambda *names: [o for o, a in on.items() if a["act"] in names]  # noqa: E731
        ill, well = kinds("use", "confine", "damage"), kinds("free", "care", "accept", "raise")
        b = beings.loc[[(i, x) for x in sorted(mine)]]
        same = g[g.position == g.position.iloc[0]]
        rows.append({"imdb_id": i, "scientist": s, "name": g.scientist_name.iloc[0], "position": g.position.iloc[0], "affiliation": g.affiliation.iloc[0], "at_the_start": same.framing.iloc[0], "at_the_end": same.framing_end.iloc[0],
                     "n_beings": len(mine), "uses_confines_harms": bool(ill), "frees": bool(kinds("free")), "helps": bool(well), "verdict_on_use": one(verdict.get(o) for o in ill), "verdict_on_help": one(verdict.get(o) for o in well),
                     "a_being_breaks_free": bool(b.breaks_free.any()), "a_being_harms_its_maker": bool(b.harms_maker.any())})
    t = pd.DataFrame(rows)
    against = t[t.position.isin(RESIST)]
    if set(zip(against.imdb_id, against.scientist, strict=True)) != set(zip(read.imdb_id, read.scientist, strict=True)):
        raise ValueError(f"resistance_reading.csv does not cover the {len(against)} who resist")
    verdicts = []
    for r in read.itertuples():
        judged = json.loads((ROOT / "works/codings" / r.imdb_id / "judgements.json").read_text(encoding="utf-8"))
        v = {j["ref"]: j["value"] for j in judged["judgements"] if j["element"] == "action"}
        verdicts.append(one(v.get(int(o)) for o in r.acts.split("|") if o))
    read["verdict_on_resistance"] = verdicts
    t = t.merge(read, on=["imdb_id", "scientist"], how="left", validate="one_to_one").fillna("not_applicable")
    t.to_csv(OUT / "chain_scientists.csv", index=False, lineterminator="\n")
    print(len(t), "scientists in", t.imdb_id.nunique(), "works")
    p = t.groupby("position").agg(n=("name", "size"), works=("imdb_id", "nunique"), uses=("uses_confines_harms", "sum"), helps=("helps", "sum"), frees=("frees", "sum"), both=("helps", lambda x: int((x & t.loc[x.index, "uses_confines_harms"]).sum())), breaks=("a_being_breaks_free", "sum"), harms_maker=("a_being_harms_its_maker", "sum"))
    print(p.to_string())
    print("\nperson at the start / end by position"); print(pd.crosstab(t.position, t.at_the_start).to_string()); print(pd.crosstab(t.position, t.at_the_end).to_string())
    a = t[t.position.isin(RESIST)].copy()
    a["for"] = [("being" if x == "yes" else "") + ("+others" if y == "yes" else "") + ("+self" if z == "yes" else "") for x, y, z in zip(a.for_being, a.for_others, a.for_self, strict=True)]
    a["whom"] = ["for the being" if x == "yes" else "for other people" if y == "yes" else "for oneself" for x, y in zip(a.for_being, a.for_others, strict=True)]
    print("\n", a["for"].value_counts().to_dict(), "\nscientists and works:", a.groupby("whom").imdb_id.agg(["size", "nunique"]).to_dict())
    for c in ("verdict_on_resistance", "at_the_start", "at_the_end", "to_the_being", "uses_confines_harms"):
        print("\n", pd.crosstab(a.whom, a[c]).to_string())
    print("\nstart, then verdict on the act"); print(pd.crosstab([a.whom, a.at_the_start], a.verdict_on_resistance).to_string())
    print("\nstart -> end"); print(pd.crosstab([a.whom, a.at_the_start], a.at_the_end).to_string())
    print("\nact endorsed, person at the end:", a[a.verdict_on_resistance == "endorsed"].groupby("whom").at_the_end.value_counts().to_dict())
    print("\nact endorsed, still villain or ambivalent"); print(a[(a.verdict_on_resistance == "endorsed") & a.at_the_end.isin(["villain", "ambivalent"])][["name", "imdb_id", "whom", "at_the_start", "at_the_end"]].to_string())


if __name__ == "__main__":
    main()
