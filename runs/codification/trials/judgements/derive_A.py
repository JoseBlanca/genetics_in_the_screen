"""Validate sheet A judgements and write the script-derived values (sheets/A/judgements_format.md).

Usage: uv run derive_A.py <coder_folder> [--scope scope_groups.json] [--no-write]

For each `<id>.judgements.json` in the folder: run the format's checks (errors and warnings are
reported per file; a bad file never stops the run), then write `<id>.derived.json` next to it
(D1-D13) and `derive_report_A.json` with every file's errors and warnings.

Format A gives no JSON shape for the derived file; the keys below follow its §2 and §4 lists:
contributions, working (deciding tier), science_valence, overall_portrayal, what_makes_us,
identity_stance, scientist_ethics, practitioners (central only, D9), other_practitioners,
nature_nurture, confidence, by_unit (series), for_curator.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, next(str(p / "code/codification") for p in Path(__file__).resolve().parents if (p / "code/codification").is_dir()))
import derive_common as C  # noqa: E402

NA = C.NA
TOP_KEYS = ("imdb_id", "units", "judgements", "fates", "scientists", "aims", "intervention_outcome",
            "analyst_reading", "portrayal", "doubts")
J_KEYS = ("element", "ref", "unit", "minimum_set", "value", "source", "entries", "carried_value",
          "reason", "evidence", "direction", "direction_reason", "changes")
DIRECTIONS = {"+1": 1, "-1": -1, "0": 0}


def parse_direction(rep, where, d):
    if d in DIRECTIONS:
        return DIRECTIONS[d]
    if d == NA:
        return None
    if d in (1, -1, 0) and not isinstance(d, bool):
        rep.err(f"{where}: direction {d!r} must be a string (\"+1\", \"-1\", \"0\")")
        return d
    rep.err(f"{where}: direction {d!r} not in [\"+1\", \"-1\", \"0\", \"not_applicable\"]")
    return None


def validate(data, imdb_id, facts, conflicts):
    rep = C.Report()
    C.check_top(rep, data, imdb_id, TOP_KEYS)
    units, kinds = C.check_units(rep, data, facts)
    judged = []
    seen = set()
    pract_by_unit = {u: C.practitioner_acts(facts, u) for u in units}
    for i, j in enumerate(data.get("judgements", []) if isinstance(data.get("judgements"), list) else []):
        where = f"judgements[{i}]"
        if not isinstance(j, dict):
            rep.err(f"{where}: not an object")
            continue
        for k in J_KEYS:
            if k not in j:
                rep.err(f"{where}: missing key {k!r}")
        el = j.get("element")
        C.check_enum(rep, f"{where}.element", el, C.ELEMENTS)
        if el not in C.ELEMENTS:
            continue
        ref = C.norm_ref(el, j.get("ref"))
        unit = j.get("unit", NA)
        where = f"judgements[{i}] ({C.ref_label(el, ref, unit)})"
        if el == "action" and not isinstance(j.get("ref"), int):
            rep.err(f"{where}: action ref must be an integer")
        C.check_ref_exists(rep, where, el, ref, facts)
        if unit not in units:
            rep.err(f"{where}: unit {unit!r} not a unit of the file")
        C.check_enum(rep, f"{where}.minimum_set", j.get("minimum_set"), C.YES_NO)
        C.check_enum(rep, f"{where}.value", j.get("value"), C.JUDGEMENT_VALUES)
        C.check_enum(rep, f"{where}.source", j.get("source"), C.SOURCES)
        src = j.get("source")
        if src == "overridden":
            C.check_enum(rep, f"{where}.carried_value", j.get("carried_value"), C.JUDGEMENT_VALUES)
        elif j.get("carried_value", NA) != NA:
            rep.err(f"{where}: carried_value must be not_applicable unless overridden")
        clash = src == "judged" and bool(j.get("entries"))
        if (src == "overridden" or clash) and j.get("reason") in (None, "", "none"):
            rep.err(f"{where}: a reason is required ({'overridden' if src == 'overridden' else 'clash'})")
        if clash and len(j.get("entries", [])) < 2:
            rep.warn(f"{where}: judged with entries (a clash) but fewer than two entries named")
        ev = C.check_evidence(rep, where, j.get("evidence", {}), facts)
        cites = list(C.as_list(ev.get("actions"))) + list(C.as_list(ev.get("relations")))
        if src == "carried" and (cites or C.as_list(ev.get("dossier"))):
            rep.warn(f"{where}: carried, so its evidence should be all []")
        if src in ("overridden", "judged") and not cites:
            rep.err(f"{where}: {src} must cite at least one action or relation")
        if (el, ref, unit) in seen:
            rep.warn(f"{where}: the element appears twice in one unit (first kept)")
            continue
        seen.add((el, ref, unit))
        C.check_carry(rep, where, {**j, "element": el, "ref": ref, "unit": unit}, conflicts, facts, "A", strict=False)
        d = parse_direction(rep, where, j.get("direction"))
        practitioner = el == "participant" and ref in pract_by_unit.get(unit, {})
        abstract = el == "participant" and facts.is_abstract(ref)
        if el == "relation" and d is not None:
            rep.err(f"{where}: relations take direction not_applicable")
        if (el == "action" or abstract) and d is None and j.get("direction") == NA:
            rep.err(f"{where}: actions and abstract participants need a direction")
        if practitioner and not abstract and j.get("direction") == NA:
            rep.warn(f"{where}: a practitioner (agent or instigator of a genetic act) with direction not_applicable")
        if d is not None and j.get("direction_reason") in (None, "", "none"):
            rep.warn(f"{where}: direction without direction_reason")
        if el == "participant":
            C.check_changes(rep, where, j.get("changes", []), facts)
        elif j.get("changes"):
            rep.err(f"{where}: changes only for participants")
        judged.append({"element": el, "ref": ref, "unit": unit, "value": j.get("value"), "source": src,
                       "direction": d, "minimum_set": j.get("minimum_set"), "entries": j.get("entries", []),
                       "reason": j.get("reason", "none")})
    keys = {(j["element"], j["ref"], j["unit"]) for j in judged}
    C.check_minimum_set(rep, keys, facts, units, strict=True)
    for u in units:
        parts, acts = facts.minimum_set(u)
        mset = {("participant", p, u) for p in parts} | {("action", a, u) for a in acts}
        for j in judged:
            if (j["element"], j["ref"], j["unit"]) in mset and j["minimum_set"] != "yes":
                rep.warn(f"{C.ref_label(j['element'], j['ref'], j['unit'])}: in the minimum set but minimum_set is {j['minimum_set']!r}")
    C.check_fates(rep, data, facts, conflicts, units)
    sci = C.check_scientists(rep, data, facts, units, key="repents_after")
    aims = {}
    for i, a in enumerate(data.get("aims", []) if isinstance(data.get("aims"), list) else []):
        where = f"aims[{i}]"
        if not isinstance(a, dict):
            rep.err(f"{where}: not an object")
            continue
        C.check_ref_exists(rep, where, "participant", a.get("practitioner"), facts)
        C.check_enum(rep, f"{where}.main_aim", a.get("main_aim"), C.CLASSES + ("both",))
        aims[(a.get("practitioner"), a.get("unit", NA))] = a.get("main_aim")
    readings = C.check_readings(rep, data, units)
    return rep, units, kinds, judged, sci, aims, readings


def practitioners_A(facts, entries, judged, unit, aims, flags):
    jvals = {(j["element"], j["ref"], j["unit"]): j["value"] for j in judged}
    mset = {j["ref"] for j in judged if j["element"] == "action" and j["unit"] == unit and j["minimum_set"] == "yes"}
    cacts = C.central_acts(entries)
    out, others = [], []
    for pid, d in C.practitioner_acts(facts, unit).items():
        gen = {a["order"]: a for a in d["agent"] + d["instigator"]}
        cited = [o for o in gen if o in cacts]
        central = bool(cited) or any(o in mset for o in gen)
        if not central:
            others.append(pid)
            continue
        agent_acts = {a["act"] for a in d["agent"]}
        creator = bool(agent_acts & {"create", "modify"})
        deployer = bool(agent_acts & {"use", "free", "damage", "care"})
        if creator and deployer:
            role = "creator_and_deployer"
        elif creator:
            role = "creator"
        elif deployer:
            role = "deployer"
        elif not d["agent"] and d["instigator"]:
            role = "sponsor"
        else:
            role = "flagged"
            flags.append(f"practitioner {pid} [{unit}]: role: agent only of genetic acts {sorted(agent_acts)}, which D9 does not map")
        aff = facts.affiliation(pid)
        classes = set()
        for a in gen.values():
            classes |= C.act_classes(a, aff)
        main = aims.get((pid, unit))
        if not classes:
            purpose, valence = ["not_stated"], NA
        elif len(classes) == 1 or (main and main != "both"):
            if len(classes) == 1:
                c = next(iter(classes))
                if main and main != c:
                    flags.append(f"practitioner {pid} [{unit}]: main_aim {main!r} recorded but its acts give one class {c!r}; class used")
            else:
                c = main
                if c not in classes:
                    flags.append(f"practitioner {pid} [{unit}]: main_aim {main!r} not among its classes {sorted(classes)}; main_aim used")
            purpose = [c]
            if c in C.BY_JUDGEMENT:
                valence, why = C.acts_judgement(list(gen.values()), jvals, unit)
                if why:
                    flags.append(f"practitioner {pid} [{unit}]: purpose_valence for {c}: its genetic acts {why} (D9)")
            else:
                valence = C.CLASS_VALENCE[c]
        elif main == "both":
            purpose, valence = sorted(classes), "mixed"
        else:
            purpose, valence = sorted(classes), "flagged"
            flags.append(f"practitioner {pid} [{unit}]: several classes {sorted(classes)} and no main_aim (D9)")
        jv = jvals.get(("participant", pid, unit))
        if jv is None:
            framing = "flagged"
            flags.append(f"practitioner {pid} [{unit}]: central practitioner not judged (D9 framing)")
        else:
            framing = C.FRAMING[jv]
        rationale = [f"{e.get('code')}: {e.get('conflict')}" for o in cited for e in cacts[o]]
        rationale = sorted(set(rationale)) + [f"action {o}" for o in sorted(gen)]
        if jv is not None:
            rationale.append(f"participant {pid}")
        out.append({"participant": pid, "unit": unit, "role": role, "research_purpose": purpose,
                    "purpose_valence": valence, "framing": framing,
                    "affiliation": C.map_affiliation(aff), "rationale": rationale})
    if len(out) > 5:
        flags.append(f"unit {unit}: more than five central practitioners ({len(out)}) (D9)")
    return out, sorted(others)


def derive_unit(unit, facts, conflicts, judged, sci, aims, flags):
    entries = conflicts.of_unit(unit)
    uj = [j for j in judged if j["unit"] == unit]
    value, working, contributions, _ = C.portrayal(uj, facts)
    wmu, f = C.what_makes_us(entries, flag_none_central=True)
    if f:
        flags.append(f"[{unit}] {f}")
    ids, fl = C.identity_stance(entries, "A")
    flags.extend(f"[{unit}] {x}" for x in fl)
    ethics = []
    for row in sci:
        if row.get("unit", NA) != unit:
            continue
        v, ch, fl = C.scientist_ethics(row, entries, "A", "repents_after", set(C.practitioner_acts(facts, unit)))
        flags.extend(f"[{unit}] {x}" for x in fl)
        ethics.append({"participant": row.get("participant"), "unit": unit, "value": v, "changes": ch})
    pract, others = practitioners_A(facts, entries, judged, unit, aims, flags)
    return {"contributions": contributions, "working": working, "science_valence": value,
            "overall_portrayal": value, "what_makes_us": wmu, "identity_stance": ids,
            "scientist_ethics": ethics, "practitioners": pract, "other_practitioners": others}


def nature_nurture(wmu, groups, flags):
    if groups is None:
        flags.append("nature_nurture: scope groups not supplied (--scope); the title's groups decide D11")
        return "flagged"
    if "nature_nurture" not in groups:
        return NA
    if wmu == "flagged":
        return "flagged"
    return C.NATURE_NURTURE.get(wmu, "flagged")


def derive(data, imdb_id, facts, conflicts, groups=None):
    rep, units, kinds, judged, sci, aims, readings = validate(data, imdb_id, facts, conflicts)
    flags = []
    per_unit = {u: derive_unit(u, facts, conflicts, judged, sci, aims, flags) for u in units}
    overrides = [{"element": j["element"], "ref": j["ref"], "unit": j["unit"]} for j in judged if j["source"] == "overridden"]
    clashes = [{"element": j["element"], "ref": j["ref"], "unit": j["unit"]} for j in judged
               if j["source"] == "judged" and j["entries"]]
    confidence = C.CONFIDENCE.get(facts.coding_basis, "flagged")
    if confidence == "flagged":
        flags.append(f"confidence: coding_basis {facts.coding_basis!r} not mapped (D12)")
    if units == [NA]:
        top = per_unit[NA]
        by_unit = []
        portrayal = top["overall_portrayal"]
        differs = [NA] if readings.get(NA) and readings.get(NA) != portrayal else []
    else:
        portrayal = C.pool_units({u: per_unit[u]["overall_portrayal"] for u in units}, kinds, flags)
        flags.append("series: pooling of the stances and practitioners across units is not stated (D5); see by_unit")
        top = {"contributions": [], "working": {"tier": "none", "pos": 0, "neg": 0, "elements": []},
               "what_makes_us": "flagged", "identity_stance": "flagged",
               "scientist_ethics": [], "practitioners": [], "other_practitioners": []}
        by_unit = []
        differs = []
        for u in units:
            r = per_unit[u]
            row = {"unit": u, "kind": kinds.get(u, "not_stated"), **r, "analyst_reading": readings.get(u, "not_stated")}
            by_unit.append(row)
            if readings.get(u) and readings.get(u) != r["overall_portrayal"]:
                differs.append(u)
        if readings.get(NA) and readings.get(NA) != portrayal:
            differs.append(NA)
    # The portrayal is the coder's judgement (curator, 2026-12-16); the tier count is a check.
    count_check = portrayal
    if readings.get(NA):
        portrayal = readings[NA]
    else:
        flags.append("portrayal: no whole-entry judgement recorded; the count is used")
    for row in by_unit:
        row["count_check"] = row.get("overall_portrayal")
        if readings.get(row["unit"]):
            row["overall_portrayal"] = row["science_valence"] = readings[row["unit"]]
    derived = {
        "imdb_id": imdb_id,
        "count_check": count_check,
        "contributions": top["contributions"],
        "working": top["working"],
        "science_valence": portrayal,
        "overall_portrayal": portrayal,
        "what_makes_us": top["what_makes_us"],
        "identity_stance": top["identity_stance"],
        "scientist_ethics": top["scientist_ethics"],
        "practitioners": top["practitioners"],
        "other_practitioners": top["other_practitioners"],
        "nature_nurture": nature_nurture(top["what_makes_us"], groups, flags),
        "confidence": confidence,
        "by_unit": by_unit,
        "for_curator": {"overrides": overrides, "clashes": clashes, "reading_differs": differs,
                        "flagged": flags},
    }
    return derived, rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder")
    ap.add_argument("--scope", default=None, help="JSON {imdb_id: [scope groups]} for D11")
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args(argv)
    results = C.run_folder(args.folder, derive, "A", args.scope, write=not args.no_write)
    C.print_results(results, args.folder)


if __name__ == "__main__":
    main()
