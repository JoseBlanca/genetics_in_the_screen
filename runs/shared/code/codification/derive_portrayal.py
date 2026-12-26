"""Validate sheet B judgements and write the script-derived values (sheets/B/judgements_format.md).

Usage: uv run derive_B.py <coder_folder> [--scope scope_groups.json] [--no-write]

For each `<id>.judgements.json` in the folder: run the format's checks (§2, "Checks"; errors and
warnings per file; a bad file never stops the run), then write `<id>.derived.json` next to it in
the shape of format §3 (D1-D21; each field that drives the story in `by_field`, genetics also at the
top), and `derive_report_B.json` with every file's errors and
warnings. One addition to the shape: `for_curator.flags`, the lines D10 asks for ("more than 5 → a
line in for_curator") and every case the sources leave open (value `flagged`).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import derive_common as C  # noqa: E402
from story_fields import Field  # noqa: E402

NA = C.NA
TOP_KEYS = ("imdb_id", "analyst", "units", "judgements", "directions", "fates", "changes", "scientists",
            "intervention_outcome", "portrayal", "doubts", "proposals")
J_KEYS = ("element", "ref", "unit", "value", "source", "entries", "carried_value", "clash", "minimum_set",
          "reason", "evidence")


EMPTY_WORKING = {"tier": "none", "pos": 0, "neg": 0, "elements": []}


def parse_direction(rep, where, d):
    if isinstance(d, bool):
        rep.err(f"{where}: direction {d!r} not in [1, 0, -1]")
        return None
    if d in (1, 0, -1):
        return d
    if d in ("+1", "1", "-1", "0"):
        rep.err(f"{where}: direction {d!r} must be an integer")
        return int(d)
    rep.err(f"{where}: direction {d!r} not in [1, 0, -1]")
    return None


def validate(data, imdb_id, facts, conflicts):
    rep = C.Report()
    C.check_top(rep, data, imdb_id, TOP_KEYS)
    units, kinds = C.check_units(rep, data, facts)
    pract_by_unit = {(u, f): C.practitioner_acts(facts, u, f) for u in units for f in facts.driving_fields(u)}
    judged, seen = [], set()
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
        C.check_enum(rep, f"{where}.value", j.get("value"), C.JUDGEMENT_VALUES)
        C.check_enum(rep, f"{where}.source", j.get("source"), C.SOURCES)
        C.check_enum(rep, f"{where}.clash", j.get("clash"), C.YES_NO)
        C.check_enum(rep, f"{where}.minimum_set", j.get("minimum_set"), C.YES_NO)
        src, clash = j.get("source"), j.get("clash") == "yes"
        if src == "overridden":
            C.check_enum(rep, f"{where}.carried_value", j.get("carried_value"), C.JUDGEMENT_VALUES)
        elif j.get("carried_value", NA) != NA:
            rep.err(f"{where}: carried_value must be not_applicable unless overridden")
        if clash and src != "judged":
            rep.err(f"{where}: clash yes requires source judged")
        if clash and len(j.get("entries", [])) < 2:
            rep.err(f"{where}: clash yes needs the clashing entries (at least two)")
        if src == "judged" and not clash and j.get("entries"):
            rep.err(f"{where}: judged without a clash must have entries []")
        if (src == "overridden" or clash) and j.get("reason") in (None, "", "none"):
            rep.err(f"{where}: a reason is required ({'overridden' if src == 'overridden' else 'clash'})")
        ev = C.check_evidence(rep, where, j.get("evidence", {}), facts)
        empty = not (C.as_list(ev.get("actions")) or C.as_list(ev.get("relations")) or C.as_list(ev.get("dossier")))
        if empty and src != "carried":
            rep.err(f"{where}: evidence may be all [] only when carried")
        if (el, ref, unit) in seen:
            rep.err(f"{where}: the element appears twice in one unit (first kept)")
            continue
        seen.add((el, ref, unit))
        C.check_carry(rep, where, {**j, "element": el, "ref": ref, "unit": unit}, conflicts, facts, "B", strict=True)
        if clash:
            named = [conflicts.find(e) for e in j.get("entries", [])]
            vals = {C.carried_value(e, el, ref, "B") for e in named if e is not None} - {None}
            if len(vals) < 2 and "no_rule" not in vals:
                rep.warn(f"{where}: clash yes, but the named entries carry {sorted(vals) or 'nothing'} by the table")
        judged.append({"element": el, "ref": ref, "unit": unit, "value": j.get("value"), "source": src,
                       "clash": j.get("clash"), "minimum_set": j.get("minimum_set"),
                       "entries": j.get("entries", []), "directions": {}})
    jindex = {(j["element"], j["ref"], j["unit"]): j for j in judged}
    dseen = set()
    for i, d in enumerate(data.get("directions", []) if isinstance(data.get("directions"), list) else []):
        where = f"directions[{i}]"
        if not isinstance(d, dict):
            rep.err(f"{where}: not an object")
            continue
        el = d.get("element")
        if el not in ("action", "participant"):
            rep.err(f"{where}: element {el!r} must be action or participant (none for relations)")
            continue
        ref = C.norm_ref(el, d.get("ref"))
        unit = d.get("unit", NA)
        where = f"directions[{i}] ({C.ref_label(el, ref, unit)})"
        C.check_ref_exists(rep, where, el, ref, facts)
        v = parse_direction(rep, where, d.get("direction"))
        if d.get("reason") in (None, "", "none"):
            rep.warn(f"{where}: no reason")
        key, field = (el, ref, unit), d.get("field")
        if field not in facts.driving_fields(unit):
            rep.err(f"{where}: field {field!r} does not drive the story")
            continue
        if (key, field) in dseen:
            rep.err(f"{where}: two directions for one element and field")
            continue
        dseen.add((key, field))
        if key not in jindex:
            rep.warn(f"{where}: a direction for an element not judged (not counted)")
            continue
        if el == "participant" and not facts.is_abstract(ref) and ref not in pract_by_unit[unit, field]:
            rep.warn(f"{where}: a direction for a concrete participant that is not a practitioner")
        jindex[key]["directions"][field] = v
    for j in judged:
        key, el = (j["element"], j["ref"], j["unit"]), j["element"]
        for field in facts.driving_fields(j["unit"]):
            if (key, field) in dseen:
                continue
            if el == "action" or (el == "participant" and facts.is_abstract(j["ref"])):
                rep.err(f"{C.ref_label(*key)}: judged with no direction toward {field}")
            elif el == "participant" and j["ref"] in pract_by_unit.get((j["unit"], field), {}):
                rep.warn(f"{C.ref_label(*key)}: a judged practitioner of {field} with no direction toward it")
    keys = set(jindex)
    C.check_minimum_set(rep, keys, facts, units, strict=True)
    for u in units:
        parts, acts = facts.minimum_set(u)
        mset = {("participant", p, u) for p in parts} | {("action", a, u) for a in acts}
        for k in mset & keys:
            if jindex[k]["minimum_set"] != "yes":
                rep.warn(f"{C.ref_label(*k)}: in the minimum set but minimum_set is {jindex[k]['minimum_set']!r}")
    for i, c in enumerate(data.get("changes", []) if isinstance(data.get("changes"), list) else []):
        where = f"changes[{i}]"
        if not isinstance(c, dict):
            rep.err(f"{where}: not an object")
            continue
        C.check_ref_exists(rep, where, "participant", c.get("participant"), facts)
        if ("participant", c.get("participant"), c.get("unit", NA)) not in keys:
            rep.warn(f"{where}: change for a participant with no judgement record (its starting value)")
        C.check_changes(rep, where, [c], facts)
    C.check_fates(rep, data, facts, conflicts, units)
    sci = C.check_scientists(rep, data, facts, units, key="turn_after")
    readings = C.check_readings(rep, data, units, facts)
    outcomes = C.check_outcomes(rep, data, facts.all_driving_fields(units))
    return rep, units, kinds, judged, sci, readings, outcomes


# D11: the acts that make a practitioner a creator, in genetics (True) and in the other fields, and a
# deployer in the other fields (in genetics it depends on the patient and the technique)
CREATOR_ACTS = {True: {"create", "modify"}, False: {"create"}}
DEPLOYER_ACTS = {"care", "modify", "use", "confine", "damage", "prevent", "discover"}


def practitioners_B(facts, entries, judged, unit, field, flags, recorded=None):
    """The practitioners of one field in a unit, from its acts of that field."""
    jvals = {(j["element"], j["ref"], j["unit"]): j["value"] for j in judged}
    mset = {j["ref"] for j in judged if j["element"] == "action" and j["unit"] == unit and j["minimum_set"] == "yes"}
    cacts = C.central_acts(entries)
    out = []
    by_acts = C.practitioner_acts(facts, unit, field)
    pids = list(by_acts) + sorted((recorded or set()) - set(by_acts))
    for pid in pids:
        if recorded is not None and pid not in recorded:
            continue      # not a practitioner by the analyst's reading (§9)
        if pid not in by_acts:
            # recorded by the analyst but with no coded act of the field of its own (orders, pays or
            # argues): role sponsor, aims from its other acts in the unit (pending problem T1)
            out.append(no_act_practitioner(facts, entries, jvals, unit, pid, field, flags))
            continue
        d = by_acts[pid]
        gen = {a["order"]: a for a in d["agent"] + d["instigator"]}
        judged_p = ("participant", pid, unit) in jvals
        if all(a.get("backstory") == "yes" for a in gen.values()):
            stated = any([x for x in C.as_list(a.get("purpose")) + C.as_list(a.get("motive")) if x not in C.SENTINELS]
                         for a in gen.values())
            if not (stated or judged_p):
                continue      # D9: a backstory-only practitioner with no stated aim, not judged
        cited = [o for o in gen if o in cacts]
        central = "yes" if (cited or any(o in mset for o in gen)) else "no"
        agent_acts = {a["act"] for a in d["agent"]}
        creator = bool(agent_acts & CREATOR_ACTS[field == Field.GENETIC])
        deployer = field != Field.GENETIC and bool(agent_acts & DEPLOYER_ACTS)
        for a in d["agent"] if field == Field.GENETIC else ():
            if a["act"] in ("use", "free", "damage", "care"):
                on_product = any(isinstance(p, dict) and facts.origin_at(p.get("id"), a["order"]) in C.PRODUCT_ORIGINS
                                 for p in C.as_list(a.get("patients")))
                if on_product or "biologic" in C.as_list(a.get("technique")):
                    deployer = True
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
            flags.append(f"practitioner {pid} [{unit}]: role: its {field} acts as agent ({sorted(agent_acts)}) "
                         f"match no D11 clause")
        aff = facts.affiliation(pid)
        aim_acts = {}
        for a in gen.values():
            for c in C.act_classes(a, aff):
                aim_acts.setdefault(c, []).append(a)
        aims = sorted(aim_acts) or ["not_stated"]

        def aim_valence(aim):
            if aim in C.BY_JUDGEMENT:
                v, why = C.acts_judgement(aim_acts[aim], jvals, unit)
                if why:
                    flags.append(f"practitioner {pid} [{unit}]: purpose_valence for {aim}: the acts with that aim {why} (D13)")
                return v
            return C.CLASS_VALENCE.get(aim, NA)

        def combine(aim_list):
            vals = {a: aim_valence(a) for a in aim_list}
            if "flagged" in vals.values():
                return "flagged"
            pointing = {v for v in vals.values() if v in ("positive", "negative", "mixed")}
            if "mixed" in pointing or {"positive", "negative"} <= pointing:
                return "both_ways"
            if pointing:
                return pointing.pop()
            return "neutral"

        if aims == ["not_stated"]:
            valence = NA
        else:
            valence = combine(aims)
            if valence == "both_ways":
                # aims both ways: the aims of its acts cited by a central entry; still both → mixed
                central_aims = sorted({c for o in cited for c in C.act_classes(gen[o], aff)})
                valence = combine(central_aims) if central_aims else "both_ways"
                if valence == "both_ways":
                    valence = "mixed"
        jv = jvals.get(("participant", pid, unit))
        framing = C.FRAMING[jv] if jv is not None else NA
        rationale = sorted({f"{e.get('code')}: {e.get('conflict')}" for o in cited for e in cacts[o]})
        rationale += [o for o in sorted(gen) if ("action", o, unit) in jvals]
        if jv is not None:
            rationale.append(pid)
        out.append({"participant": pid, "field": field, "central": central, "role": role, "research_purpose": aims,
                    "purpose_valence": valence, "framing": framing,
                    "affiliation": C.map_affiliation(aff), "rationale": rationale})
    n_central = sum(p["central"] == "yes" for p in out)
    if n_central > 5:
        flags.append(f"[{unit}] more than 5 central practitioners ({n_central}) (D10)")
    return out


def no_act_practitioner(facts, entries, jvals, unit, pid, field, flags):
    """A practitioner the analyst recorded (§9) who is agent or instigator of no act of the field in the
    unit. Central if a central entry names it as violator or pole bearer, or it is judged in the
    minimum set; role sponsor; aims and their valence from its own acts in the unit."""
    named = [e for e in entries if e.get("centrality") == "central" and (
        pid in C.as_list(e.get("violator"))
        or any(isinstance(p, dict) and pid in C.as_list(p.get("bearers")) for p in C.as_list(e.get("poles"))))]
    jv = jvals.get(("participant", pid, unit))
    aff = facts.affiliation(pid)
    own = [a for a in facts.unit_actions(unit)
           if pid in C.as_list(a.get("agents")) or pid in C.as_list(a.get("instigator"))]
    aims = sorted({c for a in own for c in C.act_classes(a, aff)}) or ["not_stated"]
    vals = {C.CLASS_VALENCE.get(x, NA) for x in aims if x not in C.BY_JUDGEMENT} - {NA}
    if any(x in C.BY_JUDGEMENT for x in aims):
        vals.add(C.JUDGEMENT_TO_VALENCE.get(jv, NA))      # aims judged by the work: its judgement
        vals.discard(NA)
    if aims == ["not_stated"] or not vals:
        valence = NA
    elif "mixed" in vals or {"positive", "negative"} <= vals:
        valence = "mixed"
    else:
        valence = sorted(vals)[0]
    flags.append(f"practitioner {pid} [{unit}]: recorded by the analyst with no coded {field} act; role taken as sponsor")
    rationale = sorted({f"{e.get('code')}: {e.get('conflict')}" for e in named})
    if jv is not None:
        rationale.append(pid)
    return {"participant": pid, "field": field, "central": "yes" if named else "no", "role": "sponsor",
            "research_purpose": aims, "purpose_valence": valence,
            "framing": C.FRAMING[jv] if jv is not None else NA,
            "affiliation": C.map_affiliation(aff), "rationale": rationale}


def derive_unit(unit, facts, conflicts, judged, sci, groups, flags):
    """The unit's values; `counts` holds the count of each field that drives it: (value, working)."""
    entries = conflicts.of_unit(unit)
    uj = [j for j in judged if j["unit"] == unit]
    wmu, f = C.what_makes_us(entries, flag_none_central=False)
    if f:
        flags.append(f"[{unit}] {f}")
    ids, fl = C.identity_stance(entries, "B")
    flags.extend(f"[{unit}] {x}" for x in fl)
    # practitioners of a field are those the analyst recorded as such (sheet §9, decision 24)
    rows = [row for row in sci if row.get("unit", NA) == unit]
    recorded = {f: {row.get("participant") for row in rows if f in C.as_list(row.get("fields"))}
                for f in facts.driving_fields(unit)}
    for f in recorded:
        for pid, d in C.practitioner_acts(facts, unit, f).items():
            others = [g for g in recorded if pid in recorded[g]]
            if d["agent"] and others and pid not in recorded[f]:
                flags.append(f"practitioner {pid} [{unit}]: acts in {f} but is recorded only for {', '.join(others)}")
    ethics = []
    for row in rows:
        own = entries
        if C.is_split_person(rows, row.get("participant"), unit):
            own = C.list_entries_of_activity(row, entries, facts, flags)
        v, ch, fl = C.scientist_ethics(row, own, "B", "turn_after", set().union(*recorded.values()))
        flags.extend(f"[{unit}] {x}" for x in fl)
        ethics.append({"participant": row.get("participant"), "fields": row.get("fields"), "value": v, "changes": ch})
    counts, pract = {}, []
    for field, people in recorded.items():
        value, working, _, _ = C.portrayal([{**j, "direction": j["directions"].get(field)} for j in uj], facts)
        counts[field] = (value, working)
        presented = {row["participant"]: row["presented"] for row in rows
                     if field in C.as_list(row.get("fields")) and row.get("presented") in C.FRAMING}
        # someone who both treats and does research is shown in each as that record says (2026-12-26)
        pract += [{**p, "framing": C.FRAMING[presented[p["participant"]]]} if p["participant"] in presented else p
                  for p in practitioners_B(facts, entries, judged, unit, field, flags, people)]
    return {"counts": counts, "what_makes_us": wmu, "identity_stance": ids, "scientist_ethics": ethics,
            "practitioners": pract, "nature_nurture": nature_nurture(wmu, groups, flags)}


def top_values(by_field):
    """The values without a field are those of genetics: not_applicable when it does not drive the story."""
    row = next((r for r in by_field if r["field"] == Field.GENETIC),
               {"count_check": NA, "portrayal": NA, "working": EMPTY_WORKING})
    return {"count_check": row["count_check"], "science_valence": row["portrayal"],
            "overall_portrayal": row["portrayal"], "working": row["working"]}


def nature_nurture(wmu, groups, flags):
    if groups is None:
        msg = "nature_nurture: scope groups not supplied (--scope); the title's groups decide D18"
        if msg not in flags:
            flags.append(msg)
        return "flagged"
    if "nature_nurture" not in groups:
        return NA
    return C.NATURE_NURTURE.get(wmu, "flagged")


def derive_field(field, units, kinds, per_unit, readings, outcomes, flags):
    """(a field's row of `by_field` for the whole work, whether the analyst's reading differs from the
    count in the work or in a unit)."""
    tag = "" if field == Field.GENETIC else f"[{field}] "
    counts = {u: per_unit[u]["counts"][field] for u in units if field in per_unit[u]["counts"]}
    whole = readings.get((NA, field))
    if units == [NA]:
        count, working = counts[NA]
    else:
        count, working = C.pool_units({u: v for u, (v, _) in counts.items()}, kinds, flags), EMPTY_WORKING
    # The portrayal is the coder's judgement (curator, 2026-12-16); the tier count is a check.
    if not whole:
        flags.append(f"{tag}portrayal: no whole-entry judgement recorded; the count is used")
    if field not in outcomes:
        flags.append(f"{tag}intervention_outcome: not recorded")
    if units != [NA] and field != Field.GENETIC:  # in genetics analyst_reading says it
        flags += [f"{tag}portrayal of {u}: no judgement recorded; the count is used"
                  for u in counts if (u, field) not in readings]
    differs = whole is not None and whole != count
    differs |= any(readings.get((u, field)) not in (None, v) for u, (v, _) in counts.items())
    return {"field": field, "count_check": count, "portrayal": whole or count,
            "intervention_outcome": outcomes.get(field, "flagged"), "working": working}, differs


def unit_row(unit, kind, values, readings):
    """A unit's row of `by_unit`."""
    by_field = [{"field": f, "count_check": count, "portrayal": readings.get((unit, f)) or count, "working": working}
                for f, (count, working) in values["counts"].items()]
    genetic = Field.GENETIC in values["counts"]
    return {"unit": unit, "kind": kind, **{k: v for k, v in values.items() if k != "counts"}, **top_values(by_field),
            "analyst_reading": readings.get((unit, Field.GENETIC), "not_stated") if genetic else NA,
            "by_field": by_field}


def derive(data, imdb_id, facts, conflicts, groups=None):
    rep, units, kinds, judged, sci, readings, outcomes = validate(data, imdb_id, facts, conflicts)
    flags = []
    per_unit = {u: derive_unit(u, facts, conflicts, judged, sci, groups, flags) for u in units}
    confidence = C.CONFIDENCE.get(facts.coding_basis, "flagged")
    if confidence == "flagged":
        flags.append(f"confidence: coding_basis {facts.coding_basis!r} not mapped (D19)")
    overrides = [j["ref"] if j["unit"] == NA else {"ref": j["ref"], "unit": j["unit"]}
                 for j in judged if j["source"] == "overridden"]
    clashes = [j["ref"] if j["unit"] == NA else {"ref": j["ref"], "unit": j["unit"]}
               for j in judged if j["clash"] == "yes"]
    in_units = units != [NA]
    if in_units:
        flags.append("series: D20 pools only science_valence and overall_portrayal; the other values are per unit (by_unit)")
        top = {"what_makes_us": "flagged", "identity_stance": "flagged", "scientist_ethics": [],
               "practitioners": [], "nature_nurture": "flagged"}
    else:
        top = per_unit[NA]
    rows = [derive_field(f, units, kinds, per_unit, readings, outcomes, flags) for f in facts.all_driving_fields(units)]
    by_field = [row for row, _ in rows]
    derived = {
        "imdb_id": imdb_id,
        "by_field": by_field,
        **top_values(by_field),
        "what_makes_us": top["what_makes_us"],
        "identity_stance": top["identity_stance"],
        "scientist_ethics": top["scientist_ethics"],
        "practitioners": top["practitioners"],
        "nature_nurture": top["nature_nurture"],
        "confidence": confidence,
        "by_unit": [unit_row(u, kinds.get(u, "not_stated"), per_unit[u], readings) for u in units] if in_units else [],
        "for_curator": {"overrides": overrides, "clashes": clashes,
                        "reading_differs": "yes" if any(d for _, d in rows) else "no", "flags": flags},
    }
    return derived, rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder")
    ap.add_argument("--scope", default=None, help="JSON {imdb_id: [scope groups]} for D18")
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args(argv)
    results = C.run_folder(args.folder, derive, "B", args.scope, write=not args.no_write)
    C.print_results(results, args.folder)


if __name__ == "__main__":
    main()
