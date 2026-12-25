"""Exploration: are scientists shown differently when they work for an institution, above all a powerful one,
or on their own account? One row per single scientist or clinician and storyline (practitioners table).

- group, from `affiliation` (facts sheet): powerful (corporation, military, government), knowledge (academia,
  medical), outlaw (criminal, religious), independent, other (family, community), unknown (unknown,
  not_stated).
- stance, from the practitioners sheet (`organisation`): independent, heads, aligned, against, coerced; the
  value before any turn, `turns` when it changes to `against`.
- deed, cost, aim: v1's deeds analysis, for those who act on a being.
Shares: one vote per work in each cell, over the people judged. Not weighted, not reviewed.

Run: uv run runs/explore/institutions/institutions.py   (reads results/why_they_fear_us/v1 and the settled
practitioner codings: works/codings/<id>/practitioners.json, else the pilot's settled folder)
"""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
V1 = ROOT / "results/why_they_fear_us/v1"
PILOT = ROOT / "runs/codification/practitioners_trial2/settled"
OUT = Path(__file__).parent
KEY = ["imdb_id", "unit", "participant"]
GROUP = {"corporation": "powerful", "military": "powerful", "government": "powerful", "academia": "knowledge",
         "medical": "knowledge", "criminal": "outlaw", "religious": "outlaw", "independent": "independent",
         "other": "other", "unknown": "unknown", "not_stated": "unknown"}


def read(name):
    return pd.read_csv(V1 / name, dtype=str, keep_default_na=False)


def read_stances(works):
    rows, without = [], []
    for work in works:
        path = ROOT / "works/codings" / work / "practitioners.json"
        path = path if path.exists() else PILOT / f"{work}.practitioners.json"
        if not path.exists():
            without.append(work)
            continue
        for x in json.loads(path.read_text(encoding="utf-8"))["records"]:
            changes = [c for c in x.get("changes", []) if c.get("trait") == "organisation"]
            rows.append({"imdb_id": work, "unit": x["unit"], "participant": x["participant"],
                         "stance": x["traits"]["organisation"], "capacity": x["traits"]["capacity"],
                         "turns": any(c.get("value", c.get("to")) == "against" for c in changes)})
    print("works with no practitioner coding", len(without))
    return pd.DataFrame(rows)


def shares(people, by):
    judged = people[people.framing != "not_applicable"]
    votes = judged.assign(vote=1 / judged.groupby([*by, "imdb_id"]).imdb_id.transform("size"))
    table = votes.pivot_table(index=by, columns="framing", values="vote", aggfunc="sum", fill_value=0)
    out = judged.groupby(by).agg(judged=("imdb_id", "size"), works=("imdb_id", "nunique"))
    return out.join((table.div(table.sum(axis=1), axis=0) * 100).round(0)).fillna(0).astype(int)


def level(people, by, strata):
    """The villain and hero shares of each group if every group had the same mix of strata (that of everyone),
    over the strata where all the groups have people."""
    judged = people[people.framing != "not_applicable"]
    mix = judged.groupby(strata).size()
    cells = shares(judged, [by, *strata])
    groups = sorted(judged[by].unique())
    rows = {}
    common = [s for s in mix.index if all((g, *(s if isinstance(s, tuple) else (s,))) in cells.index for g in groups)]
    weight = mix[common] / mix[common].sum()
    for g in groups:
        rows[g] = {k: round(sum(weight[s] * cells.loc[(g, *(s if isinstance(s, tuple) else (s,))), k] for s in common))
                   for k in ("villain", "hero")}
    print(f"  common strata {len(common)} of {len(mix)}, {mix[common].sum()} of {mix.sum()} people")
    return pd.DataFrame(rows).T


def pairs(people, column, low, high):
    judged = people[people.framing != "not_applicable"].assign(v=lambda x: (x.framing == "villain").astype(float))
    means = judged.pivot_table(index=["imdb_id", "unit"], columns=column, values="v")
    both = means[[low, high]].dropna()
    return (f"{low} v {high}: {len(both)} storylines; {high} more condemned {(both[high] > both[low]).sum()}, "
            f"{low} more {(both[low] > both[high]).sum()}, same {(both[low] == both[high]).sum()}")


def main():
    pract = read("inputs/codings/practitioners.csv")
    sci = read("inputs/codings/scientists.csv")[[*KEY, "expertise"]]
    part = read("inputs/codings/participants.csv")[["imdb_id", "id", "name", "collectivity"]].rename(columns={"id": "participant"})
    works = read("inputs/codings/works.csv")[["imdb_id", "title", "year"]]
    every = pract.merge(sci, on=KEY, validate="one_to_one").merge(part, on=["imdb_id", "participant"], validate="many_to_one")
    every = every.merge(works, on="imdb_id", validate="many_to_one")
    every["group"] = every.affiliation.map(GROUP)
    assert every.group.notna().all()
    is_scientist = every.expertise.map(lambda e: bool({"scientist", "clinician"} & set(e.replace(", ", "|").split("|"))))
    people = every[is_scientist & (every.collectivity == "single")]
    people = people.merge(read_stances(sorted(people.imdb_id.unique())), on=KEY, how="left", validate="one_to_one")
    print("people", len(people), "in", people.imdb_id.nunique(), "works; without a stance", int(people.stance.isna().sum()))
    people = people.fillna({"stance": "not_coded", "turns": False})
    cases = read("deeds/deed_cases.csv")[[*KEY, "deed", "cost", "aim"]]
    people = people.merge(cases, on=KEY, how="left", validate="one_to_one").fillna({"deed": "no_being", "cost": "none", "aim": "none"})
    people["place"] = people.stance.where(~((people.stance == "aligned") & people.turns), "aligned_then_against")
    people.drop(columns=["expertise"]).sort_values(KEY).to_csv(OUT / "people.csv", index=False)
    every[every.collectivity == "organisation"][[*KEY, "name", "title", "affiliation", "framing"]].sort_values(KEY).to_csv(
        OUT / "organisation_cases.csv", index=False)
    main3 = people[people.group.isin(["powerful", "knowledge", "independent"])]
    acts = main3[main3.deed != "no_being"].assign(costs=lambda x: x.cost != "nothing")
    tables = (("group", people, ["group"]), ("affiliation", people, ["affiliation"]), ("stance", people, ["stance"]),
              ("group_stance", people, ["group", "stance"]), ("group_deed", acts, ["group", "deed"]),
              ("group_cost", acts, ["group", "costs"]), ("group_aim", acts, ["group", "aim"]),
              ("group_central", main3, ["group", "central"]),
              ("place", main3, ["group", "place"]),
              ("organisations", every[every.collectivity == "organisation"], ["affiliation"]))
    for name, table, by in tables:
        result = shares(table, by)
        result.to_csv(OUT / f"{name}.csv")
        print(f"\n== {name}\n{result.to_string()}")
    print("\nmix of deeds, %\n", (pd.crosstab(acts.group, acts.deed, normalize="index") * 100).round().to_string())
    print("\nmix of aims, %\n", (pd.crosstab(acts.group, acts.aim, normalize="index") * 100).round().to_string())
    print("costs the being, %\n", (acts.groupby("group").costs.mean() * 100).round().to_string())
    for strata in (["deed"], ["deed", "costs"], ["aim", "costs"]):
        print("\nsame mix of", strata)
        print(level(acts, "group", strata).to_string())
    print()
    for low, high in (("independent", "powerful"), ("knowledge", "powerful"), ("knowledge", "independent")):
        print(pairs(people, "group", low, high))
    for low, high in (("against", "aligned"), ("aligned", "heads"), ("aligned", "independent"), ("coerced", "aligned")):
        print(pairs(people, "stance", low, high))


if __name__ == "__main__":
    main()
