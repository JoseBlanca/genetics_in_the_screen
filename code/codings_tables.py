"""Build analysis tables from the settled codings in works/codings/ (the JSON files are the source;
these tables can be rebuilt at any time and are never edited). The practitioners sheets of the pilot's
works are read from runs/codification/practitioners_trial2/settled/.

Usage: uv run code/codings_tables.py [--codings works/codings] [--out results/codings]

Writes one CSV per table (UTF-8, one row per item; lists joined with "|"):
    works.csv          one row per work: entry metadata, scope, relevance, the derived values
    units.csv          one row per storyline of a series coded in units
    storylines.csv     the scope check's storylines (series) with their relevance
    actions.csv        the fact coding's actions, with `genetic` (the validator's is_genetic)
    patients.csv       one row per action and patient: its role, its consent and its outcomes, each
                       `domain:valence` ("none" when the act changes nothing for it)
    participants.csv   the fact coding's participants; `origin` is at the start, `origin_end` after the
                       last change, `origin_changed_at` the actions after which it changes (or none)
    conflicts.csv      the settled conflict entries
    judgements.csv     element judgements, with their direction where there is one
    scientists.csv     the scientist records of the judgements
    practitioners.csv  the derivation's practitioners (per unit where coded in units); `framing` is from the
                       starting judgement, `framing_end` from the last one in the story
    traits.csv         the practitioners sheet's records, one row per person and unit (some are not in
                       practitioners.csv, and works without a sheet have none): each trait before any
                       change, and `changes`, each `trait:new value` in the order of the story
    warnings.csv       the warnings step's entries, one per warning and unit, `other` included (works.csv
                       `n_warning_entries` counts them per work, 0 included, or says `not_coded`)
    tags.csv           one row per work and tag
Load them with pandas (`uv run --with pandas python`): pd.read_csv("results/codings/works.csv").
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(ROOT / "code" / "codification"))
import validate_coding as vc  # noqa: E402
import derive_common  # noqa: E402

NA = "not_applicable"
# The pilot's practitioner codings, settled in their own folder; the later batches' are in works/codings/<id>/.
PILOT_TRAITS = ROOT / "runs" / "codification" / "practitioners_trial2" / "settled"
NOT_CODED = "not_coded"  # a work not rated whose conflicts were never coded (tags only)


def what_makes_us_not_rated(entries):
    """A work not rated (nature versus nurture only, decision 32) has no derived.json; its what_makes_us comes
    from its AC-H1 entries by the same rule (curator, 2026-12-22: they count in the nature analysis)."""
    return derive_common.what_makes_us(entries, flag_none_central=False)[0]


def cell(v):
    if isinstance(v, list):
        return "|".join(cell(x) for x in v)
    if isinstance(v, dict):
        return json.dumps(v, ensure_ascii=False)
    return "" if v is None else str(v)


def load(p):
    return json.loads(Path(p).read_text())


def per_unit(value, unit_key="unit"):
    """A field that is one object or a list of per-unit objects → [(unit, object)]."""
    if isinstance(value, list):
        return [(v.get(unit_key, NA), v) for v in value]
    if isinstance(value, dict):
        return [(value.get(unit_key, NA), value)]
    return [(NA, {"value": value})]


def origin_change(participant):
    """(origin at the story's end, the actions after which it changes, or "none"), from the participant's
    `changes` records on `origin` (curator, 2026-12-22: participants.csv gains both columns)."""
    changes = sorted((c for c in participant.get("changes", []) if c["trait"] == "origin"), key=lambda c: c["after"])
    if not changes:
        return participant.get("origin", NA), "none"
    return changes[-1]["value"], "|".join(str(c["after"]) for c in changes)


def patient_cells(patient):
    """An action's patient for patients.csv: its outcomes as `domain:valence`, or "none"."""
    return {"patient": patient["id"], "role": patient["role"], "consent": patient["consent"],
            "outcomes": [f"{o['domain']}:{o['valence']}" for o in patient["outcomes"]] or "none"}


def framing_end(judgements, participant, unit, framing):
    """The framing by the last value of the participant's judgement in the unit; `framing` when it never changes
    or was not judged (the curator, 2026-12-25)."""
    values = [c["value"] for c in judgements.get("changes", []) if (c["participant"], c["unit"]) == (participant, unit)]
    return derive_common.FRAMING[values[-1]] if values and framing != NA else framing


def trait_rows(coding):
    """The rows of traits.csv of one work's practitioners file."""
    return [{"imdb_id": coding["imdb_id"], "unit": x["unit"], "participant": x["participant"], **x["traits"],
             "changes": [f"{c['trait']}:{c['to']}" for c in x["changes"]] or "none"} for x in coding["records"]]


def find_traits(folder, pilot):
    """The work's practitioners file: in its codings folder, else in the pilot's; [] when it has none."""
    return [p for p in (folder / "practitioners.json", pilot / f"{folder.name}.practitioners.json") if p.exists()][:1]


def build(codings: Path) -> dict[str, list[dict]]:
    if not PILOT_TRAITS.is_dir():
        raise FileNotFoundError(f"{PILOT_TRAITS}: the folder of the pilot's practitioners sheets is missing")
    T = {k: [] for k in ("works", "units", "storylines", "actions", "patients", "participants", "conflicts",
                         "judgements", "scientists", "practitioners", "traits", "warnings", "tags")}
    for d in sorted(p for p in codings.iterdir() if p.is_dir()):
        i = d.name
        meta = load(d / "meta.json")
        scope = load(d / "scope.json")
        e = load(ROOT / "works/entries" / f"{i}.json")
        rated = meta["track"] == "full"  # decision 32: nature versus nurture only is not rated
        der = load(d / "derived.json") if rated and (d / "derived.json").exists() else {}
        jud = load(d / "judgements.json") if (d / "judgements.json").exists() else {}
        warn = load(d / "warnings.json") if (d / "warnings.json").exists() else {}
        whole = [v for u, v in per_unit(jud.get("portrayal", [])) if u == NA]
        io = [v for u, v in per_unit(jud.get("intervention_outcome", {})) if u == NA]
        T["works"].append({
            "imdb_id": i, "title": e["title"]["en"], "year": e.get("year"), "type": e["type"],
            "track": meta["track"], "groups": scope["groups"], "relevance": scope["relevance"],
            "nature_nurture": scope["nature_nurture"],
            "overall_portrayal": der.get("overall_portrayal", "not_rated"),
            "analyst_portrayal": whole[0]["value"] if whole and rated else "not_rated",
            "science_valence": der.get("science_valence", "not_rated"),
            "intervention_outcome": io[0].get("value", NA) if io and rated else "not_rated",
            "count_check": der.get("count_check", NA),
            "what_makes_us": der.get("what_makes_us", NA) if rated else (
                what_makes_us_not_rated(load(d / "conflicts.json")["entries"]) if (d / "conflicts.json").exists()
                else NOT_CODED),
            "identity_stance": der.get("identity_stance", NA), "confidence": meta.get("confidence", NA),
            "n_units": len(der.get("by_unit", [])),
            "n_warning_entries": len(warn["entries"]) if warn else "not_coded", "run": meta["run"], "rules_version": meta["rules_version"],
            "curator_notes": meta.get("curator", [])})
        for u in der.get("by_unit", []):
            T["units"].append({"imdb_id": i, "unit": u["unit"], "kind": u.get("kind", NA),
                               "overall_portrayal": u["overall_portrayal"], "science_valence": u["science_valence"],
                               "what_makes_us": u.get("what_makes_us", NA), "identity_stance": u.get("identity_stance", NA)})
        for s in scope.get("storylines", []):
            T["storylines"].append({"imdb_id": i, **{k: s.get(k, "") for k in ("label", "relevance", "content")},
                                    "episodes": s.get("episodes", [])})
        if (d / "facts.json").exists():
            F = load(d / "facts.json")
            parts = {p["id"]: p for p in F["participants"]}
            for a in F["actions"]:
                T["actions"].append({"imdb_id": i, "order": a["order"], "unit": a.get("unit", NA), "act": a["act"],
                                     "genetic": "yes" if vc.is_genetic(a, parts) else "no",
                                     **{k: a.get(k, NA) for k in ("technique", "trait", "purpose", "motive", "agents",
                                                                  "instigator", "agency", "by_heredity", "experimental",
                                                                  "success", "backstory", "revealed_late", "stance")},
                                     "patients": [p["id"] for p in a.get("patients", [])]})
                for p in a.get("patients", []):
                    T["patients"].append({"imdb_id": i, "order": a["order"], **patient_cells(p)})
            for p in F["participants"]:
                T["participants"].append({"imdb_id": i, **{k: p.get(k, NA) for k in (
                    "id", "name", "kind", "collectivity", "abstract", "expertise", "affiliation", "narrative_role", "origin",
                    "genetic_status", "gender", "life_stage", "story_end", "units")},
                    **dict(zip(("origin_end", "origin_changed_at"), origin_change(p)))})
        if (d / "conflicts.json").exists():
            for c in load(d / "conflicts.json")["entries"]:
                T["conflicts"].append({"imdb_id": i, **{k: c.get(k, NA) for k in (
                    "unit", "code", "conflict", "centrality", "answer", "mode", "borne_out", "violator", "acts")}})
        if jud:
            dirs = {(x["element"], str(x["ref"]), x.get("unit", NA)): x["direction"] for x in jud.get("directions", [])}
            for j in jud.get("judgements", []):
                T["judgements"].append({"imdb_id": i, "element": j["element"], "ref": j["ref"],
                                        "unit": j.get("unit", NA), "value": j["value"], "source": j["source"],
                                        "minimum_set": j.get("minimum_set", NA),
                                        "direction": dirs.get((j["element"], str(j["ref"]), j.get("unit", NA)), "")})
            for s in jud.get("scientists", []):
                T["scientists"].append({"imdb_id": i, **{k: s.get(k, NA) for k in (
                    "participant", "unit", "expertise", "weighs_people_first", "turn_after", "description")}})
        for unit, src in [(NA, der)] + [(u["unit"], u) for u in der.get("by_unit", [])]:
            for p in src.get("practitioners", []) or []:
                T["practitioners"].append({"imdb_id": i, "unit": unit, **{k: p.get(k, NA) for k in (
                    "participant", "central", "role", "research_purpose", "purpose_valence", "framing", "affiliation")},
                    "framing_end": framing_end(jud, p["participant"], unit, p.get("framing", NA))})
        for path in find_traits(d, PILOT_TRAITS):
            T["traits"].extend(trait_rows(load(path)))
        for w in warn.get("entries", []):
            T["warnings"].append({"imdb_id": i, **{k: w[k] for k in (
                "unit", "warning", "other_warning", "sufferers", "weight", "how", "stance", "framing",
                "acts", "agents", "sentence")}})
        if (d / "tags.json").exists():
            for t, v in load(d / "tags.json")["tags"].items():
                T["tags"].append({"imdb_id": i, "tag": t, "value": v})
    return T


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--codings", default=str(ROOT / "works/codings"))
    ap.add_argument("--out", default=str(ROOT / "results/codings"))
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tables = build(Path(a.codings))
    n_no_sheet = len({r["imdb_id"] for r in tables["works"]} - {r["imdb_id"] for r in tables["traits"]})
    print(f"works with no row in traits: {n_no_sheet}")
    for name, rows in tables.items():
        cols = list(dict.fromkeys(k for r in rows for k in r)) or ["imdb_id"]
        with open(out / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            for r in rows:
                w.writerow({k: cell(r.get(k, "")) for k in cols})
        print(f"{name:14s} {len(rows):6d} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
