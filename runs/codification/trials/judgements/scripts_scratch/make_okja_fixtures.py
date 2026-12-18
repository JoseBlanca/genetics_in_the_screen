"""Hand-made judgements for a real work, Okja (tt3967856), in both formats, with the values the
derivations should give worked out by hand (see EXPECTED in test_derive.py). Also a broken
copy to test that a bad file is reported and never stops the run."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "fixtures" / "okja"
for sub in ("A", "B"):
    (OUT / sub).mkdir(parents=True, exist_ok=True)

E = {"actions": [], "relations": [], "dossier": []}
DIG = {"code": "MV-dignity", "conflict": "the super pigs made, bred, sampled and slaughtered as meat"}
BEL = {"code": "MV-belonging", "conflict": "Okja taken from Mija"}
C1 = {"code": "MT-C1", "conflict": "the ALF sends Okja back to Mirando wired to film her mistreatment"}


def ev(*acts):
    return {"actions": list(acts), "relations": [], "dossier": []}


# (element, ref, value, source, entries, carried_value, reason, evidence, min_set, direction)
ROWS = [
    ("action", 1, "condemned", "carried", [DIG], "not_applicable", "none", E, "no", 1),
    ("action", 7, "condemned", "carried", [DIG], "not_applicable", "none", E, "no", 1),
    ("action", 14, "condemned", "carried", [DIG], "not_applicable", "none", E, "yes", 0),
    ("action", 3, "condemned", "carried", [DIG, BEL], "not_applicable", "none", E, "no", 0),
    ("action", 2, "condemned", "judged", [], "not_applicable", "the front hides a meat business", ev(2), "yes", 1),
    ("action", 12, "unmarked", "judged", [], "not_applicable", "a boardroom ousting", ev(11, 12), "yes", 0),
    ("action", 13, "condemned", "judged", [], "not_applicable", "the arrests protect the programme", ev(13), "yes", 1),
    ("action", 16, "contested", "judged", [], "not_applicable", "Okja saved as a business deal", ev(16), "yes", 0),
    ("action", 6, "contested", "carried", [C1], "not_applicable", "none", E, "no", 0),
    ("action", 11, "contested", "carried", [C1], "not_applicable", "none", E, "no", -1),
    ("action", 10, "endorsed", "judged", [], "not_applicable", "Mija calms Okja", ev(10), "no", 0),
    ("participant", "MI", "endorsed", "overridden", [C1], "contested", "the work is wholly on her side", ev(10, 15), "yes", None),
    ("participant", "OK", "endorsed", "judged", [], "not_applicable", "the film's heart", ev(10, 17), "yes", None),
    ("participant", "LU", "condemned", "carried", [DIG], "not_applicable", "none", E, "yes", 1),
    ("participant", "NA", "condemned", "carried", [DIG], "not_applicable", "none", E, "yes", None),
    ("participant", "MC", "condemned", "carried", [DIG, BEL], "not_applicable", "none", E, "yes", 1),
    ("participant", "PR", "condemned", "judged", [], "not_applicable", "the programme is the film's target", ev(1, 7, 14), "no", 1),
]

FATES = [{"participant": "LU", "unit": "not_applicable", "ending_action": 12, "fate_earned": "yes",
          "fate_just": "yes", "entries": [DIG], "evidence": ev(11, 12)}]
IO = {"value": "negative", "reason": "the engineering leads to abuse and slaughter"}
READ = [{"unit": "not_applicable", "value": "negative", "reason": "a satire of the meat industry's genetic engineering"}]


def sA(d):
    return "not_applicable" if d is None else {1: "+1", -1: "-1", 0: "0"}[d]


A = {"imdb_id": "tt3967856", "units": [], "judgements": [], "fates": FATES,
     "scientists": [
         {"participant": "JW", "unit": "not_applicable", "weighs_people_first": "no", "repents_after": "none", "evidence": E},
         {"participant": "LS", "unit": "not_applicable", "weighs_people_first": "no", "repents_after": 16, "evidence": ev(16)}],
     "aims": [{"practitioner": "MC", "unit": "not_applicable", "main_aim": "commercial", "reason": "meat for profit"}],
     "intervention_outcome": IO, "analyst_reading": READ, "doubts": []}
for el, ref, v, src, ent, cv, rs, e, ms, d in ROWS:
    A["judgements"].append({"element": el, "ref": ref, "unit": "not_applicable", "minimum_set": ms, "value": v,
                            "source": src, "entries": ent, "carried_value": cv, "reason": rs, "evidence": e,
                            "direction": sA(d), "direction_reason": "none" if d is None else "hand-made",
                            "changes": []})

B = {"imdb_id": "tt3967856", "analyst": "hand", "units": [], "judgements": [], "directions": [], "fates": FATES,
     "changes": [],
     "scientists": [
         {"participant": "JW", "unit": "not_applicable", "weighs_people_first": "not_applicable", "turn_after": "none", "evidence": E},
         {"participant": "LS", "unit": "not_applicable", "weighs_people_first": "no", "turn_after": 16, "evidence": ev(16)},
         # decision 24: practitioners are those the analyst records
         {"participant": "MC", "unit": "not_applicable", "weighs_people_first": "no", "turn_after": "none", "evidence": E},
         {"participant": "LU", "unit": "not_applicable", "weighs_people_first": "no", "turn_after": "none", "evidence": E}],
     "intervention_outcome": IO, "analyst_reading": READ, "doubts": [], "proposals": []}
for el, ref, v, src, ent, cv, rs, e, ms, d in ROWS:
    B["judgements"].append({"element": el, "ref": ref, "unit": "not_applicable", "value": v, "source": src,
                            "entries": ent, "carried_value": cv, "clash": "no", "minimum_set": ms, "reason": rs,
                            "evidence": e})
    if d is not None:
        B["directions"].append({"element": el, "ref": ref, "unit": "not_applicable", "direction": d, "reason": "hand-made"})

for sub, obj in (("A", A), ("B", B)):
    with open(OUT / sub / "tt3967856.judgements.json", "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    # a broken file of a real work (refs that do not exist, a null, a wrong carried value)
    bad = json.loads(json.dumps(obj))
    bad["imdb_id"] = "tt3847626"
    bad["judgements"] = [dict(obj["judgements"][0], ref=99), dict(obj["judgements"][1], value="endorsed")]
    bad["doubts"] = [None]
    with open(OUT / sub / "tt3847626.judgements.json", "w", encoding="utf-8") as fh:
        json.dump(bad, fh, indent=1)
    # not JSON at all, and a work not in works.json
    (OUT / sub / "tt0000001.judgements.json").write_text("{not json", encoding="utf-8")
    (OUT / sub / "tt0000002.judgements.json").write_text(json.dumps({"imdb_id": "tt0000002"}), encoding="utf-8")
print("written")
