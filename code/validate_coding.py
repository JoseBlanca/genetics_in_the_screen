"""Validate a coder's files for the codification passes, and fill the defaults they leave out.

Usage:
    uv run code/validate_coding.py facts PATH ...            # check only
    uv run code/validate_coding.py facts PATH ... --fill     # write the defaults in, then check
    uv run code/validate_coding.py facts PATH ... --report report.json

PATH is a `<imdb_id>.facts.json` file or a folder of them. Exit status 1 if any file has errors.

Passes: `facts` (sheet `docs/agent_docs/sheets/facts.md`, format `facts_format.md`). The other
passes keep their trial checks for now (`trials/judgements/derive_common.py`,
`trials/tags/compare_tags.py`); they move here as their sheets are frozen.

Filling (curator, 2026-12-16): coders may leave out any slot at its default; `--fill` writes it in
and lists what it filled, so the stored file is complete and has no null. A slot whose value is a
choice is never filled: it is an error when missing. Never filled: `consent` and `foresight` where
they apply, `stance` on an `argue` or `reveal` about an idea or practice, `expression` on a
`create`, `modify` or `transmit`, `technique` and `trait` on a genetic act, the participant traits
that have no default, and every id, `order`, `act`, `agents`, `patients` and `evidence`.

Errors (the file breaks a rule a script can check) and warnings (worth a look, may be right).
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

NA, NS, NONE = "not_applicable", "not_stated", "none"
SENT = {NONE, NS, NA}  # G3: every slot takes them

# ------------------------------------------------------------------------------ vocabulary

V = {
    # participants (§4.1)
    "kind": {"human", "animal", "plant", "microbe", "alien", "machine", "supernatural", "environment",
             "thing", "contested"},
    "hybrid": {"yes", "no"},
    "collectivity": {"single", "group", "organisation", "population"},
    "origin": {"natural", "assisted", "selected", "cloned", "engineered", "assembled", "contested"},
    "genetic_status": {"clone", "identical_twin", "disease_variant", "trait_variant", "lineage"},
    "variant_origin": {"inherited", "new_mutation", "induced"},
    "knows_origin": {"yes", "no"},
    "mind": {"person", "sentient", "non_sentient", "contested"},
    "life_stage": {"unborn", "child", "adolescent", "adult", "mixed"},
    "sex": {"female", "male", "intersex", "mixed"},
    "gender": {"woman", "man", "other", "mixed"},
    "expertise": {"scientist", "clinician", "investigator", "authority", "operative", "legal",
                  "engineer", "lay"},
    "affiliation": {"independent", "family", "corporation", "military", "civil_government", "academia",
                    "medical_institution", "criminal", "religious", "community", "unknown"},
    "narrative_role": {"protagonist", "antagonist", "supporting", "minor"},
    "attitude_to_own_work": {"committed", "doubting", "regretful"},
    "life_outside_work": {"balanced", "sacrificed", "work_only"},
    "method": {"rigorous", "intuitive"},
    "manner": {"conventional", "eccentric"},
    "practical_sense": {"practical", "unworldly"},
    "warmth": {"warm", "cold"},
    "fixation": {"balanced", "obsessive"},
    "mental_state": {"sound", "unstable"},
    "trait_basis": {"plot", "label"},
    "fate": {"death", "transformation", "captivity", "freedom", "gain", "loss"},
    # abstract participants (§4.2)
    "abstract": {"knowledge", "idea", "practice"},
    "claim": {"health", "body", "mind", "group", "identity", "natural_order"},
    "polarity": {"asserts", "denies"},
    "borne_out": {"yes", "no", "mixed", "open", "not_tested"},
    "decided_by": {"upbringing", "circumstances", "will", "chance"},
    "built_to_test": {"yes", "no"},
    # actions (§5)
    "act": {"create", "transmit", "prevent", "modify", "damage", "care", "discover", "reveal", "conceal",
            "substitute", "argue", "use", "confine", "free", "rule", "raise", "accept", "reject", "halt"},
    "agency": {"none", "nonvolitional", "instinctive", "intentional", "contested"},
    "stance": {"for", "against"},
    "technique": {"natural_reproduction", "assisted_reproduction", "selection", "cloning", "engineering",
                  "mutagenesis", "contagion", "spontaneous", "recombination", "evolution", "upbringing",
                  "swap", "molecular_test", "inference", "biologic", "unexplained"},
    "trait": {"disease", "intelligence", "ability", "behaviour", "sexuality", "appearance", "sex",
              "ancestry", "lifespan", "fertility", "identity", "whole_genome"},
    "yes_no": {"yes", "no"},
    "defies": {"warning", "ban", "refusal"},
    "expression": {"as_predicted", "partly", "contrary", "not_shown"},
    "role": {"affected", "product", "source", "prevented", "carrier", "addressee", "topic"},
    "consent": {"proxy", "proxy_deceived", "no_one", "deceived", "unaware", "overridden", "coerced",
                "agreed"},
    "domain": {"life", "body", "genome", "mind", "liberty", "standing", "bonds", "reproduction", "wealth"},
    "valence": {"harm", "benefit"},
    "foresight": {"intended", "foreseen", "unforeseen", "contested"},
    "purpose": {"heal", "enhance", "relieve", "reproduce", "replicate", "shape_heredity", "spare_parts",
                "labour", "food", "spectacle", "material", "weapon", "control", "protect", "punish",
                "reward", "reform", "bond", "mastery", "contain", "know", "identify", "inform", "acquire",
                "preserve", "evade", "prove"},
    "motive": {"wealth", "power", "ambition", "curiosity", "pleasure", "self_preservation", "reputation",
               "liberty", "love", "jealousy", "redress", "cruelty", "compassion", "belief", "orders",
               "obligation", "conscience", "drive"},
    "success": {"achieved", "partly", "failed", "stopped", "unresolved"},
    # relations (§6)
    "relation": {"genetic_parent_of", "genetic_sibling_of", "genetic_source_of", "shares_genome_with",
                 "continues", "rearing_parent_of", "rearing_sibling_of", "partner_of", "rival_of",
                 "member_of", "works_under"},
    "known_at_start": {"known", "secret_to_one", "secret_to_both", "secret_to_others"},
    "status": {"begins", "ends"},
    # context (§7), coding notes (§8)
    "based_on_real_events": {"fiction", "dramatised_real", "real_setting"},
    "time": {"past", "contemporary", "near_future", "far_future", "other_world"},
    "regime": {"natural_only", "clandestine", "exceptional", "normalised"},
    "access": {"imposed", "unequal", "universal"},
    "realism": {"real", "extrapolated", "impossible", "supernatural"},
    "register": {"dramatic", "comic", "satirical", "didactic"},
    "social_axis": {"race_ethnicity", "class", "sex_gender", "disability_health", "minority_allegory"},
    "coding_basis": {"complete", "thin", "anthology", "minor"},
    "unit_kind": {"arc", "episode"},
}

GENETIC_ACTS = {"create", "transmit", "modify"}
SPEECH = {"discover", "reveal", "conceal", "argue"}
CONSENT_NA_ACTS = {"reject", "rule", "raise", "argue", "reveal", "conceal"}  # curator, 2026-12-16
CONSENT_NA_ROLES = {"addressee", "topic", "product"}
NO_WILL = {"instinctive", "nonvolitional", NONE}  # foresight, defies not_applicable (§5.3, §5.5)
SCIENTIST_TRAITS = ("attitude_to_own_work", "life_outside_work", "method")
PORTRAYAL_TRAITS = ("manner", "practical_sense", "warmth", "fixation", "mental_state")
TOP_KEYS = ("imdb_id", "title", "coder", "central_conflict", "units", "participants", "actions",
            "relations", "context", "coding_basis", "amendments", "proposals", "doubts")
CONTEXT_KEYS = ("based_on_real_events", "time", "regime", "access", "realism", "register", "social_axis")
LIST_SLOTS_P = ("kind", "genetic_status", "expertise")
LIST_SLOTS_A = ("agents", "technique", "trait", "defies", "purpose", "motive", "instigator", "beneficiary",
                "caused_by", "patients", "evidence_extra")


class Report:
    def __init__(self, path):
        self.path = str(path)
        self.errors, self.warnings, self.filled = [], [], []

    def err(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")

    def fill(self, obj, key, value, where):
        obj[key] = value
        self.filled.append(f"{where}.{key} = {json.dumps(value)}")

    def as_dict(self):
        return {"errors": self.errors, "warnings": self.warnings, "filled": self.filled}


def as_list(x):
    return x if isinstance(x, list) else [x]


def find_nulls(obj, path="$"):
    if obj is None:
        return [path]
    if isinstance(obj, dict):
        return [p for k, v in obj.items() for p in find_nulls(v, f"{path}.{k}")]
    if isinstance(obj, list):
        return [p for i, v in enumerate(obj) for p in find_nulls(v, f"{path}[{i}]")]
    return []


def check_value(rep, where, value, vocab, several=False, extra=frozenset()):
    """A value (or list of values, for `several` slots) from the vocabulary or a sentinel."""
    allowed = V[vocab] | SENT | set(extra)
    if several:
        if not isinstance(value, list):
            rep.err(where, f"must be a list, got {value!r}")
            return
        if not value:
            rep.err(where, "empty list (write a sentinel)")
        vals = value
    else:
        if isinstance(value, (list, dict)):
            rep.err(where, f"must be a single value, got {value!r}")
            return
        vals = [value]
    for v in vals:
        if v not in allowed:
            rep.err(where, f"{v!r} is not a listed value")


# ----------------------------------------------------------------------------------- filling

def is_genetic(a, parts):
    """§5.4, as far as a script can tell; an `argue` is never genetic (curator, 2026-12-16)."""
    act = a.get("act")
    if act == "argue":
        return False
    if a.get("by_heredity") == "yes":
        return True
    tech = [t for t in as_list(a.get("technique", NA)) if t != NA]
    if act in GENETIC_ACTS:
        # ordinary IVF and ordinary medicine are coded `not_applicable` (curator, 2026-12-18)
        return bool(tech) or "technique" not in a
    return bool(tech)


def fill_participant(p, rep, where):
    if "abstract" in p:
        defaults = {"units": [NA]}
        if p.get("abstract") == "idea":
            defaults["built_to_test"] = "no"
            if p.get("borne_out") not in ("no", "mixed"):
                defaults["decided_by"] = [NA]
        for k, v in defaults.items():
            if k not in p:
                rep.fill(p, k, v, where)
        return
    for k, v in (("units", [NA]), ("trait_basis", {}), ("changes", []),
                 ("evidence", []), ("gender", NA)):
        if k not in p:
            rep.fill(p, k, v, where)
    exp = set(as_list(p.get("expertise", [])))
    for t in SCIENTIST_TRAITS:
        if t in p:
            continue
        applies = bool(exp & {"scientist", "clinician"}) if t != "method" else "scientist" in exp
        rep.fill(p, t, NS if applies else NA, where)
    person = p.get("mind") == "person" and p.get("collectivity") == "single"
    for t in PORTRAYAL_TRAITS:
        if t not in p:
            rep.fill(p, t, NS if person else NA, where)
    statuses = set(as_list(p.get("genetic_status", [])))
    if "variant_origin" not in p and not statuses & {"disease_variant", "trait_variant"}:
        rep.fill(p, "variant_origin", NA, where)
    if "knows_origin" not in p and p.get("origin") in ("natural", NA) and statuses <= {NONE, NA}:
        rep.fill(p, "knows_origin", NA, where)


def fill_action(a, parts, rep, where):
    agency = a.get("agency")
    act = a.get("act")
    for k, v in (("unit", NA), ("caused_by", []), ("backstory", "no"), ("by_heredity", "no"),
                 ("by_omission", "no"), ("experimental", "no"), ("revealed_late", "no"),
                 ("instigator", [NONE]), ("evidence_extra", [])):
        if k not in a:
            rep.fill(a, k, v, where)
    if act == "argue":
        for k, v in (("technique", [NA]), ("trait", [NONE])):
            if k not in a:
                rep.fill(a, k, v, where)
    elif not is_genetic(a, parts) and act not in SPEECH:
        for k, v in (("technique", [NA]), ("trait", [NONE])):
            if k not in a:
                rep.fill(a, k, v, where)
    if act not in GENETIC_ACTS and "expression" not in a:
        rep.fill(a, "expression", NA, where)
    if act not in ("argue", "reveal") and "stance" not in a:
        rep.fill(a, "stance", NA, where)
    if agency == "intentional":
        for k, v in (("defies", [NONE]), ("purpose", [NS]), ("motive", [NS]), ("beneficiary", [NS]),
                     ("success", NS)):
            if k not in a:
                rep.fill(a, k, v, where)
    elif agency == "instinctive":
        for k, v in (("defies", [NA]), ("purpose", [NA]), ("motive", ["drive"]), ("beneficiary", [NA]),
                     ("success", NA)):
            if k not in a:
                rep.fill(a, k, v, where)
    elif agency in ("nonvolitional", NONE):
        for k, v in (("defies", [NA]), ("purpose", [NA]), ("motive", [NA]), ("beneficiary", [NA]),
                     ("success", NA)):
            if k not in a:
                rep.fill(a, k, v, where)
    for i, q in enumerate(a.get("patients", []) if isinstance(a.get("patients"), list) else []):
        if not isinstance(q, dict):
            continue
        w = f"{where}.patients[{i}]"
        if "outcomes" not in q:
            rep.fill(q, "outcomes", [], w)
        pid = q.get("id")
        abstract = "abstract" in parts.get(pid, {})
        if "consent" not in q and (q.get("role") in CONSENT_NA_ROLES or act in CONSENT_NA_ACTS or abstract):
            rep.fill(q, "consent", NA, w)
        for j, o in enumerate(q.get("outcomes", []) if isinstance(q.get("outcomes"), list) else []):
            if isinstance(o, dict) and "foresight" not in o and agency in NO_WILL:
                rep.fill(o, "foresight", NA, f"{w}.outcomes[{j}]")


def fill_defaults(data, rep):
    for k, v in (("units", []), ("relations", []), ("amendments", []), ("proposals", []), ("doubts", [])):
        if k not in data:
            rep.fill(data, k, v, "$")
    parts = {p.get("id"): p for p in data.get("participants", []) if isinstance(p, dict)}
    for p in data.get("participants", []):
        if isinstance(p, dict):
            fill_participant(p, rep, f"participant {p.get('id')}")
    for a in data.get("actions", []):
        if isinstance(a, dict):
            fill_action(a, parts, rep, f"action {a.get('order')}")
    for i, r in enumerate(data.get("relations", [])):
        if isinstance(r, dict):
            for k, v in (("revealed_late", "no"), ("changes", [])):
                if k not in r:
                    rep.fill(r, k, v, f"relation {i}")


# ------------------------------------------------------------------------------------ checks

def check_participant(p, parts, labels, orders, rep):
    pid = p.get("id")
    w = f"participant {pid}"
    for k in ("id", "name"):
        if not isinstance(p.get(k), str) or not p.get(k):
            rep.err(w, f"missing {k}")
    units = p.get("units")
    if not isinstance(units, list) or not units:
        rep.err(w, "units must be a non-empty list")
    elif labels and not set(units) <= labels:
        rep.err(w, f"units {sorted(set(units) - labels)} not among the work's units")
    elif not labels and units != [NA]:
        rep.err(w, "units must be [\"not_applicable\"] outside units")
    if "abstract" in p:
        check_value(rep, f"{w}.abstract", p.get("abstract"), "abstract")
        if p.get("abstract") == "idea":
            for k in ("claim", "polarity", "borne_out", "built_to_test"):
                if k not in p:
                    rep.err(w, f"idea without {k}")
                else:
                    check_value(rep, f"{w}.{k}", p[k], k)
            check_value(rep, f"{w}.decided_by", p.get("decided_by"), "decided_by", several=True)
            if p.get("borne_out") in ("no", "mixed") and set(as_list(p.get("decided_by"))) <= {NA}:
                rep.err(w, "borne_out no/mixed needs decided_by")
        for k in ("story_end", "changes", "kind"):
            if k in p:
                rep.err(w, f"an abstract participant has no {k}")
        return
    required = ("kind", "hybrid", "collectivity", "origin", "genetic_status", "variant_origin",
                "knows_origin", "mind", "life_stage", "sex", "gender", "expertise", "affiliation",
                "narrative_role", "story_end") + SCIENTIST_TRAITS + PORTRAYAL_TRAITS
    for k in required:
        if k not in p:
            rep.err(w, f"missing {k} (no default: write it)")
    for k in LIST_SLOTS_P:
        if k in p:
            check_value(rep, f"{w}.{k}", p[k], k, several=True)
    for k in ("hybrid", "collectivity", "origin", "variant_origin", "knows_origin", "mind", "life_stage",
              "sex", "gender", "affiliation") + SCIENTIST_TRAITS + PORTRAYAL_TRAITS:
        if k in p:
            check_value(rep, f"{w}.{k}", p[k], k)
    nr = p.get("narrative_role")
    if labels:
        if not isinstance(nr, list):
            rep.err(w, "in units, narrative_role is a list of {unit, value}")
        else:
            seen = set()
            for r in nr:
                if not isinstance(r, dict) or r.get("unit") not in labels:
                    rep.err(w, f"narrative_role entry {r!r}: unit not among the work's units")
                    continue
                seen.add(r["unit"])
                check_value(rep, f"{w}.narrative_role[{r['unit']}]", r.get("value"), "narrative_role")
            if isinstance(units, list) and set(units) - seen - {NA}:
                rep.err(w, f"no narrative_role for units {sorted(set(units) - seen)}")
    elif nr is not None:
        check_value(rep, f"{w}.narrative_role", nr, "narrative_role")
    statuses = set(as_list(p.get("genetic_status", [])))
    if statuses & {"disease_variant", "trait_variant"} and p.get("variant_origin") == NA:
        rep.err(w, "a variant needs variant_origin (inherited, new_mutation, induced, not_stated)")
    exp = set(as_list(p.get("expertise", [])))
    if not exp & {"scientist", "clinician"}:
        for t in SCIENTIST_TRAITS:
            if p.get(t, NA) not in (NA, NS):
                rep.err(w, f"{t} is for scientists and clinicians")
    tb = p.get("trait_basis", {})
    if not isinstance(tb, dict):
        rep.err(w, "trait_basis must be an object")
        tb = {}
    for t in PORTRAYAL_TRAITS:
        v = p.get(t)
        if v not in (None, NA, NS) and t not in tb:
            rep.err(w, f"{t} {v!r} needs trait_basis (plot or label)")
    for t, b in tb.items():
        if t not in PORTRAYAL_TRAITS:
            rep.err(w, f"trait_basis names {t!r}, not a portrayal trait")
        check_value(rep, f"{w}.trait_basis.{t}", b, "trait_basis")
        if b == "label" and not any("[" in str(e) for e in as_list(p.get("evidence", []))):
            rep.warn(w, f"{t} from a label: quote it with its source tag in evidence")
    changes = p.get("changes", [])
    if not isinstance(changes, list):
        rep.err(w, "changes must be a list")
        changes = []
    for c in changes:
        if not isinstance(c, dict) or not {"trait", "value", "after", "because_of"} <= set(c):
            rep.err(w, f"change {c!r}: needs trait, value, after, because_of")
            continue
        if c["after"] not in orders:
            rep.err(w, f"change of {c['trait']}: after {c['after']} is not an action")
        for b in as_list(c["because_of"]):
            if b not in orders and b not in ("development", NS):
                rep.err(w, f"change of {c['trait']}: because_of {b!r} is not an action, development or not_stated")


def check_story_end(p, actions, labels, rep):
    w = f"participant {p.get('id')}"
    se = p.get("story_end")
    if not isinstance(se, list):
        rep.err(w, "story_end must be a list")
        return
    units_seen = []
    for s in se:
        if not isinstance(s, dict) or set(s) != {"action", "fate"}:
            rep.err(w, f"story_end {s!r}: needs exactly action and fate")
            continue
        check_value(rep, f"{w}.story_end.fate", s["fate"], "fate")
        a = actions.get(s["action"])
        if a is None:
            rep.err(w, f"story_end action {s['action']} is not an action")
            continue
        ids = set(as_list(a.get("agents", []))) | {q.get("id") for q in a.get("patients", []) if isinstance(q, dict)}
        if p.get("id") not in ids:
            rep.err(w, f"not agent or patient of its story_end action {s['action']}")
        units_seen.append(a.get("unit", NA))
    if len(units_seen) != len(set(units_seen)):
        rep.err(w, "more than one story_end in one unit")


def check_action(a, parts, actions, labels, rep):
    o = a.get("order")
    w = f"action {o}"
    act, agency = a.get("act"), a.get("agency")
    for k in ("act", "agents", "agency", "patients", "evidence"):
        if k not in a:
            rep.err(w, f"missing {k} (no default: write it)")
    check_value(rep, f"{w}.act", act, "act")
    check_value(rep, f"{w}.agency", agency, "agency")
    for k in LIST_SLOTS_A:
        if k in a and not isinstance(a[k], list):
            rep.err(w, f"{k} must be a list")
    unit = a.get("unit", NA)
    if labels and unit not in labels:
        rep.err(w, f"unit {unit!r} is not among the work's units")
    if not labels and unit != NA:
        rep.err(w, f"unit {unit!r} but the work has no units")
    ok_ids = set(parts) | SENT | {"the_work", "contested"}
    for k in ("agents", "instigator", "beneficiary"):
        for x in as_list(a.get(k, [])):
            if x not in ok_ids:
                rep.err(w, f"{k} {x!r} is not a participant")
    agents = as_list(a.get("agents", []))
    if "the_work" in agents and act not in ("argue", "reveal"):
        rep.err(w, "the_work only argues or reveals")
    for c in as_list(a.get("caused_by", [])):
        if c not in actions:
            rep.err(w, f"caused_by {c!r} is not an action")
        elif c == o:
            rep.err(w, "caused_by itself")
    for k, voc in (("technique", "technique"), ("trait", "trait"), ("defies", "defies"),
                   ("purpose", "purpose"), ("motive", "motive")):
        if k in a:
            check_value(rep, f"{w}.{k}", a[k], voc, several=True)
        elif k in ("technique", "trait"):
            rep.err(w, f"missing {k}: a genetic act needs it written (a non-genetic one: not_applicable / none)")
        else:
            rep.err(w, f"missing {k} (no default for this agency: write it)")
    for k in ("by_heredity", "by_omission", "backstory", "revealed_late", "experimental"):
        check_value(rep, f"{w}.{k}", a.get(k), "yes_no")
    check_value(rep, f"{w}.success", a.get("success"), "success")
    for k, voc in (("stance", "stance"), ("expression", "expression")):
        if k not in a:
            rep.err(w, f"missing {k}: a choice on this act, write it")
        else:
            check_value(rep, f"{w}.{k}", a[k], voc)
    if act == "argue":
        if [t for t in as_list(a.get("technique", [])) if t != NA] or [t for t in as_list(a.get("trait", [])) if t != NONE]:
            rep.err(w, "an argue is never genetic: technique not_applicable, trait none")
    if act in GENETIC_ACTS:
        if set(as_list(a.get("technique", []))) <= {NA} and a.get("by_heredity") == "yes":
            rep.err(w, f"a {act} by_heredity is genetic: technique cannot be not_applicable")
        if a.get("expression") == NA and a.get("agency") not in NO_WILL:  # a virus or instinct predicts nothing
            rep.warn(w, f"expression not_applicable on a {act}: as_predicted, partly, contrary or not_shown?")
    if not is_genetic(a, parts) and act not in SPEECH:
        if [t for t in as_list(a.get("trait", [])) if t not in (NONE, NA)]:
            rep.warn(w, "trait on a non-genetic act (technique not_applicable): genetic after all?")
    if agency in ("nonvolitional", NONE, "instinctive"):
        for k in ("purpose", "beneficiary"):
            if [x for x in as_list(a.get(k, [])) if x != NA]:
                rep.err(w, f"{k} is not_applicable for agency {agency}")
        if a.get("success", NA) != NA:
            rep.err(w, f"success is not_applicable for agency {agency}")
    if agency == "instinctive" and as_list(a.get("motive", [])) != ["drive"]:
        rep.warn(w, "an instinctive agent's motive is drive")
    if agency in NO_WILL and [x for x in as_list(a.get("defies", [])) if x != NA]:
        rep.err(w, f"defies is not_applicable for agency {agency}")
    if a.get("by_omission") == "yes" and agency != "intentional":
        rep.warn(w, "by_omission yes without an intentional agent")
    # patients
    pats = a.get("patients", [])
    if not isinstance(pats, list):
        return
    topics = 0
    for i, q in enumerate(pats):
        pw = f"{w}.patients[{i}]"
        if not isinstance(q, dict):
            rep.err(pw, "must be an object")
            continue
        pid, role = q.get("id"), q.get("role")
        if pid not in parts:
            rep.err(pw, f"{pid!r} is not a participant")
        check_value(rep, f"{pw}.role", role, "role")
        topics += role == "topic"
        if "consent" not in q:
            rep.err(pw, "missing consent: write it (not_stated when the dossier is silent)")
        else:
            check_value(rep, f"{pw}.consent", q["consent"], "consent")
            if q["consent"] != NA and (role in CONSENT_NA_ROLES or act in CONSENT_NA_ACTS
                                       or "abstract" in parts.get(pid, {})):
                rep.err(pw, f"consent is not_applicable for a {role} or on a {act} (sheet §5.6)")
        if "abstract" in parts.get(pid, {}) and q.get("outcomes"):
            rep.err(pw, "an abstract participant has no outcomes")
        outs = q.get("outcomes", [])
        if not isinstance(outs, list):
            rep.err(pw, "outcomes must be a list")
            continue
        for j, out in enumerate(outs):
            ow = f"{pw}.outcomes[{j}]"
            if not isinstance(out, dict):
                rep.err(ow, "must be an object")
                continue
            check_value(rep, f"{ow}.domain", out.get("domain"), "domain")
            check_value(rep, f"{ow}.valence", out.get("valence"), "valence")
            if "foresight" not in out:
                rep.err(ow, "missing foresight: write it for an intentional agent")
            else:
                check_value(rep, f"{ow}.foresight", out["foresight"], "foresight")
                if agency in NO_WILL and out["foresight"] != NA:
                    rep.err(ow, f"foresight is not_applicable for agency {agency}")
            if "after" in out and out["after"] not in actions:
                rep.err(ow, f"after {out['after']!r} is not an action")
            if role == "product" and out.get("valence") in ("harm", "benefit"):
                rep.warn(ow, "a product's outcomes are built-in conditions, valence none unless shown suffered or welcomed")
    if act in SPEECH and topics != 1:
        rep.err(w, f"a {act} has exactly one topic (has {topics})")
    if act in ("create", "transmit") and not any(isinstance(q, dict) and q.get("role") == "product" for q in pats):
        rep.warn(w, f"a {act} with no product")
    if not isinstance(a.get("evidence"), str) or not a.get("evidence", "").strip():
        rep.err(w, "evidence must quote the dossier sentence")
    for e in a.get("evidence_extra", []) if isinstance(a.get("evidence_extra"), list) else []:
        if not isinstance(e, dict) or not {"slot", "quote"} <= set(e):
            rep.err(w, f"evidence_extra {e!r}: needs slot and quote")


def check_relation(r, i, parts, actions, rep):
    w = f"relation {i}"
    for k in ("a", "b"):
        if r.get(k) not in parts:
            rep.err(w, f"{k} {r.get(k)!r} is not a participant")
    check_value(rep, f"{w}.relation", r.get("relation"), "relation")
    check_value(rep, f"{w}.known_at_start", r.get("known_at_start"), "known_at_start")
    check_value(rep, f"{w}.revealed_late", r.get("revealed_late"), "yes_no")
    changes = r.get("changes", [])
    if not isinstance(changes, list):
        rep.err(w, "changes must be a list")
        changes = []
    for c in changes:
        if not isinstance(c, dict) or c.get("status") not in V["status"]:
            rep.err(w, f"change {c!r}: needs status begins or ends")
            continue
        if c.get("after") not in actions:
            rep.err(w, f"change: after {c.get('after')!r} is not an action")
        for b in as_list(c.get("because_of", NS)):
            if b not in actions and b not in ("development", NS):
                rep.err(w, f"change: because_of {b!r} is not an action")
    if not isinstance(r.get("evidence"), str) or not r.get("evidence", "").strip():
        rep.err(w, "evidence must quote the dossier sentence")


def check_context(data, parts, rep):
    ctx = data.get("context")
    if not isinstance(ctx, dict):
        rep.err("context", "missing or not an object")
        return
    for k in CONTEXT_KEYS:
        if k not in ctx:
            rep.err("context", f"missing {k}")
            continue
        v = ctx[k]
        if k in ("regime", "access") and isinstance(v, list):
            for s in v:
                if not isinstance(s, dict) or s.get("society") not in parts:
                    rep.err(f"context.{k}", f"{s!r}: per society, {{society: participant id, value}}")
                else:
                    check_value(rep, f"context.{k}[{s['society']}]", s.get("value"), k)
        else:
            check_value(rep, f"context.{k}", v, k, several=k in ("register", "social_axis"))
    if ctx.get("regime") == "natural_only" and ctx.get("access") not in (NA, None):
        rep.err("context.access", "not_applicable when regime is natural_only")
    for k in ctx:
        if k not in CONTEXT_KEYS:
            rep.warn("context", f"{k} is not a context facet (dropped from the facts?)")


def validate_facts(data, rep, imdb_id=None):
    """All checks on a (filled) facts file. Returns nothing; fills `rep`."""
    if not isinstance(data, dict):
        rep.err("$", "not a JSON object")
        return
    for p in find_nulls(data):
        rep.err(p, "null (use none, not_stated, not_applicable or [])")
    for k in TOP_KEYS:
        if k not in data:
            rep.err("$", f"missing {k}")
    if imdb_id and data.get("imdb_id") != imdb_id:
        rep.err("$", f"imdb_id {data.get('imdb_id')!r} does not match the file name {imdb_id}")
    if not isinstance(data.get("central_conflict"), str) or not data.get("central_conflict", "").strip():
        rep.err("$", "central_conflict must be one sentence")
    units = data.get("units", [])
    labels = set()
    for u in units if isinstance(units, list) else []:
        if not isinstance(u, dict) or not u.get("label") or not u.get("central_conflict"):
            rep.err("units", f"{u!r}: needs label, kind, central_conflict")
            continue
        if u["label"] in labels:
            rep.err("units", f"duplicate label {u['label']!r}")
        labels.add(u["label"])
        check_value(rep, f"unit {u['label']}.kind", u.get("kind"), "unit_kind")
    parts, actions = {}, {}
    for p in data.get("participants", []):
        if not isinstance(p, dict):
            rep.err("participants", f"{p!r} is not an object")
            continue
        if p.get("id") in parts or p.get("id") in SENT | {"the_work", "contested"}:
            rep.err("participants", f"id {p.get('id')!r} duplicated or reserved")
        parts[p.get("id")] = p
    for a in data.get("actions", []):
        if not isinstance(a, dict) or not isinstance(a.get("order"), int) or isinstance(a.get("order"), bool):
            rep.err("actions", f"action without an integer order: {str(a)[:80]}")
            continue
        if a["order"] in actions:
            rep.err("actions", f"duplicate order {a['order']}")
        actions[a["order"]] = a
    orders = set(actions)
    for p in parts.values():
        check_participant(p, parts, labels, orders, rep)
        if "abstract" not in p:
            check_story_end(p, actions, labels, rep)
    for a in actions.values():
        check_action(a, parts, actions, labels, rep)
    used = set()
    for a in actions.values():
        used.update(as_list(a.get("agents", [])), as_list(a.get("instigator", [])), as_list(a.get("beneficiary", [])))
        used.update(q.get("id") for q in a.get("patients", []) if isinstance(q, dict))
    for i, r in enumerate(data.get("relations", [])):
        if isinstance(r, dict):
            check_relation(r, i, parts, actions, rep)
            used.update((r.get("a"), r.get("b")))
        else:
            rep.err(f"relation {i}", "not an object")
    for pid, p in parts.items():
        if pid not in used and not (p.get("abstract") == "idea" and p.get("built_to_test") == "yes") \
                and not (p.get("abstract") == "practice"):
            rep.warn(f"participant {pid}", "in no action or relation (§4: leave out)")
    if labels:
        for pid, p in parts.items():
            pu = set(as_list(p.get("units", [])))
            for a in actions.values():
                ids = set(as_list(a.get("agents", []))) | {q.get("id") for q in a.get("patients", []) if isinstance(q, dict)}
                if pid in ids and a.get("unit") not in pu:
                    rep.err(f"participant {pid}", f"in action {a['order']} of unit {a.get('unit')!r}, not in its units")
                    break
    check_context(data, parts, rep)
    check_value(rep, "coding_basis", data.get("coding_basis"), "coding_basis")
    if data.get("coding_basis") == "anthology" and actions:
        rep.err("coding_basis", "anthology: context only, no actions")
    for k, keys in (("amendments", {"field", "problem", "quote", "replacement"}),
                    ("proposals", {"slot", "term", "definition", "why"}),
                    ("doubts", {"where", "chosen", "alternative", "why"})):
        items = data.get(k, [])
        if not isinstance(items, list):
            rep.err(k, "must be a list")
            items = []
        for x in items:
            if not isinstance(x, dict) or not keys <= set(x):
                rep.err(k, f"{str(x)[:80]}: needs {', '.join(sorted(keys))}")


# --------------------------------------------------------------------------------------- run

def process(path: Path, fill: bool) -> Report:
    rep = Report(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        rep.err("$", f"invalid JSON: {exc}")
        return rep
    imdb_id = path.name.split(".")[0]
    if fill and isinstance(data, dict):
        filled = copy.deepcopy(data)
        fill_defaults(filled, rep)
        validate_facts(filled, rep, imdb_id)
        if rep.filled:
            path.write_text(json.dumps(filled, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    else:
        validate_facts(data, rep, imdb_id)
    return rep


def collect(paths: list[str], pattern: str) -> list[Path]:
    out = []
    for p in map(Path, paths):
        out += sorted(p.glob(pattern)) if p.is_dir() else [p]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("kind", choices=["facts"])
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--fill", action="store_true", help="write the defaults left out into the files")
    ap.add_argument("--report", help="write errors, warnings and filled slots per file as JSON")
    ap.add_argument("-q", "--quiet", action="store_true", help="errors only")
    args = ap.parse_args(argv)
    files = collect(args.paths, "*.facts.json")
    if not files:
        print("no files", file=sys.stderr)
        return 1
    reports = [process(f, args.fill) for f in files]
    n_err = 0
    for r in reports:
        n_err += bool(r.errors)
        status = "ERRORS" if r.errors else "ok"
        print(f"{r.path}: {status} ({len(r.errors)} errors, {len(r.warnings)} warnings, {len(r.filled)} filled)")
        for e in r.errors:
            print(f"  error: {e}")
        if not args.quiet:
            for x in r.warnings:
                print(f"  warning: {x}")
    if args.report:
        Path(args.report).write_text(json.dumps({r.path: r.as_dict() for r in reports}, indent=1,
                                                ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(files)} files, {n_err} with errors")
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
