"""Compute elemental tensions from a fact coding and a value judgement analysis.

The rules were written before the pilot (frozen at commit c215afe) and revised after the pilot's
comparison was recorded (pilot/results.md; curator, 2026-12-11). pilot/tension_rules.md describes
them in words; this script is authoritative. Since the revision the computed tensions are a check
on the tension analysts' direct reading, which is the measurement (4_analysis.md §3): they tie the
analysts' tensions to coded facts and flag tensions the analysts may have missed. The revised rules
are to be tested on the validation set before they are revised again.

Usage:
    uv run agents/codification/pilot/compute_tensions.py <coder_dir> [<coder_dir> ...] --out <dir>

For each <id>.facts.json (with its <id>.judgements.json, if present) in each coder dir, writes
<out>/<coder>/<id>.computed.json and a summary <out>/summary.csv.
"""

import argparse
import csv
import json
from pathlib import Path

SELF_MOTIVES = {"wealth", "power", "ambition", "pleasure", "self_preservation"}
OTHER_MOTIVES = {"compassion", "obligation"}
GENETIC_ACTS = {"create", "transmit", "prevent", "modify"}
KNOWLEDGE_ACTS = {"discover", "reveal", "conceal"}
NOT_AGREED = {"overridden", "deceived", "unaware", "coerced", "no_one"}
KIN = {"genetic_parent_of", "rearing_parent_of", "genetic_sibling_of", "rearing_sibling_of",
       "partner_of", "twin_of", "close_to"}
SENTINELS = {"none", "not_stated", "not_applicable"}
RESIST_ACTS = {"free", "damage", "reject", "halt", "argue", "reveal", "conceal"}
TENSIONS = ["1.1", "1.2", "1.2.1", "1.3", "1.4", "1.5", "2.1", "2.1.1", "2.2", "2.3", "2.3.1",
            "2.4", "2.5", "2.6", "2.7", "2.8", "3", "4.1", "4.2", "5.1", "5.2", "5.3", "5.4",
            "5.5", "5.6", "6", "7.1", "7.2", "7.3"]


def as_list(value):
    if isinstance(value, list):
        return value
    if value in (None, "", "none", "not_stated", "not_applicable"):
        return []
    return [value]


def is_yes(value):
    return value == "yes" or value is True


class Work:
    def __init__(self, facts, judgements):
        self.facts = facts
        self.parts = {p["id"]: p for p in facts.get("participants", [])}
        self.actions = sorted(facts.get("actions", []), key=lambda a: a.get("order", 0))
        self.by_order = {a.get("order"): a for a in self.actions}
        self.relations = facts.get("relations", [])
        self.context = facts.get("context", {})
        self.jud = {}
        self.fate = {}
        if judgements:
            for j in judgements.get("judgements", []):
                self.jud[(j.get("element"), str(j.get("ref")))] = j.get("judgement", "not_judged")
            for f in judgements.get("fate_earned", []):
                self.fate[(f.get("participant"), str(f.get("action")))] = f.get("fate_earned")

    # ---- participants
    def part(self, pid):
        return self.parts.get(pid, {})

    def collectivity(self, pid):
        return self.part(pid).get("collectivity", "single")

    def roles(self, pid):
        return as_list(self.part(pid).get("narrative_role"))

    def related(self, a, b, kinds):
        for r in self.relations:
            if r.get("relation") in kinds and {r.get("a"), r.get("b")} == {a, b}:
                return True
        return False

    def superiors(self, pid):
        return {r.get("b") for r in self.relations
                if r.get("a") == pid and r.get("relation") in ("works_under", "member_of")}

    # ---- actions
    def agents(self, a):
        return [x for x in as_list(a.get("agents")) if x in self.parts]

    def patients(self, a):
        return a.get("patients", []) or []

    def patient_ids(self, a):
        return [p.get("id") for p in self.patients(a)]

    def intentional(self, a):
        return a.get("agency", "intentional") == "intentional"

    def genetic(self, a):
        if a.get("act") in GENETIC_ACTS:
            return True
        if a.get("act") in KNOWLEDGE_ACTS and as_list(a.get("trait")):
            return True
        return is_yes(a.get("by_heredity"))

    def harms(self, a, foresight=None):
        out = []
        for p in self.patients(a):
            for o in p.get("outcomes", []) or []:
                if o.get("valence") == "harm" and (foresight is None or o.get("foresight") in foresight):
                    out.append((p.get("id"), o))
        return out

    def harm_to_others(self, a, foresight=None):
        ags = set(self.agents(a)) | set(as_list(a.get("beneficiary")))
        return [(pid, o) for pid, o in self.harms(a, foresight) if pid not in ags]

    def self_harm(self, a, foresight=None):
        ags = set(self.agents(a))
        return [(pid, o) for pid, o in self.harms(a, foresight) if pid in ags]

    def purposes(self, a):
        return set(as_list(a.get("purpose")))

    def motives(self, a):
        return set(as_list(a.get("motive")))

    def defies(self, a):
        # pilot fix: a list such as ["none"] is not a defiance
        return set(as_list(a.get("defies"))) - SENTINELS

    def topics(self, a):
        return [p.get("id") for p in self.patients(a) if p.get("role") == "topic"]

    def descendants(self, order):
        """Actions caused, directly or not, by the action with this order."""
        found, frontier = set(), {order}
        while frontier:
            nxt = set()
            for a in self.actions:
                if a.get("order") in found:
                    continue
                if set(as_list(a.get("caused_by"))) & frontier:
                    nxt.add(a.get("order"))
            found |= nxt
            frontier = nxt
        return [self.by_order[o] for o in sorted(found) if o in self.by_order]

    def ideas(self):
        return [p for p in self.parts.values() if p.get("abstract") == "idea"]

    def products(self):
        """(product id, maker ids, create action) for intentional creations of beings."""
        out = []
        for a in self.actions:
            if a.get("act") == "create" and self.intentional(a):
                makers = set(self.agents(a)) | set(x for x in as_list(a.get("instigator")) if x in self.parts)
                for p in self.patients(a):
                    if p.get("role") == "product" and "thing" not in as_list(self.part(p.get("id")).get("kind")):
                        out.append((p.get("id"), makers, a))
        return out

    # ---- judgements
    def j_action(self, a):
        return self.jud.get(("action", str(a.get("order"))), "not_judged")

    def j_part(self, pid):
        return self.jud.get(("participant", str(pid)), "not_judged")

    def harmed_by(self, pid, before=None):
        """Agents of earlier actions that harmed pid."""
        out = set()
        for a in self.actions:
            if before is not None and a.get("order", 0) >= before:
                continue
            if any(x == pid for x, _ in self.harms(a)):
                out |= set(self.agents(a))
        return out

    def changed(self, pid, trait=None):
        return [c for c in self.part(pid).get("changes", []) or [] if trait is None or c.get("trait") == trait]

    def died(self, pid):
        for a in self.actions:
            for p in self.patients(a):
                if p.get("id") == pid and any(o.get("domain") == "life" and o.get("valence") == "harm"
                                              for o in p.get("outcomes", []) or []):
                    return True
        return False


class Finding:
    """Evidence for one tension in one work."""

    def __init__(self, tension):
        self.tension = tension
        self.first = []  # (kind, ref, note): elements carrying the first pole
        self.second = []
        self.at_stake = []  # (pole, note): how the uncarried pole's good is at stake
        self.answer_override = None
        self.notes = []

    def add(self, pole, kind, ref, note):
        (self.first if pole == "first" else self.second).append((kind, ref, note))

    def present(self):
        carried_first, carried_second = bool(self.first), bool(self.second)
        stake_first = carried_first or any(p == "first" for p, _ in self.at_stake)
        stake_second = carried_second or any(p == "second" for p, _ in self.at_stake)
        return (carried_first or carried_second) and stake_first and stake_second


def bearers(work, elements):
    out = set()
    for kind, ref, _ in elements:
        if kind == "action" and ref in work.by_order:
            out |= set(work.agents(work.by_order[ref]))
        elif kind == "participant":
            out.add(ref)
    return out


def mode_of(work, f):
    b1, b2 = bearers(work, f.first), bearers(work, f.second)
    torn = False
    for pid in b1 | b2:
        p = work.part(pid)
        if p.get("attitude_to_own_work") in ("doubting", "regretful"):
            torn = True
        for c in p.get("changes", []) or []:
            if c.get("trait") == "attitude_to_own_work":
                torn = True
    if b1 & b2:
        return "dilemma"
    if b1 and b2:
        return "opposition" if not torn else "dilemma"
    if torn:
        return "dilemma"
    # pilot revision: a harmed character who resists, flees, fights back or argues carries its pole
    carried = f.first or f.second
    bearers_c = b1 | b2
    harmed = set()
    for kind, ref, _ in carried:
        if kind == "action" and ref in work.by_order:
            harmed |= {pid for pid, _ in work.harm_to_others(work.by_order[ref])}
    harmed = {h for h in harmed if "abstract" not in work.part(h) and work.part(h).get("mind") in ("person", "contested")}
    for a in work.actions:
        if set(work.agents(a)) & harmed and work.intentional(a) and (
                (a.get("act") in RESIST_ACTS and set(work.patient_ids(a)) & bearers_c)
                or "evade" in work.purposes(a) or (a.get("act") == "argue")):
            return "opposition"
    return "implicit"


def answer_of(work, f):
    if f.answer_override:
        return f.answer_override
    support = {"first": 0, "second": 0}
    contested = 0
    for pole, elements in (("first", f.first), ("second", f.second)):
        other = "second" if pole == "first" else "first"
        for kind, ref, _ in elements:
            j = work.j_action(work.by_order[ref]) if kind == "action" and ref in work.by_order else (
                work.j_part(ref) if kind == "participant" else "not_judged")
            if j == "endorsed":
                support[pole] += 1
            elif j == "condemned":
                support[other] += 1
            elif j == "contested":
                contested += 1
    b1, b2 = bearers(work, f.first), bearers(work, f.second)
    if b1 and b2 and any(work.died(x) for x in b1) and any(work.died(x) for x in b2):
        return {"answer": "tragic", "answer_pole": "not_applicable", "support": support}
    if support["first"] and support["second"]:
        ans, pole = "compromise", "not_applicable"
    elif support["first"]:
        ans, pole = "pole", "first"
    elif support["second"]:
        ans, pole = "pole", "second"
    elif contested:
        ans, pole = "open", "not_applicable"
    else:
        # pilot revision: no `undetermined`; fall back on the fates of the bearers
        d1 = b1 and any(work.died(x) for x in b1)
        d2 = b2 and any(work.died(x) for x in b2)
        if d1 and not d2:
            ans, pole = "pole", "second"
        elif d2 and not d1:
            ans, pole = "pole", "first"
        else:
            ans, pole = "open", "not_applicable"
        support = {**support, "fallback": "fates"}
    return {"answer": ans, "answer_pole": pole, "support": support}


# ---------------------------------------------------------------- the rules, one per tension

def t1_1(w):
    f = Finding("1.1")
    power = [a for a in w.actions if w.genetic(a) and w.intentional(a)
             and (w.purposes(a) & {"know", "mastery", "heal", "enhance"} or a.get("act") in ("create", "modify"))]
    for a in power:
        f.add("second", "action", a.get("order"), "intentional genetic act of making, knowing or healing")
        # pilot revision: a rule defied to heal or to know is 7.2 (urgency), not hubris
        if w.defies(a) & {"warning", "ban"} and (a.get("act") in ("create", "modify") or w.purposes(a) & {"mastery", "enhance"}) \
                and not w.purposes(a) & {"heal"}:
            f.at_stake.append(("first", f"action {a.get('order')} defies {sorted(w.defies(a) & {'warning', 'ban'})}"))
        made = {p.get("id") for p in w.patients(a) if p.get("role") == "product"}
        if w.harm_to_others(a):
            f.at_stake.append(("first", f"harm to others in action {a.get('order')} itself"))
        for d in w.descendants(a.get("order")):
            # pilot revision: only harm done by what the act made or released, not any later harm
            if w.harm_to_others(d) and (set(w.agents(d)) & made or d.get("act") == "free"):
                f.at_stake.append(("first", f"harm to others in action {d.get('order')}, by what action {a.get('order')} made"))
                break
    for idea in w.ideas():
        if idea.get("claim") == "natural_order" and idea.get("polarity") == "asserts":
            f.add("first", "participant", idea["id"], "idea: meddling with heredity is wrong or uncontrollable")
    for a in w.actions:
        if a.get("act") == "argue":
            for t in w.topics(a):
                if w.part(t).get("claim") == "natural_order":
                    pole = "first" if (a.get("stance") == "for") == (w.part(t).get("polarity") == "asserts") else "second"
                    f.add(pole, "action", a.get("order"), "argues about meddling with heredity")
    return f


def t1_2(w):
    f = Finding("1.2")
    for a in w.actions:
        if not w.intentional(a):
            continue
        if "replicate" in w.purposes(a) or ("mastery" in w.purposes(a) and w.genetic(a)) or (
                "self_preservation" in w.motives(a) and w.genetic(a)):
            f.add("second", "action", a.get("order"), "refusing death: copying, resurrecting, prolonging")
            if a.get("success") == "stopped":
                f.add("first", "action", a.get("order"), "the attempt declined or stopped")
            for d in w.descendants(a.get("order")):
                if w.harms(d):
                    f.at_stake.append(("first", f"harms follow in action {d.get('order')}"))
                    break
    for r in w.relations:
        # pilot revision: a copy of a living person is 5.3, not mortality
        if r.get("relation") == "continues" and w.died(r.get("b")):
            f.add("second", "participant", r.get("a"), f"{r.get('a')} stands for the dead {r.get('b')}")
            f.at_stake.append(("first", "a copy stands for the dead"))
    return f


def t1_2_1(w):
    f = Finding("1.2.1")
    for a in w.actions:
        if "relieve" in w.purposes(a) and (set(w.agents(a)) & set(w.patient_ids(a))
                                          or set(w.agents(a)) & set(as_list(a.get("beneficiary")))):
            f.add("second", "action", a.get("order"), "ends or seeks to end one's own suffering")
            f.at_stake.append(("first", "the person's own life"))
    for a in w.actions:
        if a.get("act") == "argue" and f.second:
            targets = set(w.patient_ids(a))
            if targets & bearers(w, f.second) and a.get("stance") == "against":
                f.add("first", "action", a.get("order"), "argues against it")
    return f


def t1_3(w):
    f = Finding("1.3")
    regime = w.context.get("regime")
    if isinstance(regime, list) and len(regime) > 1:
        f.at_stake.append(("first", "contrasted societies"))
    for a in w.actions:
        if w.collectivity(w.agents(a)[0] if w.agents(a) else "") == "organisation" and (
                w.purposes(a) & {"control", "shape_heredity"}) and any(
                w.collectivity(p) in ("population", "group") for p in w.patient_ids(a)):
            f.add("first", "action", a.get("order"), "an organisation shapes a population by design")
    designers = bearers(w, f.first)
    for a in w.actions:
        if set(w.patient_ids(a)) & designers and a.get("act") in ("free", "damage", "reject", "halt", "argue"):
            f.add("second", "action", a.get("order"), "acts against the designed order")
        elif w.defies(a) & {"ban"} and "evade" in w.purposes(a):
            f.add("second", "action", a.get("order"), "evades the order's rules")
    return f


def t1_4(w):
    f = Finding("1.4")
    for a in w.actions:
        if (a.get("act") == "prevent" or (a.get("act") == "create" and "selection" in as_list(a.get("technique")))
                or (a.get("act") == "rule" and is_yes(a.get("by_heredity")))) and (
                w.purposes(a) & {"heal", "enhance", "shape_heredity"}):
            f.add("first", "action", a.get("order"), "removing or selecting against imperfection")
            if a.get("success") == "stopped":
                f.add("second", "action", a.get("order"), "selection or prevention declined")
            for pid, _ in w.harms(a):
                if "disease_variant" in as_list(w.part(pid).get("genetic_status")):
                    f.at_stake.append(("second", f"a carrier harmed in action {a.get('order')}"))
    for a in w.actions:
        if a.get("act") in ("accept", "care") and is_yes(a.get("by_heredity")) and any(
                "disease_variant" in as_list(w.part(p).get("genetic_status")) for p in w.patient_ids(a)):
            f.add("second", "action", a.get("order"), "accepts or cares for a carrier as such")
    return f


def t1_5(w):
    f = Finding("1.5")
    mixed = {pid for pid, p in w.parts.items() if is_yes(p.get("hybrid")) or len(
        [k for k in as_list(p.get("kind")) if k not in ("thing", "environment")]) > 1}
    for pid in mixed:
        f.add("second", "participant", pid, "a mixed or hybrid being")
    for a in w.actions:
        if set(w.patient_ids(a)) & mixed and a.get("act") in ("damage", "reject", "confine", "prevent"):
            f.add("first", "action", a.get("order"), "the hybrid destroyed, rejected or confined")
    for idea in w.ideas():
        if idea.get("claim") in ("natural_order", "group") and idea.get("polarity") == "asserts" and mixed:
            f.add("first", "participant", idea["id"], "idea of purity or of the order of kinds")
    return f


def t2_1(w):
    f = Finding("2.1")
    for a in w.actions:
        if not w.intentional(a):
            continue
        own = w.motives(a) & SELF_MOTIVES or ("love" in w.motives(a))
        if own:
            # pilot revision: harming one's own attacker (self-defence, defending one's own) is not selfishness
            mine = set(w.agents(a)) | set(as_list(a.get("beneficiary")))
            attackers = set().union(*[w.harmed_by(x, a.get("order")) for x in mine]) if mine else set()
            hurt = [(pid, o) for pid, o in w.harm_to_others(a) if pid not in attackers]
            if hurt or is_yes(a.get("by_omission")):
                f.add("first", "action", a.get("order"), f"for one's own or one's own people ({sorted(w.motives(a))})")
                f.at_stake.append(("second", f"others harmed in action {a.get('order')}"))
        if w.motives(a) & OTHER_MOTIVES and not (set(as_list(a.get("beneficiary"))) <= set(w.agents(a))):
            if w.self_harm(a) or w.harms(a) or f.first:
                f.add("second", "action", a.get("order"), "for the welfare of others")
    return f


def t2_1_1(w):
    f = Finding("2.1.1")
    for a in w.actions:
        if not w.intentional(a):
            continue
        own_side = set(w.agents(a)) | set(as_list(a.get("instigator")))
        benefit_own = (set(as_list(a.get("beneficiary"))) and set(as_list(a.get("beneficiary"))) <= own_side) or (
            w.motives(a) & SELF_MOTIVES)
        if a.get("act") in ("use", "damage", "confine") and benefit_own:
            for p in w.patients(a):
                if p.get("id") in own_side:
                    continue
                if p.get("consent") in NOT_AGREED or a.get("act") == "damage":
                    if any(o.get("valence") == "harm" and o.get("foresight") in ("intended", "foreseen")
                           for o in p.get("outcomes", []) or []):
                        f.add("first", "action", a.get("order"), f"uses or harms {p.get('id')} for its own ends")
                        f.at_stake.append(("second", f"{p.get('id')} used as a means"))
        if a.get("act") in ("care", "free") and a.get("success") == "stopped" and w.motives(a) & SELF_MOTIVES:
            f.add("first", "action", a.get("order"), "help declined, for its own sake")
            f.at_stake.append(("second", "someone left in peril"))
    return f


def t2_2(w):
    f = Finding("2.2")
    # pilot revision: a maker is not such an authority (2.4); a ban defied is at stake, not a carried pole
    product_makers = {pid: makers for pid, makers, _ in w.products()}
    for a in w.actions:
        if not w.intentional(a):
            continue
        for ag in w.agents(a):
            sup = w.superiors(ag) - product_makers.get(ag, set())
            hit = set(w.patient_ids(a)) & sup
            if hit and a.get("act") in ("free", "damage", "reject", "halt", "conceal", "reveal", "argue"):
                f.add("second", "action", a.get("order"), f"{ag} acts against its authority {sorted(hit)}")
                f.at_stake.append(("first", "the authority defied"))
            if "orders" in w.motives(a) and ag not in product_makers:
                f.add("first", "action", a.get("order"), f"{ag} obeys orders")
                if w.harm_to_others(a, {"intended", "foreseen"}):
                    f.at_stake.append(("second", "obeying harms others: conscience at stake"))
        if w.defies(a) & {"ban"} and f.second:
            f.at_stake.append(("first", "a law or rule defied"))
    if not f.second and not any(p == "second" for p, _ in f.at_stake):
        f.first = []  # obedience alone, with nothing defied and no conscience at stake, does not stage it
    return f


def t7_2(w):
    """Caution against urgency (formerly 2.2.1, lay persistence; widened to experts after the pilot)."""
    f = Finding("7.2")
    hasty = set()
    for a in w.actions:
        if w.intentional(a) and w.purposes(a) & {"heal", "know"} and w.defies(a) & {"warning", "ban"} and (
                w.genetic(a) or a.get("act") in ("care", "use", "create", "modify")):
            f.add("second", "action", a.get("order"), "persists against the safe method or the rules")
            f.at_stake.append(("first", f"caution defied in action {a.get('order')}"))
            hasty |= set(w.agents(a))
    for a in w.actions:
        if w.intentional(a) and set(w.patient_ids(a)) & hasty and (
                (a.get("act") == "argue" and a.get("stance") == "against") or a.get("act") in ("reject", "rule")):
            f.add("first", "action", a.get("order"), "urges caution, or rejects or rules against the hasty")
    return f


def t2_3(w):
    f = Finding("2.3")
    for a in w.actions:
        if not w.intentional(a):
            continue
        makers_of = {pid: makers for pid, makers, _ in w.products()}
        for ag in w.agents(a):
            for pid in w.patient_ids(a):
                # pilot revision: kin and partners only (not employers or organisations), and not
                # maker and product (2.4)
                if pid == ag or not w.related(ag, pid, KIN) or ag in makers_of.get(pid, set()) \
                        or pid in makers_of.get(ag, set()):
                    continue
                consent = [p.get("consent") for p in w.patients(a) if p.get("id") == pid]
                if a.get("act") == "accept" and consent and consent[0] not in ("not_applicable", None) and \
                        w.related(ag, pid, {"genetic_parent_of", "rearing_parent_of", "genetic_sibling_of", "rearing_sibling_of"}):
                    f.add("second", "action", a.get("order"), f"forbidden kinship: {ag} and {pid}")
                    f.at_stake.append(("first", "the taboo of a kin relation"))
                    continue
                if a.get("act") in ("reject", "free") or "evade" in w.purposes(a):
                    f.add("second", "action", a.get("order"), f"{ag} frees itself from or refuses {pid}")
                    f.at_stake.append(("first", f"the relation between {ag} and {pid}"))
                elif a.get("act") in ("care", "accept", "raise"):
                    f.add("first", "action", a.get("order"), f"{ag} meets an obligation to {pid}")
                elif a.get("act") in ("use", "damage"):
                    f.add("second", "action", a.get("order"), f"{ag} uses or harms a relation, {pid}")
                    f.at_stake.append(("first", f"the obligation to {pid}"))
    # forbidden kinship through a copy: one partner stands for the other's parent
    stands = {}
    for r in w.relations:
        if r.get("relation") in ("continues", "shares_genome_with"):
            stands.setdefault(r.get("a"), set()).add(r.get("b"))
            stands.setdefault(r.get("b"), set()).add(r.get("a"))
    for a in w.actions:
        if a.get("act") == "accept" and w.intentional(a):
            for ag in w.agents(a):
                for pid in w.patient_ids(a):
                    for x in stands.get(pid, set()):
                        if w.related(x, ag, {"genetic_parent_of", "rearing_parent_of"}):
                            f.add("second", "action", a.get("order"), f"forbidden kinship: {pid} stands for a parent of {ag}")
                            f.at_stake.append(("first", "the taboo of a kin relation"))
    if not f.at_stake:
        f.first = []  # obligations met with nothing against them do not stage the tension
    return f


def t2_3_1(w):
    f = Finding("2.3.1")
    for a in w.actions:
        if not w.intentional(a):
            continue
        ben = set(as_list(a.get("beneficiary")))
        own_side = set(w.agents(a)) | set(as_list(a.get("instigator")))
        for x in list(own_side):
            own_side |= w.superiors(x)
        many = {b for b in ben if w.collectivity(b) in ("population", "organisation", "group") and b not in own_side}
        # pilot revision: self-sacrifice is a risk to one's life for a group, not any risk for anyone
        if any(o.get("domain") == "life" for _, o in w.self_harm(a, {"intended", "foreseen"})) and any(
                w.collectivity(b) in ("population", "group", "organisation") for b in ben - set(w.agents(a))):
            f.add("second", "action", a.get("order"), "self-sacrifice for others")
            f.at_stake.append(("first", "the one's own life or body"))
        for p in w.patients(a):
            if w.collectivity(p.get("id")) == "single" and p.get("id") not in w.agents(a) and many and any(
                    o.get("valence") == "harm" and o.get("foresight") in ("intended", "foreseen")
                    for o in p.get("outcomes", []) or []):
                f.add("second", "action", a.get("order"), f"{p.get('id')} sacrificed for {sorted(many)}")
                f.at_stake.append(("first", f"{p.get('id')}'s good"))
        ag0 = w.agents(a)[0] if w.agents(a) else ""
        if a.get("act") in ("confine", "prevent", "care") and w.collectivity(ag0) == "organisation" and any(
                p.get("consent") == "overridden" for p in w.patients(a)):
            f.add("second", "action", a.get("order"), "public health over bodily autonomy")
            f.at_stake.append(("first", "bodily autonomy overridden"))
        if a.get("act") in ("care", "free"):
            ags = set(w.agents(a))
            groups = set().union(*[w.superiors(x) for x in ags]) if ags else set()
            for pid in w.patient_ids(a):
                if w.superiors(pid) & groups:
                    if a.get("success") == "stopped":
                        f.add("second", "action", a.get("order"), f"{pid} left behind to save the group")
                        f.at_stake.append(("first", f"{pid} in peril"))
                    elif w.self_harm(a, {"foreseen", "intended"}):
                        f.add("first", "action", a.get("order"), f"{pid} rescued at a risk to the rescuers")
                        f.at_stake.append(("second", "the rescuers' safety"))
    return f


def t2_4(w):
    f = Finding("2.4")
    for pid, makers, create in w.products():
        for a in w.actions:
            if a.get("order", 0) <= create.get("order", 0):
                continue
            ags = set(w.agents(a)) | set(as_list(a.get("instigator")))
            pats = set(w.patient_ids(a))
            # pilot revision, one coherent pair: first = the creature is owed (care, recognition,
            # freedom); second = the creature is owned (use, sale, disposal, obedience)
            if ags & makers and pid in pats:
                if a.get("act") in ("use", "confine", "reject", "damage", "halt", "prevent"):
                    f.add("second", "action", a.get("order"), f"the maker treats {pid} as owned")
                    f.at_stake.append(("first", f"what is owed to {pid}"))
                elif a.get("act") in ("care", "raise", "accept"):
                    f.add("first", "action", a.get("order"), f"the maker cares for {pid}")
            if pid in ags and w.intentional(a):
                if pats & makers and a.get("act") in ("free", "damage", "reject", "halt", "argue"):
                    f.add("first", "action", a.get("order"), f"{pid} claims its freedom or turns against its maker")
                    f.at_stake.append(("second", "the maker's claim"))
                elif "orders" in w.motives(a) and (set(as_list(a.get("instigator"))) & makers or w.superiors(pid) & makers):
                    f.add("second", "action", a.get("order"), f"{pid} obeys its maker")
    if not f.at_stake:
        f.first = []  # a maker who simply cares: the tension is absent
    return f


def t2_5(w):
    f = Finding("2.5")
    secret_parties = set()
    for r in w.relations:
        if str(r.get("known_at_start", "")).startswith("secret"):
            secret_parties |= {r.get("a"), r.get("b")}
    for a in w.actions:
        genetic_fact = [t for t in as_list(a.get("trait")) if t not in SENTINELS] or is_yes(a.get("by_heredity"))
        # pilot revision: a cover-up of one's own wrongdoing is not 2.5; the secret must protect
        # someone (purpose protect, motive love or compassion) or be the keeper's own kin secret (privacy)
        protects = "protect" in w.purposes(a) or w.motives(a) & {"love", "compassion"} or (
            set(w.agents(a)) & secret_parties and not w.motives(a) & {"wealth", "power", "ambition"})
        if a.get("act") == "conceal" and genetic_fact and protects:
            f.add("second", "action", a.get("order"), "a genetic truth hidden to protect")
            f.at_stake.append(("first", "someone's right to know"))
        if a.get("act") in ("reveal", "discover") and genetic_fact:
            f.add("first", "action", a.get("order"), "a genetic truth told or found")
            if any(o.get("domain") in ("mind", "bonds") and o.get("valence") == "harm"
                   for _, o in w.harms(a)):
                f.at_stake.append(("second", f"the truth harms in action {a.get('order')}"))
        if a.get("act") == "discover" and a.get("success") == "stopped":
            f.add("second", "action", a.get("order"), "a test declined")
    for r in w.relations:
        if str(r.get("known_at_start", "")).startswith("secret") and r.get("relation") in (KIN | {"genetic_source_of", "shares_genome_with"}):
            f.at_stake.append(("first", f"a secret relation {r.get('a')} {r.get('relation')} {r.get('b')}"))
    if not f.second and not any(p == "second" for p, _ in f.at_stake):
        f.first = []  # truths told, with no protection at stake, do not stage it
    return f


def t2_6(w):
    f = Finding("2.6")
    excluded = set()
    for a in w.actions:
        # pilot revision: only exclusions from jobs, rights or status (wealth, standing)
        if a.get("act") in ("rule", "reject") and is_yes(a.get("by_heredity")) and any(
                o.get("domain") in ("wealth", "standing") for _, o in w.harms(a)):
            f.add("second", "action", a.get("order"), "rights or jobs by endowment")
            excluded |= set(w.patient_ids(a))
    for a in w.actions:
        if set(w.agents(a)) & excluded and (a.get("act") == "substitute" or w.defies(a) & {"ban"}):
            f.add("first", "action", a.get("order"), "the unendowed strive against the rule")
    for idea in w.ideas():
        if "will" in as_list(idea.get("decided_by")):
            f.add("first", "participant", idea["id"], "effort shown deciding instead of endowment")
    if w.context.get("access") == "unequal":
        f.at_stake.append(("first", "unequal access"))
    return f


def t2_7(w):
    f = Finding("2.7")
    for pid, p in w.parts.items():
        if p.get("attitude_to_own_work") == "regretful" or any(
                c.get("trait") == "attitude_to_own_work" and c.get("value") == "regretful" for c in p.get("changes", []) or []):
            f.add("first", "participant", pid, "guilt over one's own work")
            f.at_stake.append(("second", "forgiveness of oneself"))
    harmed_by = {}
    for a in w.actions:
        for pid, _ in w.harms(a):
            harmed_by.setdefault(pid, set()).update(w.agents(a))
        if "punish" in w.purposes(a):
            if w.self_harm(a):
                f.add("first", "action", a.get("order"), "self-punishment")
                f.at_stake.append(("second", "forgiveness of oneself"))
            elif set(w.patient_ids(a)) & harmed_by.get(w.agents(a)[0] if w.agents(a) else "", set()):
                f.add("first", "action", a.get("order"), "punishes one who harmed it")
                f.at_stake.append(("second", "forgiveness"))
        if a.get("act") == "accept":
            for ag in w.agents(a):
                if set(w.patient_ids(a)) & harmed_by.get(ag, set()):
                    f.add("second", "action", a.get("order"), f"{ag} forgives one who harmed it")
                    f.at_stake.append(("first", "the harm done"))
    # pilot revision: revenge alone, with no forgiveness or guilt at stake, does not stage it
    guilt = [e for e in f.first if e[2] != "punishes one who harmed it"]
    if not f.second and not guilt:
        f.first, f.at_stake = [], []
    return f


def t3(w):
    f = Finding("3")
    regime = w.context.get("regime")
    if isinstance(regime, list) and len(regime) > 1:
        f.at_stake.append(("first", "contrasted societies"))
        f.at_stake.append(("second", "contrasted societies"))
    orgs = {pid for pid, p in w.parts.items() if p.get("collectivity") == "organisation"}
    for a in w.actions:
        if set(w.agents(a)) & orgs and "control" in w.purposes(a) and any(
                w.collectivity(p) == "population" for p in w.patient_ids(a)):
            f.add("first", "action", a.get("order"), "an organisation orders a population")
        if "evade" in w.purposes(a) and set(w.patient_ids(a)) & orgs:
            f.add("second", "action", a.get("order"), "escapes the order")
    return f


def t4_1(w):
    f = Finding("4.1")
    for a in w.actions:
        ags = set(w.agents(a))
        if any("protagonist" in w.roles(x) for x in ags) and w.self_harm(a, {"foreseen", "intended"}) and not (
                set(as_list(a.get("beneficiary"))) - ags):
            f.add("second", "action", a.get("order"), "the protagonist risks itself to overcome")
            f.at_stake.append(("first", "its own safety"))
    # pilot revision: the protagonist who first evades, hides or refuses, then faces the same people
    for a in w.actions:
        if not w.intentional(a):
            continue
        ags = {x for x in w.agents(a) if "protagonist" in w.roles(x)}
        if ags and (a.get("act") in ("conceal", "reject") or "evade" in w.purposes(a)):
            for b in w.actions:
                if b.get("order", 0) > a.get("order", 0) and set(w.agents(b)) & ags and \
                        b.get("act") in ("reveal", "accept", "care") and set(w.patient_ids(b)) & set(w.patient_ids(a)):
                    f.add("first", "action", a.get("order"), "the protagonist keeps to safety")
                    f.add("second", "action", b.get("order"), "and then faces what it fled")
                    ok = b.get("success") in ("achieved", "partly")
                    f.answer_override = {"answer": "overcome" if b.get("success") == "achieved" else (
                        "survived_at_cost" if ok else "lost"), "answer_pole": "not_applicable",
                        "support": {"success": b.get("success")}}
                    break
    return f


def t4_2(w):
    f = Finding("4.2")
    threats = set()
    for a in w.actions:
        if a.get("agency") in ("nonvolitional", "instinctive", "none") and any(
                w.collectivity(pid) in ("population", "group") for pid, _ in w.harms(a)):
            threats |= set(w.agents(a))
            f.add("first", "action", a.get("order"), "a natural force harms people")
    for a in w.actions:
        if w.intentional(a) and set(w.patient_ids(a)) & threats and a.get("act") in ("care", "prevent", "confine", "damage", "halt"):
            f.add("second", "action", a.get("order"), "people fight the threat")
    if threats:
        f.at_stake.append(("second", "people's lives"))
        origins = sorted({w.part(t).get("origin", "not_stated") for t in threats})
        f.notes.append(f"origin of the threat: {origins}")
        pae = w.context.get("practice_at_end")
        values = []
        if isinstance(pae, list):
            values = [x.get("value") for x in pae if isinstance(x, dict) and x.get("of") in threats]
        elif isinstance(pae, str):
            values = [pae]
        mapping = {"abolished": "overcome", "contained": "survived_at_cost", "continues_open": "lost",
                   "continues_covert": "survived_at_cost"}
        if values and values[0] in mapping:
            f.answer_override = {"answer": mapping[values[0]], "answer_pole": "not_applicable",
                                 "support": {"practice_at_end": values[0]}}
    return f


def idea_answer(idea, first_if_yes=True):
    b = idea.get("borne_out")
    if b == "yes":
        return {"answer": "pole", "answer_pole": "first" if first_if_yes else "second", "support": {"borne_out": b}}
    if b == "no":
        return {"answer": "pole", "answer_pole": "second" if first_if_yes else "first", "support": {"borne_out": b}}
    if b == "mixed":
        return {"answer": "compromise", "answer_pole": "not_applicable", "support": {"borne_out": b}}
    if b == "open":
        return {"answer": "open", "answer_pole": "not_applicable", "support": {"borne_out": b}}
    return None


def t5_1(w):
    f = Finding("5.1")
    # pilot revision: staged only when someone tries to be otherwise, or a classification meets a will
    classified = set()
    for a in w.actions:
        if is_yes(a.get("by_heredity")) and a.get("act") in ("discover", "rule", "reject"):
            classified |= set(w.patient_ids(a))
    predicted = any(set(w.agents(a)) & classified and (a.get("act") in ("substitute", "conceal") or w.defies(a) & {"ban"})
                    for a in w.actions)
    for idea in w.ideas():
        if idea.get("claim") in ("mind", "body", "health", "group") and idea.get("polarity") == "asserts" and \
                idea.get("borne_out") in ("yes", "no", "mixed", "open"):
            if "will" in as_list(idea.get("decided_by")) or predicted:
                f.add("first", "participant", idea["id"], "endowment as destiny, tested")
                f.at_stake.append(("second", "freedom to make oneself"))
                if "will" in as_list(idea.get("decided_by")):
                    f.add("second", "participant", idea["id"], "will decides instead")
                f.answer_override = idea_answer(idea, True)
    for a in w.actions:
        # pilot revision: a trait that does not show stages 5.1 only with a will or a classification at stake
        if a.get("expression") == "contrary" and a.get("act") in ("create", "modify", "transmit") and (f.first or predicted):
            f.add("second", "action", a.get("order"), "the designed or inherited trait does not show")
            f.at_stake.append(("first", "a predicted endowment"))
    return f


def t5_2(w):
    f = Finding("5.2")
    for idea in w.ideas():
        dec = set(as_list(idea.get("decided_by")))
        nurture_test = any(a.get("act") in ("raise", "substitute") and is_yes(a.get("by_heredity")) for a in w.actions)
        if idea.get("polarity") == "asserts" and idea.get("claim") in ("mind", "body", "group") and \
                idea.get("borne_out") in ("yes", "no", "mixed", "open") and (
                dec & {"upbringing", "circumstances"} or nurture_test):
            f.add("first", "participant", idea["id"], "heredity decides, tested against upbringing or circumstances")
            f.at_stake.append(("second", "upbringing or circumstances"))
            f.answer_override = idea_answer(idea, True)
    for a in w.actions:
        if a.get("act") in ("raise", "substitute") and is_yes(a.get("by_heredity")):
            f.add("second", "action", a.get("order"), "upbringing or a swap set against heredity")
            f.at_stake.append(("first", "heredity"))
    return f


def t5_3(w):
    f = Finding("5.3")
    clones = {pid for pid, p in w.parts.items() if "clone" in as_list(p.get("genetic_status"))}
    for r in w.relations:
        if r.get("relation") == "shares_genome_with" and {r.get("a"), r.get("b")} & clones:
            f.add("first", "participant", r.get("a"), f"{r.get('a')} and {r.get('b')} share a genome")
            f.at_stake.append(("second", "the copy's identity"))
        if r.get("relation") == "continues":
            f.add("second", "participant", r.get("a"), f"{r.get('a')} stands for {r.get('b')}")
            f.at_stake.append(("first", "uniqueness"))
    for idea in w.ideas():
        if idea.get("claim") == "identity":
            f.answer_override = idea_answer(idea, first_if_yes=False)
    return f


def t5_4(w):
    f = Finding("5.4")
    gen_parents, rear_parents = {}, {}
    for r in w.relations:
        if r.get("relation") == "genetic_parent_of":
            gen_parents.setdefault(r.get("b"), set()).add(r.get("a"))
        if r.get("relation") == "rearing_parent_of":
            rear_parents.setdefault(r.get("b"), set()).add(r.get("a"))
        # pilot revision: only for beings whose birth or making marks their group
        marked = [g for g in as_list(w.part(r.get("a")).get("genetic_status")) if g not in SENTINELS] or \
            w.part(r.get("a")).get("origin") not in ("natural", "not_stated", "not_applicable", None)
        if r.get("relation") == "member_of" and marked and any(c.get("status") in ("begins", "ends") for c in r.get("changes", []) or []):
            f.add("second", "participant", r.get("a"), f"{r.get('a')} joins or leaves {r.get('b')}")
            f.at_stake.append(("first", "the group one was born or made into"))
    for child in set(gen_parents) & set(rear_parents):
        # pilot revision: blood against bond only when both make a claim on the child
        if gen_parents[child] != rear_parents[child]:
            claims = lambda ps: any(set(w.agents(a)) & ps and child in w.patient_ids(a) and a.get("act") not in ("create", "transmit")
                                    for a in w.actions)
            if claims(gen_parents[child] - rear_parents[child]) and claims(rear_parents[child]):
                f.add("first", "participant", child, "child of the blood")
                f.add("second", "participant", child, "child of the bond")
    for a in w.actions:
        if a.get("act") == "substitute" and is_yes(a.get("by_heredity")):
            f.add("second", "action", a.get("order"), "passing as another")
            f.at_stake.append(("first", "the group one belongs to by birth"))
    return f


def t5_5(w):
    f = Finding("5.5")
    made_for = {}
    for pid, makers, create in w.products():
        if w.purposes(create) & {"labour", "reproduce", "weapon", "spare_parts", "spectacle"}:
            made_for[pid] = create
            f.add("first", "action", create.get("order"), f"{pid} made for a role")
    # pilot revision: a product leaving its maker's use is 2.4; it is 5.5 only when the role is argued
    argued = any(a.get("act") == "argue" and (set(w.patient_ids(a)) | set(w.agents(a))) & set(made_for) for a in w.actions)
    for a in w.actions:
        if argued and set(w.agents(a)) & set(made_for) and (a.get("act") in ("free", "reject") or w.defies(a)):
            f.add("second", "action", a.get("order"), "leaves the assigned role")
            f.at_stake.append(("first", "the assigned role"))
    if not argued:
        f.first = [e for e in f.first if not e[2].endswith("made for a role")]
    if "sex_gender" in as_list(w.context.get("social_axis")):
        f.at_stake.append(("first", "sex and gender roles"))
        for a in w.actions:
            if w.defies(a):
                f.add("second", "action", a.get("order"), "acts against a rule or expectation")
    return f


def t6(w):
    f = Finding("6")
    axis = [x for x in as_list(w.context.get("social_axis")) if x != "none"]
    others = set()
    for a in w.actions:
        if is_yes(a.get("by_heredity")):
            for pid in w.patient_ids(a):
                # pilot revision: the other is a group the story marks, not one person harmed for its genes
                if w.collectivity(pid) in ("group", "population"):
                    others.add(pid)
    if not axis and not others:
        return f
    treatments = {}
    for a in w.actions:
        pats = set(w.patient_ids(a))
        if not (pats & others) and not (axis and is_yes(a.get("by_heredity"))):
            continue
        if a.get("act") in ("damage", "confine", "reject") or (a.get("act") == "rule" and is_yes(a.get("by_heredity"))):
            f.add("second", "action", a.get("order"), "the other attacked")
            treatments.setdefault("attacked", []).append(a)
        elif a.get("act") in ("care", "accept"):
            f.add("first", "action", a.get("order"), "care across the boundary")
            treatments.setdefault("brother", []).append(a)
    for r in w.relations:
        if r.get("relation") == "member_of" and r.get("a") in others and any(
                c.get("status") == "begins" for c in r.get("changes", []) or []):
            f.add("first", "participant", r.get("a"), "included in the group")
            treatments.setdefault("included", []).append(r)
    if f.first or f.second:
        f.at_stake.append(("first", "the other"))
        f.at_stake.append(("second", "the group"))
    endorsed = [k for k, acts in treatments.items() if k != "included" and any(w.j_action(x) == "endorsed" for x in acts)]
    condemned_attacks = any(w.j_action(x) == "condemned" for x in treatments.get("attacked", []))
    if "included" in treatments:
        endorsed.append("included")
    if "attacked" in endorsed:
        ans = "attacked"
    elif "included" in endorsed:
        ans = "included"
    elif "brother" in endorsed or condemned_attacks:
        ans = "brother"
    else:
        ans = "open"  # pilot revision: no treatment judged; the judgements do not settle it
    f.answer_override = {"answer": ans, "answer_pole": "not_applicable", "support": {"treatments": sorted(treatments)}}
    return f


# ---------------------------------------------------------------- tensions added after the pilot (2026-12-11)

def t2_8(w):
    """Integrity against belonging: the outcast and the insider."""
    f = Finding("2.8")
    for a in w.actions:
        if not w.intentional(a):
            continue
        for ag in w.agents(a):
            groups = w.superiors(ag)
            # the insider who keeps its integrity: exposes, defies or turns against its own group
            if groups and (set(w.patient_ids(a)) & groups) and a.get("act") in ("reveal", "argue", "free", "halt", "damage"):
                f.add("first", "action", a.get("order"), f"{ag} turns against its own group")
                f.at_stake.append(("second", f"{ag}'s place in the group"))
            # complicity: obeying the group to harm others, with misgivings
            if groups and "orders" in w.motives(a) and w.harm_to_others(a, {"intended", "foreseen"}) and (
                    w.part(ag).get("attitude_to_own_work") in ("doubting", "regretful") or w.changed(ag, "attitude_to_own_work")):
                f.add("second", "action", a.get("order"), f"{ag} stays complicit with its group")
                f.at_stake.append(("first", "its own values"))
            # the outcast who changes itself to be accepted
            if ag in w.patient_ids(a) and a.get("act") in ("modify", "conceal", "substitute") and (
                    w.purposes(a) & {"evade", "bond"} or "self_preservation" in w.motives(a)):
                f.add("second", "action", a.get("order"), f"{ag} changes or hides itself to be accepted")
                f.at_stake.append(("first", "being oneself"))
        # the outcast rejected by its own group
        if a.get("act") == "reject":
            for pid in w.patient_ids(a):
                if set(w.agents(a)) & w.superiors(pid):
                    f.at_stake.append(("second", f"{pid} rejected by its own group"))
    return f


def t5_6(w):
    """What makes a person: defined by one's making, or a person in one's own right."""
    f = Finding("5.6")
    persons = {pid for pid, _, _ in w.products() if w.part(pid).get("mind") in ("person", "contested")}
    persons |= {pid for pid, p in w.parts.items() if "contested" in as_list(p.get("kind")) or p.get("origin") == "contested"}
    if not persons:
        return f
    for a in w.actions:
        pats = set(w.patient_ids(a)) & persons
        if not pats or set(w.agents(a)) & pats:
            continue
        if a.get("act") in ("use", "confine", "reject", "damage", "rule") and (
                is_yes(a.get("by_heredity")) or a.get("act") in ("use", "rule")):
            f.add("first", "action", a.get("order"), f"{sorted(pats)} treated as defined by its making")
            f.at_stake.append(("second", "a made being with a person's mind"))
        elif a.get("act") in ("accept", "care", "free"):
            f.add("second", "action", a.get("order"), f"{sorted(pats)} accepted or treated as a person")
    for a in w.actions:
        if set(w.agents(a)) & persons and a.get("act") == "argue":
            f.add("second", "action", a.get("order"), "a made being argues its own claim")
    for idea in w.ideas():
        if idea.get("claim") == "identity":
            f.at_stake.append(("first", f"idea {idea['id']}"))
    return f


def t7_1(w):
    """Rigour against intuition."""
    f = Finding("7.1")
    rig = {pid for pid, p in w.parts.items() if p.get("method") == "rigorous"}
    intu = {pid for pid, p in w.parts.items() if p.get("method") == "intuitive"}
    for pid in rig:
        f.add("first", "participant", pid, "a rigorous scientist")
    for pid in intu:
        f.add("second", "participant", pid, "an intuitive scientist")
    if (rig and not intu) or (intu and not rig):
        rivals = any(r.get("relation") == "rival_of" and {r.get("a"), r.get("b")} & (rig | intu) for r in w.relations)
        if rivals:
            f.at_stake.append(("second" if rig else "first", "a rival who works the other way"))
    return f


def t7_3(w):
    """Detachment against care: the subject as a case, or as a being."""
    f = Finding("7.3")
    scientists = {pid for pid, p in w.parts.items() if set(as_list(p.get("expertise"))) & {"scientist", "clinician"}}
    subjects = {}
    for a in w.actions:
        if a.get("act") == "use" and "know" in w.purposes(a) and set(w.agents(a)) & scientists:
            for pid in w.patient_ids(a):
                if w.part(pid).get("mind") in ("person", "sentient", "contested") or w.part(pid).get("life_stage") == "unborn":
                    subjects.setdefault(pid, []).append(a)
    for pid, uses in subjects.items():
        for a in uses:
            f.add("first", "action", a.get("order"), f"{pid} used as a subject")
        for b in w.actions:
            if pid in w.patient_ids(b) and b.get("act") in ("care", "accept", "free", "halt") and b.get("order", 0) > uses[0].get("order", 0):
                f.add("second", "action", b.get("order"), f"care or attachment to {pid}")
        if any(o.get("valence") == "harm" for a in uses for x, o in w.harms(a) if x == pid):
            f.at_stake.append(("second", f"{pid} harmed as a subject"))
    return f


RULES = {"1.1": t1_1, "1.2": t1_2, "1.2.1": t1_2_1, "1.3": t1_3, "1.4": t1_4, "1.5": t1_5,
         "2.1": t2_1, "2.1.1": t2_1_1, "2.2": t2_2, "2.3": t2_3, "2.3.1": t2_3_1,
         "2.4": t2_4, "2.5": t2_5, "2.6": t2_6, "2.7": t2_7, "2.8": t2_8, "3": t3, "4.1": t4_1, "4.2": t4_2,
         "5.1": t5_1, "5.2": t5_2, "5.3": t5_3, "5.4": t5_4, "5.5": t5_5, "5.6": t5_6, "6": t6,
         "7.1": t7_1, "7.2": t7_2, "7.3": t7_3}


def compute(facts, judgements):
    w = Work(facts, judgements)
    present, absent = [], []
    for t in TENSIONS:
        try:
            f = RULES[t](w)
        except (KeyError, IndexError, TypeError, AttributeError) as exc:
            absent.append({"tension": t, "why": f"rule error: {exc!r}"})
            continue
        if f.present():
            ans = answer_of(w, f)
            present.append({
                "tension": t,
                "first": [{"kind": k, "ref": r, "note": n} for k, r, n in f.first],
                "second": [{"kind": k, "ref": r, "note": n} for k, r, n in f.second],
                "at_stake": [{"pole": p, "note": n} for p, n in f.at_stake],
                "mode": mode_of(w, f),
                "answer": ans["answer"],
                "answer_pole": ans["answer_pole"],
                "support": ans["support"],
                "notes": f.notes,
            })
        elif f.first or f.second or f.at_stake:
            missing = "the other pole's good is not visibly at stake" if (f.first or f.second) else "no pole carried"
            absent.append({"tension": t, "why": missing})
    return {"imdb_id": facts.get("imdb_id"), "coder": facts.get("coder"), "tensions": present, "brushed_absent": absent}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("coder_dirs", nargs="+")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = Path(args.out)
    rows = []
    for d in map(Path, args.coder_dirs):
        for fp in sorted(d.glob("*.facts.json")):
            facts = json.loads(fp.read_text())
            jp = fp.with_name(fp.name.replace(".facts.json", ".judgements.json"))
            judgements = json.loads(jp.read_text()) if jp.exists() else {}
            result = compute(facts, judgements)
            target = out / d.name
            target.mkdir(parents=True, exist_ok=True)
            (target / fp.name.replace(".facts.json", ".computed.json")).write_text(
                json.dumps(result, indent=2, ensure_ascii=False) + "\n")
            for t in result["tensions"]:
                rows.append([d.name, result["imdb_id"], t["tension"], t["mode"], t["answer"], t["answer_pole"]])
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "summary.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["coder", "imdb_id", "tension", "mode", "answer", "answer_pole"])
        wr.writerows(rows)
    print(f"{len(rows)} tensions in {len({(r[0], r[1]) for r in rows})} codings -> {out}")


if __name__ == "__main__":
    main()
