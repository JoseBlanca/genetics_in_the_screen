"""One row per being made or changed by genetics, with its technique, subject, standing, purposes and the two concerns.
Definitions: definitions.md. Reads the settled codings of v1 and of batch 7 (hold-out) and change_decisions.csv. Writes beings.csv, works.csv.
Run: uv run runs/explore/technology_subject_and_fear/prepare.py"""
import gzip
import json
from pathlib import Path

import pandas as pd

ROOT, OUT = Path(__file__).resolve().parents[3], Path(__file__).parent
PREVIOUS = OUT.parent / "new_technologies_old_fears"
TECHNIQUES = {"engineering", "cloning", "mutagenesis", "selection", "assisted_reproduction", "contagion", "biologic", "unexplained", "not_stated", "recombination"}
OTHER_KINDS = {"animal", "plant", "alien", "microbe", "supernatural"}
MADE_ORIGINS = {"assisted", "selected", "cloned", "engineered", "altered", "assembled"}
CHANGED_TRAITS = {"origin", "kind", "genetic_status", "variant_origin"}
PURPOSE = {"heal": "heal or protect", "relieve": "heal or protect", "protect": "heal or protect", "preserve": "heal or protect", "know": "know", "prove": "know", "reproduce": "child or bond", "bond": "child or bond",
           "enhance": "enhance", "shape_heredity": "enhance", "weapon": "weapon", "punish": "weapon", "labour": "use", "spare_parts": "use", "material": "use", "food": "use", "spectacle": "use", "control": "use",
           "acquire": "use", "replicate": "copy", "mastery": "mastery"}
WARN = {"loss_narrow": {"A1", "A7"}, "loss_neutral": {"A1", "A5", "A7", "A9"}, "loss_broad": {"A1", "A2", "A5", "A7", "A9"}, "use_narrow": {"B4"}, "use_neutral": {"B3", "B4", "B6"},
        "use_broad": {"B1", "B3", "B4", "B5", "B6", "B9"}, "turns_A7": {"A7"}, "creature_A1": {"A1"}, "monster_A5": {"A5"}, "powers_A9": {"A9"}, "weapon_B3": {"B3"}, "taken_B6": {"B6"}}


def lst(x):
    return x if isinstance(x, list) else [] if x is None else [x]


def subject_of(kinds):
    if "human" in kinds:
        return "human mixed" if kinds & OTHER_KINDS else "human"
    for k in ("microbe", "animal", "plant"):
        if k in kinds:
            return k
    return "other"


def value_ever(p, trait):
    return set(lst(p.get(trait))) | {v for c in lst(p.get("changes")) if c.get("trait") == trait for v in lst(c.get("value"))}


def harms_other(a, being):
    return a["act"] == "damage" and any(q["id"] != being and any(o["valence"] == "harm" for o in lst(q.get("outcomes"))) for q in lst(a.get("patients")))


def read_decisions():
    """Who was really changed, decided by reading where the coding does not say: (work, being, act order or "all") -> yes or no."""
    table = pd.read_csv(OUT / "change_decisions.csv", dtype=str, keep_default_na=False)
    keys = list(zip(table.imdb_id, table.being, table.act, strict=True))
    if len(set(keys)) != len(keys) or not set(table.changed) <= {"yes", "no"}:
        message = "change_decisions.csv: a repeated case, or a value other than yes and no"
        raise ValueError(message)
    return dict(zip(keys, table.changed, strict=True))


def is_being(person):
    """Not a thing, a record or an abstract participant."""
    return person.get("abstract") in (None, "not_applicable") and bool(set(lst(person.get("kind"))) - {"thing", "not_applicable", "not_stated"})


def is_changed(person, how):
    """Coded evidence that the being itself was changed, not only harmed by the change of another."""
    return (
        bool(set(lst(person.get("origin"))) & MADE_ORIGINS)
        or any(c["trait"] in CHANGED_TRAITS for c in lst(person.get("changes")))
        or any(o["domain"] == "genome" for _, q in how for o in lst(q.get("outcomes")))
    )


def find_making(imdb_id, people, acts, decisions):
    """Being -> its acts of making or changing. "Affected" by an act of changing is not enough: the coding also lists there
    those the change harmed or helped (Shindo, who loses money when Godzilla is changed)."""
    making = {}
    for a in acts:
        if a["act"] not in {"create", "modify"} or not set(lst(a.get("technique"))) & TECHNIQUES or a.get("agency") == "none":
            continue
        for q in lst(a.get("patients")):
            if (q["role"] == "product" and a["act"] == "create") or (q["role"] == "affected" and a["act"] == "modify"):
                if decisions.get((imdb_id, q["id"], str(a["order"]))) != "no":
                    making.setdefault(q["id"], []).append((a, q))
    kept = {}
    for b, how in making.items():
        if b not in people or not is_being(people[b]):
            continue
        decision = decisions.get((imdb_id, b, "all"))
        created = any(a["act"] == "create" for a, _ in how)
        if decision is None and not created and not is_changed(people[b], how):
            message = f"{imdb_id} {b}: affected by a change, no coded evidence that it was changed; decide it in change_decisions.csv"
            raise ValueError(message)
        if decision != "no":
            kept[b] = how
    return kept


def beings_of(work, folder, decisions):
    facts, judged, conflicts, warned = (json.loads((folder / f"{n}.json").read_text(encoding="utf-8")) for n in ("facts", "judgements", "conflicts", "warnings"))
    people = {p["id"]: p for p in facts["participants"]}
    acts = sorted(facts["actions"], key=lambda a: a["order"])
    entries = [w for w in warned["entries"] if w["stance"] != "rejected" and "genetic" in lst(w.get("field", "genetic"))]
    verdict = {(j["element"], str(j["ref"])): j["value"] for j in judged["judgements"]}
    later = {}
    for c in judged["changes"]:
        if c.get("element", "participant") == "participant":
            later.setdefault(str(c.get("ref", c.get("participant"))), set()).add(c.get("value"))
    fates = {}
    for f in judged["fates"]:
        fates.setdefault(f["participant"], set()).add(f["fate_just"])
    violations = [c for c in conflicts["entries"] if c["code"].startswith("MV-")]
    accounts = [c for c in conflicts["entries"] if c["code"] == "AC-G1"]
    making = find_making(work.imdb_id, people, acts, decisions)
    rows = []
    for b, how in making.items():
        p = people[b]
        created = any(a["act"] == "create" for a, _ in how)
        kinds = set(lst(p.get("kind")))
        orders = {a["order"] for a, _ in how}
        makers = {m for a, _ in how for m in lst(a.get("agents")) if m != b and m in people}
        sponsors = {m for a, _ in how for m in lst(a.get("instigator")) if m in people}
        purposes = {PURPOSE.get(x, "not stated or other") for a, _ in how for x in lst(a.get("purpose"))}
        own = [a for a in acts if b in lst(a.get("agents"))]
        on = [a for a in acts if any(q["id"] == b for q in lst(a.get("patients")))]
        touching = orders | {a["order"] for a in own + on}
        codes = {w["warning"] for w in entries if set(w["acts"]) & touching}
        own_codes = {w["warning"] for w in entries if set(w["acts"]) & orders}
        # its group acts too: a member of a made population
        damage = [a for a in own if harms_other(a, b)]
        on_maker = [a for a in damage if {q["id"] for q in a["patients"] if any(o["valence"] == "harm" for o in lst(q.get("outcomes")))} & makers]
        breaks = [a for a in own if a["act"] == "free" and (any(q["id"] == b for q in lst(a.get("patients"))))]
        freed = [a for a in on if a["act"] == "free" and b not in lst(a.get("agents"))]
        used = [a for a in on if a["act"] in {"use", "confine"} and b not in lst(a.get("agents")) and a["order"] not in orders and any(q["id"] == b and q["role"] in {"affected", "source", "carrier"} for q in a["patients"])]
        of = lambda xs: "|".join(sorted({verdict.get(("action", str(a["order"])), "not_judged") for a in xs})) or "none"  # noqa: E731
        own_verdict = verdict.get(("participant", b), "not_judged")
        relations = [r for r in lst(facts.get("relations")) if b in (r.get("a"), r.get("b")) and r.get("relation") in {"partner_of", "rearing_parent_of", "rearing_sibling_of"}]
        role = p.get("narrative_role")
        roles = {x["value"] for x in role} if isinstance(role, list) and role and isinstance(role[0], dict) else set(lst(role))
        g1 = [c for c in accounts if b in {m for pole in c["poles"] for m in pole["bearers"]} or set(c["evidence"].get("actions", [])) & touching]
        row = {
            "imdb_id": work.imdb_id, "sample": work.sample, "being": b, "name": p.get("name", ""), "kinds": "|".join(sorted(kinds)), "subject": subject_of(kinds), "collectivity": p.get("collectivity", "not_stated"),
            "mode": "created" if created else "modified", "techniques": "|".join(sorted({t for a, _ in how for t in lst(a.get("technique"))})), "purposes": "|".join(sorted(purposes)),
            "experimental": any(a.get("experimental") == "yes" for a, _ in how), "self_made": all(b in lst(a.get("agents")) for a, _ in how), "accident": all(a.get("agency") in {"nonvolitional", "instinctive"} for a, _ in how),
            "consent": "|".join(sorted({q.get("consent", "not_stated") for _, q in how})), "maker_affiliation": "|".join(sorted({str(people[m].get("affiliation")) for m in makers | sponsors})) or "none", "maker_motive": "|".join(sorted({x for a, _ in how for x in lst(a.get("motive"))})),
            "sponsored": bool(sponsors - makers), "beneficiary_is_being": any(b in lst(a.get("beneficiary")) for a, _ in how), "mind": "|".join(lst(p.get("mind"))) or "not_stated", "mind_ever_person": "person" in value_ever(p, "mind"),
            "own_aims": any(a.get("agency") == "intentional" and set(lst(a.get("purpose"))) - {"not_stated", "not_applicable", "none"} for a in own), "speaks": any(a["act"] in {"argue", "reveal"} for a in own),
            "bonds": bool(relations) or any(a["act"] == "accept" for a in own + on), "n_acts": len(own), "n_touching": len(touching), "protagonist": "protagonist" in roles, "antagonist": "antagonist" in roles, "roles": "|".join(sorted(map(str, roles))),
            "verdict": own_verdict, "verdict_later": "|".join(sorted(x for x in later.get(b, set()) if x)) or "none", "account_person": any(c["borne_out"] == "pole_2" for c in g1), "denied_by_characters": any(c["poles"][0]["bearers"] or c["poles"][0]["acts"] for c in g1),
            "harms_other": bool(damage), "harms_verdicts": of(damage), "harms_maker": bool(on_maker), "harms_maker_verdicts": of(on_maker), "breaks_free": bool(breaks), "breaks_free_verdicts": of(breaks), "freed_by_others": bool(freed), "freed_verdicts": of(freed),
            "used_or_confined": bool(used), "used_verdicts": of(used), "used": any(a["act"] == "use" for a in used), "confined": any(a["act"] == "confine" for a in used),
            "victim_of_wrong": any(b in lst(c.get("victims")) for c in violations), "dignity_victim": any(b in lst(c.get("victims")) for c in violations if c["code"] == "MV-dignity"), "violator": any(b in lst(c.get("violator")) for c in violations),
            "fate_just": "|".join(sorted(fates.get(b, set()))) or "none", "maker_condemned": any(verdict.get(("participant", m)) == "condemned" for m in makers), "making_verdict": of([a for a, _ in how]),
            "instinctive_only": bool(own) and all(a.get("agency") in {"instinctive", "nonvolitional"} for a in own), "codes": "|".join(sorted(codes)) or "none", "codes_making_act": "|".join(sorted(own_codes)) or "none",
        }
        row |= {k: bool(v & codes) for k, v in WARN.items()} | {f"{k}_making": bool(v & own_codes) for k, v in WARN.items() if k in {"loss_neutral", "use_neutral"}}
        row["loss_facts"], row["use_facts"] = bool(damage or breaks), bool(used)
        rows.append(row)
    return rows


def main():
    works = pd.read_csv(PREVIOUS / "works_table.csv", dtype=str, keep_default_na=False)
    wanted = set(works.imdb_id)
    genres = {}
    with gzip.open(ROOT / "cache/imdb/title.basics.tsv.gz", "rt", encoding="utf-8") as handle:
        for line in handle:
            if line[: line.index("\t")] in wanted:
                cells = line.rstrip("\n").split("\t")
                genres[cells[0]] = "unknown" if cells[8] == "\\N" else cells[8].replace(",", "|")
    works["genres"] = works.imdb_id.map(genres).fillna("unknown")
    rows, decisions = [], read_decisions()
    for w in works.itertuples():
        rows += beings_of(w, ROOT / ("works/codings" if w.sample == "v1" else "runs/shared/codings") / w.imdb_id, decisions)
    beings = pd.DataFrame(rows)
    works.drop(columns="catalogue_themes").to_csv(OUT / "works.csv", index=False, lineterminator="\n")
    beings.to_csv(OUT / "beings.csv", index=False, lineterminator="\n")
    print(beings.groupby("sample").agg(beings=("being", "size"), works=("imdb_id", "nunique")).to_string())
    b = beings[beings["sample"] == "v1"]
    print(pd.crosstab(b.subject, b["mode"]).to_string(), pd.crosstab(b.subject, b.mind).to_string(), b.consent.value_counts().head(8).to_string(), sep="\n")
    print(b.verdict_later.value_counts().head(6).to_string(), (works.genres == "unknown").sum())


if __name__ == "__main__":
    main()
