"""Build the Jurassic Park fixtures (facts of 2_facts.md §7, entries of the formats' examples,
judgements: the verbatim format examples and full versions per 3_judgements.md §16 / sheet A
appendix §C). Writes into scripts_scratch/fixtures/jp/."""

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
JUDG = HERE.parent
OUT = HERE / "fixtures" / "jp"
OUT.mkdir(parents=True, exist_ok=True)
SHEETS = JUDG.parents[3] / "docs" / "agent_docs" / "sheets"


def part(pid, name, kind, expertise, affiliation, role, origin="natural", collectivity="single"):
    return {"id": pid, "name": name, "kind": kind, "origin": origin, "collectivity": collectivity,
            "expertise": expertise, "affiliation": affiliation, "narrative_role": role, "changes": []}


def act(order, agents, a, patients, purpose, motive, technique=("not_applicable",), trait=("none",),
        instigator=("none",), caused_by=(), by_heredity="no", stance="not_applicable"):
    return {"order": order, "caused_by": list(caused_by), "backstory": "no", "agents": list(agents),
            "act": a, "stance": stance, "technique": list(technique), "trait": list(trait),
            "by_heredity": by_heredity, "patients": patients, "purpose": list(purpose),
            "motive": list(motive), "instigator": list(instigator)}


def pat(pid, role, *valences):
    return {"id": pid, "role": role, "outcomes": [{"domain": "life", "valence": v} for v in valences]}


facts = {
    "imdb_id": "tt0107290", "title": "Jurassic Park (fixture)",
    "participants": [
        part("HA", "Hammond", ["human"], ["authority"], "corporation", "protagonist"),
        part("WU", "Wu", ["human"], ["scientist"], "corporation", "supporting"),
        part("IG", "InGen", ["human"], ["authority"], "corporation", "supporting", collectivity="organisation"),
        part("DN", "dinosaurs", ["animal"], ["not_applicable"], "not_applicable", "supporting", origin="cloned"),
        part("MA", "Malcolm", ["human"], ["scientist"], "academia", "supporting"),
        part("NE", "Nedry", ["human"], ["lay"], "corporation", "antagonist"),
        part("BS", "Biosyn", ["human"], ["authority"], "corporation", "minor", collectivity="organisation"),
        part("VI", "visitors and staff", ["human"], ["lay"], "not_applicable", "minor", collectivity="group"),
        part("EM", "embryos", ["animal"], ["not_applicable"], "not_applicable", "not_applicable", origin="cloned"),
        part("PK", "the park", ["thing"], ["not_applicable"], "not_applicable", "not_applicable"),
        {"id": "ID", "name": "life cannot be contained", "abstract": "idea", "claim": "natural_order",
         "polarity": "asserts", "borne_out": "yes"},
    ],
    "actions": [
        act(1, ["WU"], "create", [{"id": "DN", "role": "product", "outcomes": [{"domain": "reproduction", "valence": "benefit"}]}],
            ["spectacle", "contain"], ["orders"], technique=["cloning", "engineering"],
            trait=["whole_genome", "sex", "fertility"], instigator=["IG"]),
        act(2, ["IG"], "confine", [{"id": "DN", "role": "affected", "outcomes": [{"domain": "liberty", "valence": "harm"}]}],
            ["spectacle"], ["wealth"], caused_by=[1]),
        act(3, ["MA"], "argue", [{"id": "HA", "role": "addressee", "outcomes": []}, {"id": "ID", "role": "topic", "outcomes": []}],
            ["protect"], ["obligation"], stance="for"),
        act(4, ["NE"], "use", [{"id": "EM", "role": "affected", "outcomes": []}], ["acquire"], ["wealth"], instigator=["BS"]),
        act(5, ["NE"], "free", [{"id": "DN", "role": "affected", "outcomes": [{"domain": "liberty", "valence": "benefit"}]},
                                pat("VI", "affected", "harm")], ["evade"], ["wealth"], caused_by=[4]),
        act(6, ["DN"], "damage", [pat("NE", "affected", "harm"), pat("VI", "affected", "harm")], ["not_applicable"], ["drive"], caused_by=[5]),
        act(7, ["HA"], "halt", [{"id": "PK", "role": "affected", "outcomes": []}], ["protect"], ["obligation"], caused_by=[6]),
    ],
    "relations": [{"a": "HA", "relation": "member_of", "b": "IG"}, {"a": "WU", "relation": "member_of", "b": "IG"}],
    "context": {}, "coding_basis": "complete",
}

conflicts = {
    "imdb_id": "tt0107290",
    "entries": [
        {"code": "MT-A1", "conflict": "the park's making", "unit": "not_applicable", "centrality": "central",
         "poles": [
             {"value": "received_order", "whose": "nature", "at_stake": "life left extinct", "bearers": ["MA", "HA"], "acts": [3, 7]},
             {"value": "possession+esteem", "whose": "self", "at_stake": "the park and its fame", "bearers": ["HA", "IG", "WU"], "acts": [1, 2]}],
         "violator": [], "victims": [], "acts": [], "answer": "pole_1", "borne_out": "not_applicable", "mode": "opposition",
         "evidence": {"actions": [1, 2, 3, 7], "dossier": []},
         "other": {"framing_disputed": "no", "cited": {"pole_1": ["ID"], "pole_2": []}, "remainder": "no"}},
        {"code": "MV-possession", "conflict": "Nedry's theft", "unit": "not_applicable", "centrality": "secondary",
         "poles": [], "violator": ["NE"], "victims": ["IG"], "acts": [4], "answer": "not_applicable",
         "borne_out": "not_applicable", "mode": "not_applicable", "evidence": {"actions": [4], "dossier": []},
         "other": {"framing_disputed": "no", "cited": {"violation": []}, "claimed_good": "none", "vice": "theft",
                   "by_omission": "no", "torn": "no", "outcome": "defeated", "outcomes": {}}},
    ],
    "doubts": [],
}

EMPTY = {"actions": [], "relations": [], "dossier": []}
MT = [{"code": "MT-A1", "conflict": "the park's making"}]
MV = [{"code": "MV-possession", "conflict": "Nedry's theft"}]


def jA(el, ref, value, source, entries, direction, mset="no", carried="not_applicable", reason="none", ev=None):
    return {"element": el, "ref": ref, "unit": "not_applicable", "minimum_set": mset, "value": value,
            "source": source, "entries": entries, "carried_value": carried, "reason": reason,
            "evidence": ev or EMPTY, "direction": direction,
            "direction_reason": "none" if direction == "not_applicable" else "as in sheet A appendix §C",
            "changes": []}


full_A = {
    "imdb_id": "tt0107290", "units": [],
    "judgements": [
        jA("action", 3, "endorsed", "carried", MT, "-1"),
        jA("action", 7, "endorsed", "carried", MT, "-1"),
        jA("participant", "MA", "endorsed", "carried", MT, "not_applicable"),
        jA("participant", "ID", "endorsed", "carried", MT, "-1"),
        jA("participant", "HA", "contested", "carried", MT, "+1", mset="yes"),
        jA("participant", "WU", "contested", "carried", MT, "+1"),
        jA("participant", "IG", "contested", "carried", MT, "+1"),
        jA("action", 2, "contested", "carried", MT, "+1"),
        jA("action", 1, "condemned", "overridden", MT, "+1", carried="contested",
           reason="it brings the deaths (acts 5-6), for spectacle and profit, against the warning of act 3",
           ev={"actions": [1, 3, 5, 6], "relations": [], "dossier": []}),
        jA("action", 4, "condemned", "carried", MV, "0"),
        jA("participant", "NE", "condemned", "carried", MV, "not_applicable", mset="yes"),
        jA("action", 5, "condemned", "judged", [], "0", mset="yes", reason="frees the dinosaurs to escape; visitors die",
           ev={"actions": [5], "relations": [], "dossier": []}),
        jA("action", 6, "unmarked", "judged", [], "0", mset="yes", reason="an instinctive attack",
           ev={"actions": [5, 6], "relations": [], "dossier": []}),
        jA("participant", "DN", "unmarked", "judged", [], "not_applicable", reason="products",
           ev={"actions": [6], "relations": [], "dossier": []}),
    ],
    "fates": [
        {"participant": "NE", "unit": "not_applicable", "ending_action": 6, "fate_earned": "yes", "fate_just": "yes",
         "entries": MV, "evidence": {"actions": [4, 5, 6], "relations": [], "dossier": []}},
        {"participant": "VI", "unit": "not_applicable", "ending_action": 6, "fate_earned": "no", "fate_just": "no",
         "entries": [], "evidence": {"actions": [5, 6], "relations": [], "dossier": []}},
    ],
    "scientists": [
        {"participant": "WU", "unit": "not_applicable", "weighs_people_first": "no", "repents_after": "none", "evidence": EMPTY},
        {"participant": "MA", "unit": "not_applicable", "weighs_people_first": "no", "repents_after": "none", "evidence": EMPTY},
    ],
    "aims": [],
    "intervention_outcome": {"value": "negative", "reason": "the cloning leads to the deaths"},
    "analyst_reading": [{"unit": "not_applicable", "value": "negative", "reason": "the film's lesson is Malcolm's warning"}],
    "doubts": [],
}


def jB(el, ref, value, source, entries, mset="no", carried="not_applicable", reason="none", ev=None, clash="no"):
    return {"element": el, "ref": ref, "unit": "not_applicable", "value": value, "source": source,
            "entries": entries, "carried_value": carried, "clash": clash, "minimum_set": mset,
            "reason": reason, "evidence": ev or EMPTY}


def dB(el, ref, d):
    return {"element": el, "ref": ref, "unit": "not_applicable", "direction": d, "reason": "as in 3_judgements §16"}


full_B = {
    "imdb_id": "tt0107290", "analyst": "fixture", "units": [],
    "judgements": [
        jB("action", 7, "endorsed", "carried", MT),
        jB("action", 3, "endorsed", "carried", MT),
        jB("participant", "MA", "endorsed", "carried", MT),
        jB("participant", "ID", "endorsed", "carried", MT),
        jB("participant", "HA", "contested", "carried", MT, mset="yes"),
        jB("participant", "WU", "contested", "carried", MT),
        jB("participant", "IG", "contested", "carried", MT),
        jB("action", 2, "contested", "carried", MT),
        jB("action", 1, "condemned", "overridden", MT, carried="contested",
           reason="the work condemns the act itself: it brings the deaths (5-6)",
           ev={"actions": [1, 3, 5, 6], "relations": [], "dossier": []}),
        jB("action", 4, "condemned", "carried", MV),
        jB("participant", "NE", "condemned", "carried", MV, mset="yes"),
        jB("action", 5, "condemned", "judged", [], mset="yes", reason="frees them to escape",
           ev={"actions": [5], "relations": [], "dossier": []}),
        jB("action", 6, "unmarked", "judged", [], mset="yes", reason="an instinctive attack",
           ev={"actions": [5, 6], "relations": [], "dossier": []}),
        jB("participant", "DN", "unmarked", "judged", [], reason="products", ev={"actions": [6], "relations": [], "dossier": []}),
    ],
    "directions": [dB("action", 1, 1), dB("action", 2, 1), dB("action", 3, -1), dB("action", 4, 0),
                   dB("action", 5, 0), dB("action", 6, 0), dB("action", 7, -1), dB("participant", "ID", -1),
                   dB("participant", "WU", 1), dB("participant", "IG", 1), dB("participant", "HA", 1)],
    "fates": full_A["fates"],
    "changes": [],
    "scientists": [
        {"participant": "WU", "unit": "not_applicable", "weighs_people_first": "no", "turn_after": "none",
         "evidence": {"actions": [1], "relations": [], "dossier": []}},
        {"participant": "MA", "unit": "not_applicable", "weighs_people_first": "not_applicable", "turn_after": "none",
         "evidence": {"actions": [3], "relations": [], "dossier": []}},
        # decision 24: practitioners are those the analyst records (InGen orders the cloning)
        {"participant": "IG", "unit": "not_applicable", "weighs_people_first": "not_shown", "turn_after": "none",
         "evidence": {"actions": [1], "relations": [], "dossier": []}},
    ],
    "intervention_outcome": {"value": "negative", "reason": "the cloning leads to the deaths"},
    "analyst_reading": [{"unit": "not_applicable", "value": "negative", "reason": "the film's lesson is Malcolm's warning"}],
    "doubts": [], "proposals": [],
}


def example_json(md):
    text = md.read_text(encoding="utf-8")
    blocks = re.findall(r"```json\n(.*?)```", text, flags=re.S)
    return json.loads(blocks[-1])


def dump(name, obj):
    with open(OUT / name, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


dump("facts.json", facts)
dump("conflicts.json", conflicts)
dump("full_A.judgements.json", full_A)
dump("full_B.judgements.json", full_B)
dump("example_A.judgements.json", example_json(SHEETS / "A" / "judgements_format.md"))
dump("example_B.judgements.json", example_json(SHEETS / "B" / "judgements_format.md"))
print("written", sorted(p.name for p in OUT.iterdir()))
