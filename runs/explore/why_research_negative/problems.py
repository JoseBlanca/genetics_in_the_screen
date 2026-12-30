"""R003: which problems a work shows in its research, for medicine, psychology, psychiatry and genetics, by one rule.

Pure functions over one work's settled coding (facts.json, conflicts.json, warnings.json) and the orders of its research acts.
README.md says what each problem means. `describe` returns one dict per work; `test_problems.py` checks the rules."""

BODILY = {"body", "life", "mind", "genome"}
FORCED = {"overridden", "coerced"}
MISLED = {"deceived", "unaware", "proxy_deceived"}
DONE_TO = {"affected", "source", "carrier", "prevented"}
SOUGHT = {"intended", "foreseen"}
PERSONS = {"person", "contested"}  # whom the work treats, or may treat, as somebody: hybrids and talking animals included
WARNING_GROUPS = {
    "w_used": {"B5", "B6", "E3"}, "w_flawed": {"A6", "E1", "E5"}, "w_out_of_hand": {"A1", "A2", "A5", "A7", "A9", "A10", "F1", "F3", "F4"},
    "w_power": {"A3", "A4", "B1", "B2", "B3", "B7", "B9", "B10"}, "w_tools": {"B4"}, "w_hidden": {"B8", "E4"},
    "w_order": {"A8", "C1", "C2", "C3", "C4", "C5", "D1", "D2", "D3"}, "w_animals": {"F2"}, "w_care_denied": {"E2"}, "w_other": {"other"},
}
OBSERVED = ("harm_subject", "harm_later", "harm_wide", "harm_researcher", "harm_made", "harm_animal", "harm_death", "harm_unforeseen", "harm_sought", "failed",
    "forced", "misled", "violated", "nobody_asked", "liberty", "used_as_tool", "concealed", "knowledge_at_cost")


def find_followers(acts, own):
    """The acts that come from `own` by the coders' chain of causes, however far, `own` left out."""
    after = set(own)
    while new := {o for o, a in acts.items() if o not in after and set(a["caused_by"]) & after}:
        after |= new
    return after - set(own)


def get_doers(act):
    named = act["agents"] + (act["instigator"] if isinstance(act["instigator"], list) else [act["instigator"]])
    return {x for x in named if x not in {"none", "the_work", "not_stated", "not_applicable"}}


def is_hurt(patient, domains=BODILY):
    return any(o["valence"] == "harm" and o["domain"] in domains for o in patient["outcomes"])


def describe(facts, conflicts, warnings, research):
    """The problems of one work. `research`: orders of its research acts. Acts that were stopped are left out of the research, not of what followed."""
    acts = {a["order"]: a for a in facts["actions"]}
    assert set(research) <= set(acts), (facts["imdb_id"], set(research) - set(acts))
    who = {p["id"]: p for p in facts["participants"]}
    minded = {i for i, p in who.items() if p.get("mind") in PERSONS or p.get("collectivity") in {"population", "group", "organisation"} and {"human", "alien"} & set(p.get("kind", []))}
    animal = {i for i, p in who.items() if i not in minded and "animal" in p.get("kind", [])}
    other = set(who) - minded - animal - {i for i, p in who.items() if p.get("mind") not in {"non_sentient", "not_applicable"} and "kind" in p}  # things, germs, plants, ideas
    own = {o for o in research if acts[o]["success"] != "stopped"}
    later = find_followers(acts, own)
    doers = set().union(*(get_doers(acts[o]) for o in own))
    made = {p["id"] for o in own for p in acts[o]["patients"] if p["role"] == "product"}
    subjects, consents, untold, clear = set(), set(), False, False
    found = dict.fromkeys(OBSERVED, False)
    found.update(benefit=False, know=False, other_purpose=False, self_experiment=False, consent_agreed=False, consent_unstated=False)
    offending = []  # the purposes and motives of the acts with a violation or a sought harm
    for o in own:
        a = acts[o]
        know = "know" in a["purpose"]
        found["know"] |= know
        found["other_purpose"] |= bool(set(a["purpose"]) - {"know", "not_stated", "not_applicable"})
        found["failed"] |= a["success"] == "failed"
        cost = False
        for p in a["patients"]:
            i = p["id"]
            if i in get_doers(a):
                found["self_experiment"] |= p["role"] == "affected" and a["experimental"] == "yes"
                found["harm_researcher"] |= is_hurt(p)
                continue
            if p["role"] not in DONE_TO:
                continue
            if i in animal:
                found["harm_animal"] |= is_hurt(p)
                continue
            if i in other:
                continue
            subjects.add(i)
            if i in made:
                found["harm_made"] |= is_hurt(p)
            found["consent_agreed"] |= p["consent"] == "agreed"
            found["consent_unstated"] |= p["consent"] == "not_stated"
            found["harm_subject"] |= is_hurt(p)
            found["harm_death"] |= is_hurt(p, {"life"})
            found["liberty"] |= is_hurt(p, {"liberty"})
            bodily = [x for x in p["outcomes"] if x["domain"] in BODILY]
            harms = {x["foresight"] for x in bodily if x["valence"] == "harm"}
            found["harm_unforeseen"] |= "unforeseen" in harms
            found["harm_sought"] |= bool(harms & SOUGHT)
            untold |= not bodily or any(x["valence"] == "not_stated" for x in bodily)
            clear |= bool(bodily) and all(x["valence"] in {"none", "benefit"} for x in bodily)
            found["benefit"] |= any(x["valence"] == "benefit" for x in bodily)
            found["forced"] |= p["consent"] in FORCED
            found["misled"] |= p["consent"] in MISLED
            found["nobody_asked"] |= p["consent"] == "no_one"
            consents.add(p["consent"])
            cost |= p["consent"] in FORCED | MISLED or bool(harms & SOUGHT)
        found["knowledge_at_cost"] |= know and cost
        if cost:
            offending.append((frozenset(a["purpose"]), frozenset(a["motive"])))
    for o in later:
        for p in acts[o]["patients"]:
            i = p["id"]
            if i in other:
                continue
            found["benefit"] |= i not in doers and i not in animal and any(x["valence"] == "benefit" and x["domain"] in BODILY for x in p["outcomes"])
            if not is_hurt(p):
                continue
            if i in doers:
                found["harm_researcher"] = True
            elif i in animal:
                found["harm_animal"] = True
            elif i in made:
                found["harm_made"] = True
            elif i not in subjects:
                found["harm_later"] = True
    for o in own | later:
        for p in acts[o]["patients"]:
            found["harm_wide"] |= is_hurt(p) and p["id"] not in animal | other and who[p["id"]].get("collectivity") == "population"
    found["violated"] = found["forced"] or found["misled"]
    found["concealed"] = any(acts[o]["act"] == "conceal" and get_doers(acts[o]) & doers for o in own | later)
    # only entries that cite an act of the research itself
    cited = lambda e: set(e["acts"]) & own
    blamed = [e for e in conflicts["entries"] if e["code"].startswith("MV-") and cited(e)]
    found["used_as_tool"] = any(e["code"] == "MV-dignity" for e in blamed)
    found["wrong_by_story"] = bool(blamed)
    found["no_act"] = not own
    found["harm_status"] = "harm" if found["harm_subject"] else "shown_unharmed" if clear and not untold else "not_told" if subjects else "no_human_subject"
    found["consent_status"] = "violated" if found["violated"] else "agreed" if consents and consents <= {"agreed", "proxy"} else \
        "not_stated" if "not_stated" in consents else "could_not_decide" if "no_one" in consents else "no_human_subject"
    hiding = {o for o, a in acts.items() if a["act"] == "conceal" and get_doers(a) & doers}  # hiding is no research act in the genetics sheet, so B8 and E4 are linked through it too
    linked = [e for e in warnings["entries"] if cited(e) or e["warning"] in WARNING_GROUPS["w_hidden"] and set(e["acts"]) & hiding]
    kept = [e for e in linked if e["stance"] != "rejected"]
    for group, codes in WARNING_GROUPS.items():
        found[group] = any(e["warning"] in codes for e in kept)
    found["w_any"] = bool(kept)
    found["w_shown"] = any(e["how"] in {"shown", "both"} for e in kept)
    found["w_only_voiced"] = bool(kept) and not found["w_shown"]
    found["w_rejected"] = any(e["stance"] == "rejected" for e in linked)
    found["codes"] = "|".join(sorted({e["warning"] for e in kept})) or "none"
    found["offending"] = offending
    found["vices"] = "|".join(sorted({e["other"]["vice"] for e in blamed})) or "none"
    return found
