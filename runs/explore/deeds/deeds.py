"""Exploration: is a scientist shown differently for observing, altering or creating a being, once
the cost to the being is held equal? One row per scientist or clinician (one person, not a group)
and storyline.

- subjects: the beings (human, animal, alien, creature; not germs, plants or things) in the person's
  genetic acts, other than the person. People whose only subject is themselves, or with none, are
  left out and counted; so are those whose only making is ordinary IVF (not genetic by the sheet).
- deed, the strongest genetic act on a subject: create > alter (`modify`, genetic `care`) > use >
  observe (`discover`).
- experiment: an act of theirs on a subject, other than finding out or telling, with purpose `know`
  (strict); or that, or marked `experimental` (wide: adds untested treatments).
- cost to the subjects in the person's own acts, genetic or not: injury_death (harm to life, body,
  genome or reproduction) > disturbance_captivity (any other harm, or a `confine`) > nothing.
- later_harm: an act that follows from their genetic acts (`caused_by`, at any distance) harms the
  life or body of anyone.
- made_for, from the purposes of their genetic acts on a subject: tool (`spare_parts`, `labour`, `food`,
  `spectacle`, `material`, `weapon`, `control`) > health (`heal`, `relieve`, `protect`) > child_or_return
  (`reproduce`, `bond`, `replicate`) > other. The first that applies; found by reading the clean cases.
- harms_others: any act of theirs harms someone who is neither a subject nor themselves.
  A clean case has cost nothing, no later_harm and no harms_others.
- shown as: `framing` of the practitioners table (villain = condemned, hero = endorsed).
Shares: one vote per work in each cell, over the people judged.

Run: uv run code/codings_tables.py --out DIR; uv run runs/explore/deeds/deeds.py --codings DIR
"""

import argparse
import json
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).parent
WHOLE = "not_applicable"
BEING = {"human", "animal", "alien", "supernatural"}
FINDING_OUT = {"discover", "reveal", "conceal", "argue"}
SUBJECT_ROLES = {"product", "affected", "source", "topic", "prevented", "carrier"}
DEEDS = ("observe", "use", "alter", "create")
DEED_OF = {"create": "create", "modify": "alter", "care": "alter", "use": "use", "discover": "observe"}
COSTS = ("nothing", "disturbance_captivity", "injury_death")
GRAVE = {"life", "body", "genome", "reproduction"}
MADE_FOR = (
    ("tool", {"spare_parts", "labour", "food", "spectacle", "material", "weapon", "control"}),
    ("health", {"heal", "relieve", "protect"}),
    ("child_or_return", {"reproduce", "bond", "replicate"}),
)
KEEPS = {"confine", "use", "raise"}


def read(folder, name):
    return pd.read_csv(folder / f"{name}.csv", dtype=str, keep_default_na=False)


def follow(actions, starts):
    """The orders of the acts that follow, at any distance, from `starts`."""
    reached, grew = set(starts), True
    while grew:
        new = {a["order"] for a in actions if set(a["caused_by"]) & reached} - reached
        reached |= new
        grew = bool(new)
    return reached


def describe(person, unit, facts, genetic):
    beings = {p["id"] for p in facts["participants"] if set(p.get("kind") or []) & BEING}
    acts = [a for a in facts["actions"] if unit in (WHOLE, a["unit"])]
    own = [a for a in acts if person in a["agents"]]
    gen = [a for a in own if a["order"] in genetic and a["act"] in DEED_OF]

    def on(a, wanted):
        return [q for q in a["patients"] if q["id"] in wanted and q["role"] in SUBJECT_ROLES]

    everyone = {q["id"] for a in gen for q in on(a, beings)}
    subjects = everyone - {person}
    if not subjects:
        return {"left_out": "only_self" if everyone else ("no_being" if gen else "no_deed")}
    ivf = any(a["act"] == "create" and a["order"] not in genetic and any(
        q["role"] == "product" and q["id"] in beings for q in a["patients"]) for a in own)
    if ivf and not any(a["act"] in {"create", "modify"} and on(a, subjects) for a in gen):
        return {"left_out": "makes_beings_by_ordinary_ivf"}
    deeds = {DEED_OF[a["act"]] for a in gen if on(a, subjects)}
    touching = [a for a in own if on(a, subjects)]
    harms = {o["domain"] for a in touching for q in on(a, subjects) for o in q["outcomes"] if o["valence"] == "harm"}
    confined = any(a["act"] == "confine" for a in touching)
    cost = COSTS[2] if harms & GRAVE else COSTS[1] if harms or confined else COSTS[0]
    doing = [a for a in touching if a["act"] not in FINDING_OUT]
    know = any("know" in a["purpose"] for a in doing)
    later = follow(acts, {a["order"] for a in gen}) - {a["order"] for a in gen}
    later_harm = any(
        o["valence"] == "harm" and o["domain"] in {"life", "body"}
        for a in acts if a["order"] in later for q in a["patients"] for o in q["outcomes"]
    )
    others = any(
        o["valence"] == "harm" for a in own for q in a["patients"]
        if q["id"] not in subjects | {person} for o in q["outcomes"]
    )
    aims = {x for a in gen if on(a, subjects) for x in a["purpose"]}
    return {
        "made_for": next((name for name, group in MADE_FOR if aims & group), "other"),
        "harms_others": others,
        "left_out": "no", "deed": max(deeds, key=DEEDS.index), "deeds": "|".join(sorted(deeds)),
        "experiment": know, "experiment_wide": know or any(a["experimental"] == "yes" for a in doing),
        "cost": cost, "later_harm": later_harm,
        "keeps": any(a["act"] in KEEPS for a in touching),
        "heals": any(set(a["purpose"]) & {"heal", "relieve"} for a in gen),
    }


def shares(people, by):
    """People, works, people judged, and the share of each framing, one vote per work in a cell."""
    judged = people[people.framing != WHOLE]
    votes = judged.assign(vote=1 / judged.groupby([*by, "imdb_id"]).imdb_id.transform("size"))
    table = votes.pivot_table(index=by, columns="framing", values="vote", aggfunc="sum", fill_value=0)
    out = people.groupby(by).agg(people=("imdb_id", "size"), works=("imdb_id", "nunique"))
    out["judged"] = judged.groupby(by).size()
    return out.join((table.div(table.sum(axis=1), axis=0) * 100).round(0)).fillna(0).astype(int)


def pairs(people, low, high):
    """Storylines with both deeds: in how many each is the more condemned."""
    judged = people[people.framing != WHOLE].assign(v=lambda x: (x.framing == "villain").astype(float))
    means = judged.pivot_table(index=["imdb_id", "unit"], columns="deed", values="v")
    both = means[[low, high]].dropna()
    return (f"{low} v {high}: {len(both)} storylines; {high} more condemned {(both[high] > both[low]).sum()}, "
            f"{low} more {(both[low] > both[high]).sum()}, same {(both[low] == both[high]).sum()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codings", type=Path, required=True)
    folder = parser.parse_args().codings
    actions, pract, sci, works = (read(folder, n) for n in ("actions", "practitioners", "scientists", "works"))
    genetic = {}
    for a in actions[actions.genetic == "yes"].itertuples():
        genetic.setdefault(a.imdb_id, set()).add(int(a.order))
    merged = pract.merge(sci[["imdb_id", "participant", "unit", "expertise"]],
                         on=["imdb_id", "participant", "unit"], how="left", validate="one_to_one")
    print("practitioner rows", len(pract), "without a scientist row", int(merged.expertise.isna().sum()))
    rows, dropped = [], Counter()
    for x in merged.itertuples():
        if not set(str(x.expertise).replace(", ", "|").split("|")) & {"scientist", "clinician"}:
            dropped["not_scientist_or_clinician"] += 1
            continue
        facts = json.loads((ROOT / "works/codings" / x.imdb_id / "facts.json").read_text(encoding="utf-8"))
        who = {p["id"]: p for p in facts["participants"]}[x.participant]
        if who.get("collectivity") != "single":
            dropped["group"] += 1
            continue
        found = describe(x.participant, x.unit, facts, genetic.get(x.imdb_id, set()))
        if found["left_out"] != "no":
            dropped[found["left_out"]] += 1
            continue
        rows.append({"imdb_id": x.imdb_id, "unit": x.unit, "participant": x.participant, "name": who["name"],
                     "central": x.central, "framing": x.framing, **found})
    people = pd.DataFrame(rows).merge(works[["imdb_id", "title", "year"]], on="imdb_id", validate="many_to_one")
    people["deed"] = pd.Categorical(people.deed, DEEDS, ordered=True).astype(str)
    people.sort_values(["imdb_id", "unit", "participant"]).to_csv(OUT / "people.csv", index=False)
    print("left out", dict(dropped), "| kept", len(people), "in", people.imdb_id.nunique(), "works")
    free = people[people.cost == "nothing"]
    clean = free[~free.later_harm & ~free.harms_others]
    for name, table, by in (
        ("deed", people, ["deed"]), ("cost", people, ["cost"]), ("deed_cost", people, ["deed", "cost"]),
        ("nocost_later", free, ["deed", "later_harm"]), ("nocost_central", free, ["central", "deed"]),
        ("nocost_experiment", free, ["deed", "experiment"]), ("made_for", people, ["deed", "made_for"]),
        ("nocost_made_for", free, ["deed", "made_for"]), ("clean_made_for", clean, ["deed", "made_for"]),
        ("clean", clean, ["deed"]), ("clean_central", clean, ["central", "deed"]),
        ("clean_experiment", clean, ["deed", "experiment_wide"]),
        ("clean_heals", clean, ["deed", "heals"]),
        ("experiment", people, ["experiment"]), ("experiment_wide", people, ["experiment_wide"]),
        ("deed_experiment", people, ["deed", "experiment"]), ("experiment_cost", people, ["experiment", "cost"]),
        ("experiment_wide_cost", people, ["experiment_wide", "cost"]),
        ("keeps_cost", people, ["keeps", "cost"]),
    ):
        result = shares(table, by)
        result.to_csv(OUT / f"{name}.csv")
        print(f"\n== {name}\n{result.to_string()}")
    for label, table in (("all", people), ("no cost", free)):
        for low, high in (("observe", "alter"), ("observe", "create"), ("alter", "create")):
            print(label, "|", pairs(table, low, high))


if __name__ == "__main__":
    main()
