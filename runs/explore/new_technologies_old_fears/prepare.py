"""One row per coded work: its technologies, its concerns, and which technology each concern is tied to.

Reads the settled codings (works/codings of v1; runs/shared/codings of batch 7, the hold-out), v1's inputs, and the two
classifications written before any trend was looked at (concerns.csv, technologies.csv).
Writes works_long.csv (work, set, kind, value), works_table.csv and links.csv (work, warning, concern, technology, how).
Run: uv run runs/explore/new_technologies_old_fears/prepare.py
"""
import json
import re
from pathlib import Path

import pandas as pd

ROOT, OUT = Path(__file__).resolve().parents[3], Path(__file__).parent
IN = ROOT / "results/why_they_fear_us/v1/inputs"
TECHS = list(pd.read_csv(OUT / "technologies.csv").technology)
CONCERN = pd.read_csv(OUT / "concerns.csv").set_index("warning").concern.to_dict()
NOT_TRAITS = {"identity", "ancestry", "kinship", "whole_genome", "origin", "none", "not_stated"}  # derive_tags.py
KIN = {"identity", "ancestry", "kinship"}
MADE = {"engineered", "altered", "assembled", "cloned", "selected", "assisted"}


def read(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def lst(x):
    return x if isinstance(x, list) else [x]


def ever(p, trait):
    """The starting value of a trait and every later one."""
    out = {v for v in lst(p.get(trait, "none")) if isinstance(v, str)}
    for c in p.get("changes") or []:
        if c.get("trait") == trait:
            out |= {v for v in lst(c.get("value")) if isinstance(v, str)}
    return out


def technologies_of(a, people, made_microbes):
    """The technologies of one act, by the rules of technologies.csv; an `argue` has none."""
    if a["act"] == "argue":
        return set()
    how, trait, purpose = set(lst(a.get("technique", "none"))), set(lst(a.get("trait", "none"))), set(lst(a.get("purpose", "none")))
    on = [p["id"] for p in a.get("patients") or []]
    kinds = {i: ever(people[i], "kind") for i in on if i in people}
    human = {i for i, k in kinds.items() if "human" in k}
    microbe = {i for i, k in kinds.items() if "microbe" in k}
    other = {i for i, k in kinds.items() if i not in human | microbe and k & {"animal", "plant", "alien", "supernatural", "environment", "machine"}}
    products = {p["id"] for p in a.get("patients") or [] if p.get("role") == "product"}
    found = set()
    lab = how & {"assisted_reproduction", "molecular_test"}
    if ("selection" in how and not lab) or (a["act"] == "prevent" and a.get("by_heredity") == "yes" and human and not lab):
        found.add("Breeding and sterilisation")
    if "selection" in how and lab:
        found.add("Embryo or gamete selection")
    if "assisted_reproduction" in how or (a["act"] == "create" and any("assisted" in ever(people[i], "origin") for i in products if i in people)):
        found.add("Assisted reproduction")
    if "mutagenesis" in how:
        found.add("Mutation by radiation or chemicals")
    if "engineering" in how and human:
        found.add("Genetic engineering of people")
    if "engineering" in how and other:
        found.add("Genetic engineering of animals and plants")
    if (microbe | (set(lst(a.get("agents", []))) & set(people))) & made_microbes and a["act"] in {"create", "modify", "free", "use", "damage"}:
        found.add("Made or weaponised germs")
    if "cloning" in how:
        found.add("Cloning of people" if human else "Cloning of animals and others")
    if "molecular_test" in how and trait - NOT_TRAITS:
        found.add("Genetic tests of health and traits")
    if "molecular_test" in how and trait & KIN:
        found.add("DNA identification")
    if a["act"] in {"modify", "care"} and how & {"engineering", "biologic"} and "heal" in purpose:
        found.add("Gene therapy and biological cures")
    if a["act"] in {"create", "modify"} and how <= {"unexplained", "not_stated"} and not (microbe & made_microbes):
        found.add("Method not named")
    return found


def read_work(folder):
    facts = json.loads((folder / "facts.json").read_text(encoding="utf-8"))
    people = {p["id"]: p for p in facts["participants"]}
    acts = {a["order"]: a for a in facts["actions"]}
    created = {p["id"] for a in acts.values() if a["act"] == "create" for p in a.get("patients") or [] if p.get("role") == "product"}
    microbes = {i for i, p in people.items() if "microbe" in ever(p, "kind") and (ever(p, "origin") & MADE or i in created)}
    techs = {o: technologies_of(a, people, microbes) for o, a in acts.items()}
    techniques = {t for a in acts.values() if a["act"] != "argue" for t in lst(a.get("technique", "none"))}
    warned = json.loads((folder / "warnings.json").read_text(encoding="utf-8"))["entries"] if (folder / "warnings.json").exists() else []
    if warned and "field" in warned[0]:  # shared rules: only the dangers of genetics
        warned = [w for w in warned if "genetic" in w["field"]]
    links = []
    for w in warned:
        own = set().union(*(techs.get(o, set()) for o in w["acts"])) if w["acts"] else set()
        how = "in the warning's acts"
        if not own - {"Method not named"} and w["acts"]:  # go back to what caused them
            seen, todo = set(), list(w["acts"])
            while todo:
                o = todo.pop()
                if o in seen or o not in acts:
                    continue
                seen.add(o)
                todo += acts[o].get("caused_by") or []
            back = set().union(*(techs[o] for o in seen)) if seen else set()
            if back - own:
                own, how = own | back, "in an act that caused them"
        for t in sorted(own) or ["none"]:
            links.append({"warning": w["warning"], "concern": CONCERN.get(w["warning"], "Outside the list"), "stance": w["stance"], "weight": w["weight"],
                          "sufferers": w["sufferers"], "technology": t, "how": how if own else "no technology found"})
    text = json.dumps(facts, ensure_ascii=False).lower()
    words = {"word: genome editing": bool(re.search(r"crispr|gene[- ]edit|genome[- ]edit|gene editing", text)),
             "word: artificial womb": bool(re.search(r"artificial (womb|uterus|gestation)|ectogen|exowomb|womb tank|incubation tank|birthing (pod|tank)|gestation (pod|tank|chamber)", text)),
             "word: test tube or in vitro": bool(re.search(r"test[- ]tube|in vitro|\bivf\b", text)), "word: insemination": "inseminat" in text}
    return set().union(*techs.values()) if techs else set(), techniques, links, {k for k, v in words.items() if v}


def main():
    v1 = read(IN / "codings/works.csv")
    v1 = v1[v1.track == "full"].assign(sample="v1")
    info = json.loads((ROOT / "runs/codification/batch7/run_l.works.json").read_text(encoding="utf-8"))
    ids7 = [w["imdb_id"] for w in (info["works"] if isinstance(info, dict) else info)]
    population = read(IN / "population.csv").set_index("imdb_id")
    b7 = []
    for i in ids7:
        folder = ROOT / "runs/shared/codings" / i
        if (json.loads((folder / "meta.json").read_text(encoding="utf-8")))["track"] != "full":
            continue
        entry = json.loads((ROOT / f"works/entries/{i}.json").read_text(encoding="utf-8"))
        scope = json.loads((folder / "scope.json").read_text(encoding="utf-8"))
        derived = json.loads((folder / "derived.json").read_text(encoding="utf-8"))
        rel = {f["field"]: f["relevance"] for f in scope["fields"]}.get("genetic", "not_genetic")
        por = {f["field"]: f["portrayal"] for f in derived["by_field"]}.get("genetic", "not_rated")
        b7.append({"imdb_id": i, "title": entry["title"]["en"], "year": str(entry["year"]), "type": entry["type"], "groups": "|".join(entry["scope"]["groups"]),
                   "relevance": rel, "overall_portrayal": por, "sample": "batch7"})
    works = pd.concat([v1, pd.DataFrame(b7)])[["imdb_id", "title", "year", "type", "groups", "relevance", "overall_portrayal", "sample"]]
    long, links = [], []
    for w in works.itertuples():
        folder = ROOT / ("works/codings" if w.sample == "v1" else "runs/shared/codings") / w.imdb_id
        techs, techniques, found, words = read_work(folder)
        held = [x for x in found if x["stance"] != "rejected"]
        links += [{"imdb_id": w.imdb_id, "sample": w.sample} | x for x in found]
        conflicts = json.loads((folder / "conflicts.json").read_text(encoding="utf-8"))["entries"]
        goods = {c["code"][3:] for c in conflicts if c["code"].startswith("MV-") and ("genetic" in lst(c.get("field", "genetic")))}
        tensions = {c["code"] for c in conflicts if c["code"].startswith("MT-") and ("genetic" in lst(c.get("field", "genetic")))}
        sets = {"technology": techs, "technique": techniques, "word": words, "warning": {x["warning"] for x in held}, "concern": {x["concern"] for x in held},
                "warning_endorsed": {x["warning"] for x in held if x["stance"] == "endorsed"}, "warning_central": {x["warning"] for x in held if x["weight"] == "central"},
                "good": goods, "tension": tensions, "sufferers": {x["sufferers"] for x in held}}
        long += [{"imdb_id": w.imdb_id, "set": k, "value": v} for k, s in sets.items() for v in sorted(s)]
    entries = population.themes.to_dict()
    works["catalogue_themes"] = works.imdb_id.map(entries).fillna("")
    works.to_csv(OUT / "works_table.csv", index=False, lineterminator="\n")
    pd.DataFrame(long).to_csv(OUT / "works_long.csv", index=False, lineterminator="\n")
    links = pd.DataFrame(links)
    links.to_csv(OUT / "links.csv", index=False, lineterminator="\n")

    # Check: v1's JSON and v1's tables hold the same warnings.
    raw = read(IN / "codings/warnings.csv")
    raw = raw[raw.imdb_id.isin(set(v1.imdb_id))]
    a = set(zip(raw.imdb_id, raw.warning, raw.stance))
    mine = links[links["sample"] == "v1"]
    assert a == set(zip(mine.imdb_id, mine.warning, mine.stance)), "warnings differ from v1's tables"
    print(works["sample"].value_counts().to_dict(), "warning-technology links", len(links))
    entries_ = links.drop_duplicates(["imdb_id", "warning", "stance", "weight", "sufferers", "how"])
    print(entries_.groupby("sample").how.value_counts(normalize=True).round(3).to_string())
    print(pd.DataFrame(long).query("set in ['technology','concern','word']").merge(works[["imdb_id", "sample"]]).groupby(["set", "value", "sample"]).size().unstack().to_string())


if __name__ == "__main__":
    main()
