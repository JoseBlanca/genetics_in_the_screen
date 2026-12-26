"""Shared logic for the judgements derivations of sheets A and B (pass 3).

Read by derive_A.py, derive_B.py and compare_judgements.py. The rules follow
`sheets/A/judgements_format.md` §4 and `sheets/B/judgements_format.md` §3, and
`3_judgements.md` §14.5-§15.4 where a table is ambiguous. Where the sources are silent the
value is `flagged` and a line goes to the curator's list; no rule is invented.

Inputs: a coder's `<id>.judgements.json`, the work's fact coding (path in works.json) and its
settled conflict entries (`conflicts/<id>.conflicts.json`).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from story_fields import FIELDS, NO_FIELD, Field, check_field_names, list_driving_fields  # noqa: E402

ROOT = HERE.parents[3]
TRIALS = ROOT / "runs/codification/trials/judgements"  # defaults: the 21-work trial; callers set these
WORKS_JSON = TRIALS / "works.json"
CONFLICTS_DIR = TRIALS / "conflicts"
DEFAULT_SCOPE = TRIALS / "scope_groups.json"   # optional {"tt…": ["genetics", "nature_nurture", …]}

NA = "not_applicable"
SENTINELS = {"none", "not_stated", "not_applicable", "unknown", ""}
JUDGEMENT_VALUES = ("endorsed", "condemned", "contested", "unmarked")
SOURCES = ("carried", "overridden", "judged")
ELEMENTS = ("action", "participant", "relation")
READING_VALUES = ("positive", "negative", "mixed", "neutral")
OUTCOME_VALUES = ("positive", "negative", "mixed", "neutral", NA)
YES_NO = ("yes", "no")
FATE_VALUES = ("yes", "no", "unmarked")
WMU_VALUES = ("nature", "nurture", "luck", "will", "together", "open")
GENETIC_ACTS = {"create", "transmit", "modify"}
PRODUCT_ORIGINS = {"assisted", "selected", "cloned", "engineered", "altered", "assembled"}  # altered: curator, 2026-12-20

# research_purpose classes (A D9, B D12; 3_judgements §15.4)
PURPOSE_CLASS = {
    "heal": "benevolent", "protect": "benevolent", "relieve": "benevolent", "contain": "benevolent",
    "punish": "revenge",
    "spectacle": "commercial", "spare_parts": "commercial", "food": "commercial",
    "labour": "commercial", "material": "commercial",
    "control": "power", "mastery": "power",
    "know": "curiosity",
    "bond": "personal", "reproduce": "personal", "replicate": "personal",
    "shape_heredity": "ideological",
}
MOTIVE_CLASS = {
    "compassion": "benevolent", "cruelty": "malevolent", "redress": "revenge", "wealth": "commercial",
    "power": "power", "curiosity": "curiosity", "ambition": "curiosity", "love": "personal",
    "belief": "ideological",
}
CLASSES = ("benevolent", "military", "malevolent", "revenge", "commercial", "power", "curiosity",
           "personal", "ideological")
CLASS_VALENCE = {"benevolent": "positive", "commercial": "negative", "malevolent": "negative",
                 "power": "negative", "curiosity": "neutral", "personal": "neutral"}
BY_JUDGEMENT = {"military", "revenge", "ideological"}
JUDGEMENT_TO_VALENCE = {"endorsed": "positive", "condemned": "negative", "contested": "mixed"}
FRAMING = {"endorsed": "hero", "condemned": "villain", "contested": "ambivalent", "unmarked": "neutral"}
AFFILIATION = {"civil_government": "government", "medical_institution": "medical",
               "independent": "independent", NA: "independent", "family": "other", "community": "other"}
CONFIDENCE = {"complete": "high", "anthology": "medium", "minor": "medium", "thin": "low"}
NATURE_NURTURE = {"nature": "nature", "nurture": "nurture", "luck": "luck", "will": "will",
                  "together": "both", "not_nature": "not_nature", "none": NA, "open": NA}


def as_list(x):
    if isinstance(x, list):
        return x
    if x is None:
        return []
    return [x]


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def find_nulls(obj, path="$"):
    """Paths of every null in a JSON value (the no-null policy)."""
    out = []
    if obj is None:
        out.append(path)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            out.extend(find_nulls(v, f"{path}.{k}"))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.extend(find_nulls(v, f"{path}[{i}]"))
    return out


def norm_ref(element, ref):
    """Action refs as int, others as str (coders may write "3" for an action)."""
    if element == "action":
        if isinstance(ref, bool):
            return ref
        if isinstance(ref, int):
            return ref
        if isinstance(ref, str) and ref.strip().lstrip("-").isdigit():
            return int(ref.strip())
        return ref
    return ref if isinstance(ref, str) else str(ref)


def ref_label(element, ref, unit=NA):
    s = f"{element} {ref}"
    return s if unit == NA else f"{s} [{unit}]"


def entry_key(e):
    return (e.get("code"), e.get("conflict"))


# --------------------------------------------------------------------------------------------
# Inputs


class Facts:
    def __init__(self, data: dict):
        self.data = data
        self.parts = {p["id"]: p for p in data.get("participants", []) if isinstance(p, dict) and "id" in p}
        self.actions = {}
        for a in data.get("actions", []):
            if isinstance(a, dict) and "order" in a:
                if a.get("act") == "argue":  # never genetic (curator, 2026-12-16)
                    a = {**a, "technique": ["not_applicable"], "trait": ["none"]}
                self.actions[a["order"]] = a
        self.relations = set()
        for r in data.get("relations", []):
            if isinstance(r, dict):
                self.relations.add(f"{r.get('a')} {r.get('relation')} {r.get('b')}")
        self.coding_basis = data.get("coding_basis", "not_stated")

    def is_abstract(self, pid):
        p = self.parts.get(pid, {})
        return "abstract" in p and p.get("abstract") not in SENTINELS

    def expertise(self, pid):
        return as_list(self.parts.get(pid, {}).get("expertise"))

    def affiliation(self, pid):
        return as_list(self.parts.get(pid, {}).get("affiliation"))

    def origin(self, pid):
        return self.parts.get(pid, {}).get("origin", "not_stated")

    def story_place(self, order):
        """An action added in a revision keeps a high number; `placed_after` says where it belongs."""
        after = self.actions.get(order, {}).get("placed_after")
        return (order,) if after is None else (*self.story_place(after), order)

    def origin_at(self, pid, order):
        """The origin when the action happens: a being altered in the story counts as altered
        from then on (facts.md §4.1)."""
        value = self.origin(pid)
        for c in as_list(self.parts.get(pid, {}).get("changes")):
            if c.get("trait") == "origin" and self.story_place(c["after"]) < self.story_place(order):
                value = c["value"]
        return value

    def unit_of(self, a):
        return a.get("unit", NA)

    def unit_actions(self, unit):
        if unit == NA:
            return list(self.actions.values())
        return [a for a in self.actions.values() if self.unit_of(a) == unit]

    def units(self):
        return {self.unit_of(a) for a in self.actions.values()}

    @staticmethod
    def is_genetic(a):
        """2_facts.md §2.4. The coder's `technique` already encodes the computed status
        (`not_applicable` on every non-genetic action, a value, `none` or `not_stated` on a
        genetic one), so it is read together with the explicit rules. An `argue` is never
        genetic (curator, 2026-12-16)."""
        if a.get("act") == "argue":
            return False
        if a.get("by_heredity") == "yes":
            return True
        tech = [t for t in as_list(a.get("technique")) if t != NA]
        if tech:
            return True
        if a.get("act") in GENETIC_ACTS:
            # a create/transmit/modify coded `not_applicable` is ordinary IVF or ordinary medicine
            # (curator, 2026-12-18); with no technique at all it stays genetic
            return "technique" not in a
        if a.get("act") in ("discover", "reveal", "conceal"):
            traits = [t for t in as_list(a.get("trait")) if t not in ("none", NA)]
            # trait not_stated on a reveal: the coder judged it a genetic fact
            return bool(traits)
        return False

    def driving_fields(self, unit):
        """The fields that drive the unit's story (the whole work's: not_applicable)."""
        return list_driving_fields(self.data, unit)

    def all_driving_fields(self, units):
        return tuple(f for f in FIELDS if any(f in self.driving_fields(u) for u in units))

    def participants_in(self, unit):
        acts = self.unit_actions(unit)
        ids = set()
        for a in acts:
            ids.update(x for x in as_list(a.get("agents")) if isinstance(x, str))
            ids.update(x for x in as_list(a.get("instigator")) if isinstance(x, str))
            ids.update(x for x in as_list(a.get("beneficiary")) if isinstance(x, str))
            for p in as_list(a.get("patients")):
                if isinstance(p, dict):
                    ids.add(p.get("id"))
        return {i for i in ids if i in self.parts}

    def narrative_roles(self, pid, unit=None):
        """Roles at the start and after changes. In a series coded in units the facts sheet gives
        `narrative_role` as a list of {"unit", "value"}: the unit's value, or every unit's."""
        p = self.parts.get(pid, {})
        given = list(as_list(p.get("narrative_role")))
        for c in as_list(p.get("changes")):
            if isinstance(c, dict) and c.get("trait") == "narrative_role":
                # in a series in units, a change counts only in the unit of the act it follows
                after = self.actions.get(c.get("after"), {})
                if unit in (None, NA) or after.get("unit", NA) in (NA, unit):
                    given += as_list(c.get("value"))
        roles = set()
        for r in given:
            if not isinstance(r, dict):
                roles.add(r)
            elif unit in (None, NA) or r.get("unit") == unit:
                roles.add(r.get("value"))
        return roles

    def minimum_set(self, unit):
        """The part of J §8.3 a script can find: protagonists, antagonists, and their acts that
        harm another participant."""
        in_unit = self.participants_in(unit) if unit != NA else set(self.parts)
        pa = {pid for pid in in_unit if self.narrative_roles(pid, unit) & {"protagonist", "antagonist"}}
        acts = []
        for a in self.unit_actions(unit):
            agents = set(as_list(a.get("agents")))
            if not agents & pa:
                continue
            for p in as_list(a.get("patients")):
                if not isinstance(p, dict) or p.get("id") in agents:
                    continue
                if any(isinstance(o, dict) and o.get("valence") == "harm" for o in as_list(p.get("outcomes"))):
                    acts.append(a["order"])
                    break
        return sorted(pa), acts


class Conflicts:
    def __init__(self, data: dict):
        self.data = data
        self.entries = [e for e in data.get("entries", []) if isinstance(e, dict)]

    def find(self, ref):
        if not isinstance(ref, dict):
            return None
        for e in self.entries:
            if e.get("code") == ref.get("code") and e.get("conflict") == ref.get("conflict"):
                return e
        return None

    def of_unit(self, unit):
        return [e for e in self.entries if e.get("unit", NA) == unit]


def family(entry):
    code = entry.get("code", "")
    for f in ("MV", "NV", "MT", "WK", "AC"):
        if code.startswith(f):
            return f
    return "?"


def other_cited(entry):
    """The entry's cited items in the shared shape {pole_1, pole_2, violation} (lists of ids and
    "A relation B" strings). Reads the adjudicated format (`other.cited`) and sheet B's own format
    (`other.pole_cites`: one {relations, abstract} per pole; MV/NV `other.cites`)."""
    other = entry.get("other", {}) or {}
    cited = other.get("cited")
    if isinstance(cited, dict):
        return cited
    out = {}
    pc = other.get("pole_cites")
    if isinstance(pc, list):
        for i, c in enumerate(pc[:2]):
            if isinstance(c, dict):
                out[f"pole_{i + 1}"] = list(as_list(c.get("relations"))) + list(as_list(c.get("abstract")))
    cs = other.get("cites")
    if isinstance(cs, dict):
        out["violation"] = list(as_list(cs.get("relations"))) + list(as_list(cs.get("abstract")))
    return out


def pole_items(pole, idx, entry, element, with_cited=True):
    """Does pole `idx` (0, 1) of the entry cite this element?"""
    cited = other_cited(entry)
    cited_list = cited.get(f"pole_{idx + 1}", []) if isinstance(cited, dict) else []
    out = set()
    if element == "action":
        out.update(norm_ref("action", x) for x in as_list(pole.get("acts")))
    elif element == "participant":
        out.update(as_list(pole.get("bearers")))
        if with_cited:
            out.update(x for x in as_list(cited_list) if isinstance(x, str) and len(x.split()) == 1)
    elif element == "relation":
        if with_cited:
            out.update(x for x in as_list(cited_list) if isinstance(x, str) and len(x.split()) == 3)
    return out


def entry_cites(entry, element, ref):
    """Broad: anything the entry names (acts, poles, violator, victims, cited items)."""
    fam = family(entry)
    if element == "action":
        if ref in {norm_ref("action", x) for x in as_list(entry.get("acts"))}:
            return True
    if element == "participant":
        if ref in as_list(entry.get("violator")) or ref in as_list(entry.get("victims")):
            return True
    for i, pole in enumerate(as_list(entry.get("poles"))):
        if isinstance(pole, dict) and ref in pole_items(pole, i, entry, element):
            return True
    cited = other_cited(entry)
    if isinstance(cited, dict) and fam in ("MV", "NV"):
        if ref in as_list(cited.get("violation")):
            return True
    return False


def mv_redeemed(entry, pid):
    other = entry.get("other", {}) or {}
    if other.get("outcome") == "redeemed":
        return True
    outs = other.get("outcomes", {})
    return isinstance(outs, dict) and outs.get(pid) == "redeemed"


def carried_value(entry, element, ref, sheet):
    """What one entry carries to one element (J §9; sheet A §4, sheet B §4).
    Returns a judgement value, None (carries nothing), or "no_rule" (a case the tables leave
    open: an element on both ways of a WK in sheet B, or an act or cited item on both poles of a
    WK in sheet A)."""
    fam = family(entry)
    if fam == "MV":
        if element == "action" and ref in {norm_ref("action", x) for x in as_list(entry.get("acts"))}:
            return "condemned"
        if element == "participant" and ref in as_list(entry.get("violator")):
            return None if mv_redeemed(entry, ref) else "condemned"
        return None
    if fam not in ("MT", "WK"):
        return None
    poles = [p for p in as_list(entry.get("poles")) if isinstance(p, dict)]
    with_cited = not (sheet == "B" and fam == "WK")
    on = [i for i, p in enumerate(poles) if ref in pole_items(p, i, entry, element, with_cited)]
    if not on:
        return None
    answer = entry.get("answer")
    if len(on) > 1:
        bearer = element == "participant" and all(ref in as_list(poles[i].get("bearers")) for i in on)
        if sheet == "B" and fam == "MT" and answer in ("pole_1", "pole_2") and not bearer:
            return None                 # cited on both poles of a decided MT: judged from the facts (2026-12-22)
        if fam == "MT" or (sheet == "A" and element == "participant"):
            return "contested"          # an element on both poles of an MT (B: a bearer, or the work undecided)
        return "no_rule"                # WK (B): a bearer, act or cited item on both ways
    if answer == "no_ending":
        return None
    if answer in ("pole_1", "pole_2"):
        return "endorsed" if on[0] == int(answer[-1]) - 1 else "contested"
    if answer in ("open", "compromise", "tragic"):
        return "contested"
    return "no_rule"


def carried_by_entries(conflicts, element, ref, unit, sheet, only=None):
    """{entry_key: value} for the entries of the unit that carry something to the element."""
    out = {}
    entries = conflicts.of_unit(unit) if only is None else only
    for e in entries:
        v = carried_value(e, element, ref, sheet)
        if v is not None:
            out[entry_key(e)] = v
    return out


def load_scope(path=None):
    p = Path(path) if path else DEFAULT_SCOPE
    if p.exists():
        return load_json(p)
    return None


def work_inputs(imdb_id, works=None):
    works = works or load_json(WORKS_JSON)
    w = works["works"].get(imdb_id)
    if w is None:
        raise KeyError(f"{imdb_id} not in works.json")
    facts = Facts(load_json(ROOT / w["facts"]))
    cpath = CONFLICTS_DIR / f"{imdb_id}.conflicts.json"
    conflicts = Conflicts(load_json(cpath)) if cpath.exists() else Conflicts({"entries": []})
    return facts, conflicts


# --------------------------------------------------------------------------------------------
# Validation shared by both formats


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def as_dict(self):
        return {"errors": self.errors, "warnings": self.warnings}


def check_enum(rep, where, value, allowed):
    if value not in allowed:
        rep.err(f"{where}: {value!r} not in {list(allowed)}")


def check_ref_exists(rep, where, element, ref, facts):
    if element == "action":
        if ref not in facts.actions:
            rep.err(f"{where}: action {ref!r} not in the facts")
    elif element == "participant":
        if ref not in facts.parts:
            rep.err(f"{where}: participant {ref!r} not in the facts")
    elif element == "relation":
        if ref not in facts.relations:
            rep.err(f"{where}: relation {ref!r} not in the facts")


def check_evidence(rep, where, ev, facts):
    if not isinstance(ev, dict):
        rep.err(f"{where}: evidence is not an object")
        return {"actions": [], "relations": [], "dossier": []}
    for k in ("actions", "relations", "dossier"):
        if k not in ev:
            rep.err(f"{where}: evidence.{k} missing")
        elif not isinstance(ev[k], list):
            rep.err(f"{where}: evidence.{k} is not a list")
    for o in as_list(ev.get("actions")):
        if norm_ref("action", o) not in facts.actions:
            rep.err(f"{where}: evidence action {o!r} not in the facts")
    for r in as_list(ev.get("relations")):
        if r not in facts.relations:
            rep.err(f"{where}: evidence relation {r!r} not in the facts")
    if len(as_list(ev.get("dossier"))) > 1:
        rep.warn(f"{where}: more than one dossier quote")
    return ev


def check_entries_exist(rep, where, entries, conflicts):
    found = []
    if not isinstance(entries, list):
        rep.err(f"{where}: entries is not a list")
        return found
    for r in entries:
        e = conflicts.find(r)
        if e is None:
            rep.err(f"{where}: entry {r!r} not in the conflicts file")
        else:
            found.append(e)
    return found


def check_carry(rep, where, j, conflicts, facts, sheet, strict):
    """Check a judgement's source against the carry-over tables. `strict`: report as errors
    (sheet B lists this check), else as warnings (sheet A checks only that the entry exists and
    cites the element)."""
    say = rep.err if strict else rep.warn
    element, ref, unit = j["element"], j["ref"], j.get("unit", NA)
    named = check_entries_exist(rep, where, j.get("entries", []), conflicts)
    source = j.get("source")
    if source in ("carried", "overridden"):
        if not named:
            rep.err(f"{where}: {source} with no entry")
        for e in named:
            if not entry_cites(e, element, ref):
                rep.err(f"{where}: entry {e.get('code')} '{e.get('conflict')}' does not cite {element} {ref}")
        carried = {entry_key(e): carried_value(e, element, ref, sheet) for e in named}
        vals = {v for v in carried.values() if v not in (None,)}
        if any(v == "no_rule" for v in carried.values()):
            say(f"{where}: the carry-over table has no rule for this element in a named entry "
                f"(one item on both poles, or a WK bearer of both ways); should be judged")
        vals.discard("no_rule")
        if any(v is None for v in carried.values()):
            say(f"{where}: a named entry carries nothing to {element} {ref} by the table")
        if len(vals) > 1:
            say(f"{where}: named entries carry different values {sorted(vals)}: a clash, should be judged")
        expected = next(iter(vals)) if len(vals) == 1 else None
        if source == "carried" and expected and j.get("value") != expected:
            say(f"{where}: carried value {j.get('value')!r} but the entries carry {expected!r}")
        if source == "overridden":
            if expected and j.get("carried_value") != expected:
                say(f"{where}: carried_value {j.get('carried_value')!r} but the entries carry {expected!r}")
            if j.get("carried_value") == j.get("value"):
                rep.err(f"{where}: overridden to the value it carried")
    all_carry = carried_by_entries(conflicts, element, ref, unit, sheet)
    all_vals = {v for v in all_carry.values() if v != "no_rule"}
    if source == "judged" and not j.get("entries") and len(all_vals) == 1:
        rep.warn(f"{where}: judged, but entries carry {next(iter(all_vals))!r} to it "
                 f"({', '.join(k[0] for k in all_carry)}): should be carried or overridden")
    if source in ("carried", "overridden") and len(all_vals) > 1:
        say(f"{where}: entries of the unit carry different values {sorted(all_vals)} "
            f"({', '.join(k[0] for k in all_carry)}): a clash, should be judged")


def check_minimum_set(rep, judged_keys, facts, units, strict):
    say = rep.err if strict and facts.coding_basis != "minor" else rep.warn
    for unit in units:
        parts, acts = facts.minimum_set(unit)
        for pid in parts:
            if ("participant", pid, unit) not in judged_keys:
                say(f"minimum set: participant {pid} (protagonist/antagonist) not judged in unit {unit}")
        for o in acts:
            if ("action", o, unit) not in judged_keys:
                say(f"minimum set: action {o} (a protagonist's or antagonist's harming act) not judged in unit {unit}")


def check_units(rep, data, facts):
    units = data.get("units", [])
    labels = []
    if not isinstance(units, list):
        rep.err("units is not a list")
        return [NA], {}
    kinds = {}
    for i, u in enumerate(units):
        if not isinstance(u, dict) or "label" not in u:
            rep.err(f"units[{i}]: not an object with a label")
            continue
        labels.append(u["label"])
        kinds[u["label"]] = u.get("kind", "not_stated")
        check_enum(rep, f"units[{i}].kind", u.get("kind"), ("arc", "episode"))
    fact_units = facts.units() - {NA}
    if labels:
        for lab in labels:
            if lab not in fact_units:
                rep.err(f"unit {lab!r} not among the facts' units {sorted(fact_units)}")
        for fu in fact_units - set(labels):
            # a unit left out takes the values of its fields with it
            driving = facts.driving_fields(fu)
            report = rep.err if driving else rep.warn
            report(f"facts unit {fu!r} not listed in units" + (f"; it is driven by {', '.join(driving)}" if driving else ""))
        return labels, kinds
    if fact_units:
        rep.warn(f"facts are coded in units {sorted(fact_units)} but units is []")
    return [NA], {}


def is_split_by_medicine(first, second):
    """Whether two records of one person are the healer's and the researcher's: the only fields judged apart
    in a person (the curator, 2026-12-26)."""
    first, second = set(first), set(second)
    return not first & second and any(
        Field.MEDICAL in one and Field.MEDICAL_RESEARCH in other for one, other in ((first, second), (second, first)))


def is_split_person(rows, pid, unit):
    """Whether a person has two records in a unit, the healer's and the researcher's."""
    return sum(isinstance(r, dict) and r.get("participant") == pid and r.get("unit", NA) == unit for r in rows) > 1


def list_entries_of_activity(row, entries, facts, flags):
    """The conflict entries that count for one of the two records of a person: those with an act of its fields. One
    whose acts are neither treating nor research counts for both, and is flagged."""
    kept, medicine = [], {Field.MEDICAL, Field.MEDICAL_RESEARCH}
    pid = row.get("participant")
    for e in entries:
        acts = [*as_list(e.get("acts")), *(o for p in as_list(e.get("poles")) if isinstance(p, dict)
                                           for o in as_list(p.get("acts")))]
        fields = {f for o in acts for f in as_list(facts.actions.get(norm_ref("action", o), {}).get("field"))}
        if fields & set(as_list(row.get("fields"))):
            kept.append(e)
        elif not fields & medicine:
            kept.append(e)
            if ethics_signals(pid, [e], "B"):
                flags.append(f"scientist_ethics {pid}: {e.get('code')} ({e.get('conflict')}) has acts of neither "
                             "treating nor research; counted for both")
    return kept


def check_scientists(rep, data, facts, units, key="repents_after"):
    sci = data.get("scientists", [])
    if not isinstance(sci, list):
        rep.err("scientists is not a list")
        return []
    listed = {}
    rows = []
    for i, s in enumerate(sci):
        where = f"scientists[{i}]"
        if not isinstance(s, dict):
            rep.err(f"{where}: not an object")
            continue
        pid = s.get("participant")
        check_ref_exists(rep, where, "participant", pid, facts)
        if pid in facts.parts and not set(facts.expertise(pid)) & {"scientist", "clinician"} \
                and not any(pid in practitioner_acts(facts, s.get("unit", NA), f)
                            for f in facts.driving_fields(s.get("unit", NA))):
            rep.warn(f"{where}: {pid} is neither a scientist or clinician nor a practitioner")
        unit = s.get("unit", NA)
        if unit not in units:
            rep.err(f"{where}: unit {unit!r} not a unit of the file")
        check_enum(rep, f"{where}.weighs_people_first", s.get("weighs_people_first"), ("yes", "no", "not_shown", NA))
        fields = s.get("fields")
        if not isinstance(fields, list) or not fields:
            rep.err(f"{where}: fields must be a list of fields, or [\"none\"]")
        else:
            for f in fields:
                if f != NO_FIELD:
                    check_field(rep, where, f, facts.driving_fields(unit))
            for e in check_field_names(fields):
                rep.err(f"{where}: {e}")
            if (fields == [NO_FIELD]) != (s.get("weighs_people_first") == NA):
                rep.err(f"{where}: fields none goes with weighs_people_first not_applicable, and only with it")
        both = {Field.MEDICAL, Field.MEDICAL_RESEARCH}
        if both <= set(as_list(fields)):
            rep.err(f"{where}: medical and medical_research go in two records")
        if is_split_person(sci, pid, unit):
            check_enum(rep, f"{where}.presented", s.get("presented"), JUDGEMENT_VALUES)
        elif "presented" in s:
            rep.err(f"{where}: presented is only for a person with two records")
        t = s.get(key)
        if t != "none" and norm_ref("action", t) not in facts.actions:
            rep.err(f"{where}.{key}: {t!r} is neither none nor an action order")
        check_evidence(rep, where, s.get("evidence", {}), facts)
        before = listed.setdefault((pid, unit), [])
        if before and not (len(before) == 1 and is_split_by_medicine(before[0], as_list(fields))):
            rep.err(f"{where}: {pid} twice in one unit (one record, with all its fields; only medical and "
                    "medical_research may be in two records, with no field in both)")
        before.append(as_list(fields))
        rows.append(s)
    for pid, p in facts.parts.items():
        if set(facts.expertise(pid)) & {"scientist", "clinician"}:
            if not any(lp == pid for lp, _ in listed):
                rep.err(f"scientists: {pid} ({p.get('name', '')}) has expertise scientist/clinician and is not listed")
    return rows


def check_fates(rep, data, facts, conflicts, units):
    fates = data.get("fates", [])
    if not isinstance(fates, list):
        rep.err("fates is not a list")
        return
    for i, f in enumerate(fates):
        where = f"fates[{i}]"
        if not isinstance(f, dict):
            rep.err(f"{where}: not an object")
            continue
        check_ref_exists(rep, where, "participant", f.get("participant"), facts)
        if f.get("unit", NA) not in units:
            rep.err(f"{where}: unit {f.get('unit')!r} not a unit of the file")
        if norm_ref("action", f.get("ending_action")) not in facts.actions:
            rep.err(f"{where}: ending_action {f.get('ending_action')!r} not in the facts")
        check_enum(rep, f"{where}.fate_earned", f.get("fate_earned"), FATE_VALUES)
        check_enum(rep, f"{where}.fate_just", f.get("fate_just"), FATE_VALUES)
        check_entries_exist(rep, where, f.get("entries", []), conflicts)
        check_evidence(rep, where, f.get("evidence", {}), facts)


def check_changes(rep, where, changes, facts):
    if not isinstance(changes, list):
        rep.err(f"{where}: changes is not a list")
        return
    for k, c in enumerate(changes):
        if not isinstance(c, dict):
            rep.err(f"{where}.changes[{k}]: not an object")
            continue
        check_enum(rep, f"{where}.changes[{k}].value", c.get("value"), JUDGEMENT_VALUES)
        if norm_ref("action", c.get("after")) not in facts.actions:
            rep.err(f"{where}.changes[{k}].after: {c.get('after')!r} not in the facts")
        for b in as_list(c.get("because_of")):
            if b in ("development", "not_stated"):
                continue
            if norm_ref("action", b) not in facts.actions:
                rep.err(f"{where}.changes[{k}].because_of: {b!r} not in the facts")


def check_top(rep, data, imdb_id, keys):
    for p in find_nulls(data):
        rep.err(f"null at {p}")
    for k in keys:
        if k not in data:
            rep.err(f"missing top-level key {k!r}")
    if data.get("imdb_id") != imdb_id:
        rep.err(f"imdb_id {data.get('imdb_id')!r} does not match the file name {imdb_id}")


def check_field(rep, where, field, driving):
    """A value about a field: one that drives the story, or none when no field does."""
    if field in (driving or (NO_FIELD,)):
        return True
    rep.err(f"{where}: field {field!r} does not drive the story ({', '.join(driving) or 'no field does'})")
    return False


def check_outcomes(rep, data, driving):
    """`intervention_outcome`: one per field that drives the work. {field: value}"""
    rows = data.get("intervention_outcome")
    if not isinstance(rows, list):
        rep.err("intervention_outcome is not a list")
        return {}
    out = {}
    for i, r in enumerate(rows):
        where = f"intervention_outcome[{i}]"
        if not isinstance(r, dict):
            rep.err(f"{where}: not an object")
            continue
        f = r.get("field")
        if not check_field(rep, where, f, driving):
            continue
        if f in out:
            rep.err(f"{where}: {f} twice")
            continue
        check_enum(rep, f"{where}.value", r.get("value"), OUTCOME_VALUES if driving else (NA,))
        if not r.get("reason") or r.get("reason") == "none":
            rep.warn(f"{where} without a reason")
        out[f] = r.get("value")
    for f in driving or (NO_FIELD,):
        if f not in out:
            rep.err(f"intervention_outcome: none for {f}")
    return out


def check_readings(rep, data, units, facts):
    """The coder's portrayal judgement of each field that drives a unit; in a series, whole-entry ones
    (unit not_applicable) may be given too. {(unit, field): value}"""
    rows = data.get("portrayal")
    if not isinstance(rows, list):
        rep.err("portrayal is not a list")
        return {}
    out = {}
    for i, r in enumerate(rows):
        where = f"portrayal[{i}]"
        if not isinstance(r, dict):
            rep.err(f"{where}: not an object")
            continue
        u, f = r.get("unit", NA), r.get("field")
        if u != NA and u not in units:
            rep.err(f"{where}: unit {u!r} not a unit of the file")
            continue
        driving = facts.driving_fields(u) if u in units else facts.all_driving_fields(units)
        if not check_field(rep, where, f, driving):
            continue
        if (u, f) in out:
            rep.err(f"{where}: {f} twice" + ("" if u == NA else f" in unit {u!r}"))
            continue
        check_enum(rep, f"{where}.value", r.get("value"), READING_VALUES if driving else (NA,))
        out[u, f] = r.get("value")
    for u in units:
        for f in facts.driving_fields(u) or (NO_FIELD,):
            if (u, f) not in out:
                rep.err(f"portrayal: none for {f}" + ("" if u == NA else f" in unit {u!r}"))
    return out


# --------------------------------------------------------------------------------------------
# Derivations shared by both formats


def portrayal(judged, facts):
    """J §14.5 (A D1-D3, B D1-D4). `judged`: list of dicts with element, ref, value, direction
    (int or None). Participants enter with their recorded (starting) value."""
    tiers = {1: [0, 0, []], 2: [0, 0, []], 3: [0, 0, []]}
    contributions = []
    for j in judged:
        d = j.get("direction")
        if d not in (1, -1):
            continue
        el = j["element"]
        if el == "action":
            tier = 1
        elif el == "participant":
            tier = 2 if facts.is_abstract(j["ref"]) else 3
        else:
            continue
        v = j["value"]
        pos = neg = 0
        if v == "endorsed":
            pos, neg = (1, 0) if d == 1 else (0, 1)
        elif v == "condemned":
            pos, neg = (0, 1) if d == 1 else (1, 0)
        elif v == "contested":
            pos, neg = 1, 1
        else:
            continue
        tiers[tier][0] += pos
        tiers[tier][1] += neg
        tiers[tier][2].append(j["ref"])
        contributions.append({"element": el, "ref": j["ref"], "unit": j.get("unit", NA), "tier": tier,
                              "value": v, "direction": d, "pos": pos, "neg": neg})
    for t in (1, 2, 3):
        p, n, els = tiers[t]
        if p + n > 0:
            if min(p, n) >= (p + n) / 3:
                val = "mixed"
            elif p > n:
                val = "positive"
            else:
                val = "negative"
            return val, {"tier": t, "pos": p, "neg": n, "elements": els}, contributions, tiers
    return "neutral", {"tier": "none", "pos": 0, "neg": 0, "elements": []}, contributions, tiers


def vote(values):
    """Series pooling (F Units; A D5, B D20)."""
    pn = [v for v in values if v in ("positive", "negative")]
    if pn:
        p, n = pn.count("positive"), pn.count("negative")
        if min(p, n) >= (p + n) / 3:
            return "mixed"
        return "positive" if p > n else "negative"
    return "mixed" if "mixed" in values else "neutral"


def pool_units(unit_values, kinds, flags):
    """Each arc one vote; all episodes pooled into one vote by the same rule."""
    votes, episodes = [], []
    for u, v in unit_values.items():
        k = kinds.get(u)
        if k == "episode":
            episodes.append(v)
        else:
            if k != "arc":
                flags.append(f"unit {u!r} has no kind arc/episode: counted as an arc")
            votes.append(v)
    if episodes:
        votes.append(vote(episodes))
    return vote(votes)


def what_makes_us(entries, flag_none_central):
    """A D6 / B D6 (J §15.1). Returns (value, flag or None)."""
    h1 = [e for e in entries if e.get("code") == "AC-H1"]
    if not h1:
        return "none", None
    vals = {e.get("borne_out") for e in h1}
    if len(vals) == 1:
        return vals.pop(), None
    central = [e for e in h1 if e.get("centrality") == "central"]
    cvals = {e.get("borne_out") for e in central}
    if len(central) >= 1 and len(cvals) == 1:
        return cvals.pop(), None
    if len(central) > 1:
        return "open", None
    if flag_none_central:
        return "flagged", "what_makes_us: AC-H1 entries differ and none is central (A D6)"
    return "open", None


def identity_direction_A(entry):
    bo = entry.get("borne_out")
    if bo == "open":
        return "open"
    if bo not in ("pole_1", "pole_2"):
        return "invalid"
    poles = as_list(entry.get("poles"))
    i = int(bo[-1]) - 1
    if i >= len(poles) or not isinstance(poles[i], dict):
        return "invalid"
    v = poles[i].get("value")
    return {"person": "person", "mind": "person", "thing": "origin", "body": "origin"}.get(v, "invalid")


def identity_direction_B(entry):
    bo = entry.get("borne_out")
    return {"pole_2": "person", "pole_1": "origin", "open": "open"}.get(bo, "invalid")


def identity_stance(entries, sheet):
    """A D7 / B D7 (J §15.2). Returns (value, flags)."""
    flags = []
    if sheet == "A":
        sel = [e for e in entries if e.get("code") in ("AC-G1", "AC-G2")
               and (e.get("other", {}) or {}).get("situation") in ("made", "copy")]
        dirf = identity_direction_A
    else:
        sel = [e for e in entries if (e.get("code") == "AC-G1" and (e.get("other", {}) or {}).get("situation") == "made")
               or (e.get("code") == "AC-G2" and (e.get("other", {}) or {}).get("situation") == "copy")]
        dirf = identity_direction_B
    if not sel:
        return "unmarked", flags
    dirs = [(e, dirf(e)) for e in sel]
    for e, d in dirs:
        if d == "invalid":
            flags.append(f"identity_stance: {e.get('code')} '{e.get('conflict')}' borne_out {e.get('borne_out')!r} maps to no direction")
    dirs = [(e, d) for e, d in dirs if d != "invalid"]
    if not dirs:
        return "flagged", flags
    if any(d == "open" for _, d in dirs):
        return "contested", flags
    ds = {d for _, d in dirs}
    if len(ds) == 1:
        return ("person_defines" if ds.pop() == "person" else "origin_defines"), flags
    central = [(e, d) for e, d in dirs if e.get("centrality") == "central"]
    if len(central) == 1:
        return ("person_defines" if central[0][1] == "person" else "origin_defines"), flags
    if len(central) > 1:
        return "contested", flags
    if sheet == "A":
        flags.append("identity_stance: AC-G1/G2 entries in opposite directions, none central (A D7)")
        return "flagged", flags
    return "contested", flags


def ethics_signals(pid, entries, sheet):
    """J §15.3 signals per entry: [(entry, 'conflicted'|'indifferent')]."""
    out = []
    for e in entries:
        fam = family(e)
        other = e.get("other", {}) or {}
        dilemma_fams = ("MT",)  # J §15.3: moral tensions only
        if fam in dilemma_fams and e.get("mode") == "dilemma":
            poles = [p for p in as_list(e.get("poles")) if isinstance(p, dict)]
            if len(poles) >= 2 and all(pid in as_list(p.get("bearers")) for p in poles[:2]):
                out.append((e, "conflicted"))
        if fam == "MV" and pid in as_list(e.get("violator")):
            if other.get("torn") == "yes":
                out.append((e, "conflicted"))
            elif other.get("torn") == "no":
                out.append((e, "indifferent"))
    return out


def scientist_ethics(row, entries, sheet, turn_key, practitioners=None):
    """A D8 / B D8. Returns (value, changes, flags).

    Only scientists and clinicians who do genetic work (practitioners) are rated;
    the rest are not_applicable (curator, judgements round 1)."""
    pid = row.get("participant")
    if practitioners is not None and pid not in practitioners:
        return "not_applicable", [], []
    turn = row.get(turn_key, "none")
    turn = turn if turn == "none" else norm_ref("action", turn)
    flags = []
    sig = ethics_signals(pid, entries, sheet)
    kinds = {k for _, k in sig}
    redeemed = [e for e in entries if family(e) == "MV" and pid in as_list(e.get("violator")) and mv_redeemed(e, pid)]
    if redeemed and turn == "none":
        flags.append(f"scientist_ethics {pid}: an MV redeemed ({redeemed[0].get('code')}) but {turn_key} is none")
    changes = []

    def with_turn():
        ch = {"value": "conflicted", "after": turn}
        if sheet == "A":
            ch["because_of"] = [turn]
        return "indifferent", [ch]

    if kinds == {"conflicted"}:
        value = "conflicted"
    elif kinds == {"indifferent"}:
        value = "indifferent"
        if turn != "none":
            value, changes = with_turn()
    elif kinds == {"conflicted", "indifferent"}:
        if turn != "none":
            value, changes = with_turn()
        else:
            ck = {k for e, k in sig if e.get("centrality") == "central"}
            value = ck.pop() if len(ck) == 1 else "conflicted"
    else:
        value = "scrupulous" if row.get("weighs_people_first") == "yes" else "unmarked"
    if turn != "none" and "indifferent" not in kinds:
        flags.append(f"scientist_ethics {pid}: {turn_key} {turn} recorded but no violation (torn: no) in the entries; not used")
    return value, changes, flags


def declined_help(a):
    """A help declined (facts sheet §5.2): a `care` or `free` the agent refuses, success `stopped`,
    not done because of heredity. Refusing a gene therapy does not make one a practitioner
    (curator, 2026-12-16); a refusal by heredity (the dean of Bedtime for Bonzo) still does."""
    return (a.get("act") in ("care", "free") and a.get("success") == "stopped"
            and a.get("by_heredity") != "yes")


def practitioner_acts(facts, unit, field):
    """{pid: {"agent": [actions], "instigator": [actions]}} over the unit's actions of a field. A help
    declined is left out in genetics only: in the other fields deciding to withhold a treatment is an
    intervention (judgements sheet §9)."""
    out = {}
    for a in facts.unit_actions(unit):
        if field not in as_list(a.get("field")) or (field == Field.GENETIC and declined_help(a)):
            continue
        for pid in as_list(a.get("agents")):
            if pid in facts.parts:
                out.setdefault(pid, {"agent": [], "instigator": []})["agent"].append(a)
        for pid in as_list(a.get("instigator")):
            if pid in facts.parts:
                out.setdefault(pid, {"agent": [], "instigator": []})["instigator"].append(a)
    return out


def act_classes(a, affiliation):
    cls = set()
    for p in as_list(a.get("purpose")):
        if p == "weapon":
            cls.add("military" if "military" in affiliation else "malevolent")
        elif p in PURPOSE_CLASS:
            cls.add(PURPOSE_CLASS[p])
    for m in as_list(a.get("motive")):
        if m in MOTIVE_CLASS:
            cls.add(MOTIVE_CLASS[m])
    return cls


def central_acts(entries):
    """Orders cited (MV acts, pole acts) by a central entry."""
    out = {}
    for e in entries:
        if e.get("centrality") != "central":
            continue
        orders = {norm_ref("action", x) for x in as_list(e.get("acts"))}
        for p in as_list(e.get("poles")):
            if isinstance(p, dict):
                orders.update(norm_ref("action", x) for x in as_list(p.get("acts")))
        for o in orders:
            out.setdefault(o, []).append(e)
    return out


def map_affiliation(affs):
    vals = [AFFILIATION.get(a, a) for a in affs] or ["independent"]
    return vals[0] if len(vals) == 1 else vals


def acts_judgement(acts, jvals, unit):
    vals = [jvals.get(("action", a["order"], unit)) for a in acts]
    vals = [v for v in vals if v is not None]
    if not vals:
        return "flagged", "not judged"
    s = set(vals)
    if len(s) > 1:
        return "flagged", f"judged differently ({sorted(s)})"
    v = s.pop()
    if v == "unmarked":
        return "flagged", "judged unmarked"
    return JUDGEMENT_TO_VALENCE[v], None


def load_works():
    return load_json(WORKS_JSON)


def round_works(works, n):
    ids = list(works.get("anchors", [])) + list(works.get(f"round{n}", []))
    seen, out = set(), []
    for i in ids:
        if i not in seen:
            seen.add(i)
            out.append(i)
    return out


def run_folder(folder, derive_file, suffix, scope_path=None, write=True):
    """Validate and derive every `<id>.judgements.json` in a coder folder. Never stops on a bad
    file. Returns {imdb_id: {"errors", "warnings", "derived"|absent}}."""
    folder = Path(folder)
    works = load_works()
    scope = load_scope(scope_path)
    results = {}
    for path in sorted(folder.glob("*.judgements.json")):
        imdb_id = path.name.split(".")[0]
        try:
            data = load_json(path)
        except Exception as exc:  # malformed JSON
            results[imdb_id] = {"errors": [f"cannot read JSON: {exc}"], "warnings": []}
            continue
        try:
            facts, conflicts = work_inputs(imdb_id, works)
        except Exception as exc:
            results[imdb_id] = {"errors": [f"cannot load the work's inputs: {exc}"], "warnings": []}
            continue
        try:
            groups = None if scope is None else scope.get(imdb_id)
            derived, rep = derive_file(data, imdb_id, facts, conflicts, groups)
        except Exception as exc:
            import traceback
            results[imdb_id] = {"errors": [f"derivation failed: {exc.__class__.__name__}: {exc}",
                                           traceback.format_exc(limit=3)], "warnings": []}
            continue
        results[imdb_id] = rep.as_dict()
        results[imdb_id]["derived"] = derived
        if write:
            out = folder / f"{imdb_id}.derived.json"
            with open(out, "w", encoding="utf-8") as fh:
                json.dump(derived, fh, indent=1, ensure_ascii=False)
                fh.write("\n")
    if write:
        rep_path = folder / f"derive_report_{suffix}.json"
        with open(rep_path, "w", encoding="utf-8") as fh:
            json.dump({k: {"errors": v["errors"], "warnings": v["warnings"]} for k, v in results.items()},
                      fh, indent=1, ensure_ascii=False)
            fh.write("\n")
    return results


def print_results(results, folder):
    print(f"{folder}: {len(results)} file(s)")
    for imdb_id, r in results.items():
        status = "derived" if "derived" in r else "NOT derived"
        print(f"  {imdb_id}: {len(r['errors'])} error(s), {len(r['warnings'])} warning(s); {status}")
        for e in r["errors"]:
            print(f"    ERROR {e}")
        for w in r["warnings"]:
            print(f"    warn  {w}")
