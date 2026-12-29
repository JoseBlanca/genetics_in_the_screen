"""Check the answers of the second round of coders (being sheets v2, resistance sheets) against their sheets. The coders have no shell: blind.py runs this and sends them the errors."""
import json
import re

NS, NA = "not_shown", "not_applicable"
SIGNS = ("perspective", "wishes", "suffering", "relationships", "loss", "welfare")
VIEW, YN, HAPPENS = {"somebody", "something", "both", NS}, {"yes", "no", NS}, {"yes", "attempted", "no", NS}
JUDGED = {"approved", "condemned", "divided", "no_side", NS, NA}
HAPPENED = {"yes", "attempted"}
ALONE = {"none", "nobody", "nothing", NS, NA}
STANDING = {"told": {"much", "some", "barely"}} | dict.fromkeys(SIGNS, YN) | dict.fromkeys(("by_the_work", "at_first", "by_the_end"), VIEW) | {"by_characters": {"all", "divided", "none", "not_at_issue", NS}}
APPEARS = {"danger", "tool", "product", "specimen", "spectacle", "food_or_material", "scenery", "other"}
EVENTS = ("escapes", "released", "gets_loose", "disobeys", "refuses_function", "rebels", "harms_controller", "harms_innocents", "harms_opponents", "other_loss")
JUDGES = {"judge_use": ("used", "use_attempted"), "judge_confinement": ("confined",), "judge_breaking_away": ("escapes", "disobeys", "refuses_function", "rebels"), "judge_release": ("released",),
          "judge_harm_controller": ("harms_controller",), "judge_harm_innocents": ("harms_innocents",)}
EVENT_SHEET = {"made_for_others": {"yes", "partly", "no", NS}, **dict.fromkeys(("used", "use_attempted", "confined", "claimed_as_property"), YN), "body_taken": HAPPENS, "can_refuse": YN | {NA},
               "answer": {"agrees", "refuses", "changes", NS, NA}, "controlled": YN, **dict.fromkeys(EVENTS, HAPPENS), "gets_loose": YN, "judge_making": JUDGED, **dict.fromkeys(JUDGES, JUDGED),
               "consequences": {"good", "bad", "both", "none", NS, NA}, "danger": YN, "wronged": YN, "out_of_control_as": {"threat", "liberation", "both", "neither", NS, NA}}
EVENT_LISTS = {"made_for": {"labour", "fighting", "body_parts", "food_or_material", "spectacle_or_sale", "experiment", "reproduction", "company", "power_or_mission", "its_own_good", "other", "none", NS},
               "claimed_by": {"maker", "other", "none", NS}, "blamed": {"itself", "maker", "user_or_keeper", "releaser", "other", "nobody", NS, NA}}
BENEFIT = {"made_being", "other_people", "self", "nobody", NS}
MOTIVES = {"protect_being", "protect_people", "own_freedom", "own_safety", "profession", "gain", "revenge", "other", NS}
MOTIVE_LISTS = {"against": {"employs", "commands", "owns_or_keeps", "holds_captive", "rules", "other"}, "others_wronged": {"made_being", "other_people", "none"}, "beneficiary": BENEFIT, "motives": MOTIVES,
                "means": {"refuses", "leaves", "deceives", "exposes", "frees", "takes", "destroys_things", "threatens", "violence", "other"},
                "violence_against": {"power_holder", "their_people", "bystanders", "made_being", "nobody", NS}}
OUTCOME_LISTS = {"better_off": {"made_being", "other_people", "self", "power_holder", "nobody", NS}, "worse_off": {"made_being", "other_people", "self", "power_holder", "nobody", NS}}
APPRAISAL = ("cause", "aim", "means", "result", "act", "person_before", "person_after")
HELD = {"going_against", "aim", "means", "result", "nothing", NS}


def is_text(x):
    return isinstance(x, str) and bool(x.strip())


def check_slots(b, slots, lists=None):
    bad = [f"{k}: {b.get(k)!r} is not one of {sorted(v)}" for k, v in slots.items() if not isinstance(b.get(k), str) or b[k] not in v]
    for k, allowed in (lists or {}).items():
        v = b.get(k)
        if not isinstance(v, list) or not v or not all(isinstance(x, str) for x in v) or not set(v) <= allowed:
            bad.append(f"{k}: {v!r} is not a list of values among {sorted(allowed)}")
        elif len(v) > 1 and set(v) & ALONE:
            bad.append(f"{k}: {', '.join(sorted(set(v) & ALONE))} stands alone")
    return bad


def is_in(b, k, values):
    return isinstance(b.get(k), str) and b[k] in values


def check_standing(b):
    bad = check_slots(b, STANDING)
    for k in ("deniers", "recognisers", "appears_as"):
        if not isinstance(b.get(k), list) or not all(is_text(x) for x in b[k]):
            bad.append(f"{k} is not a list of texts")
    if bad:
        return bad, []
    signs, view = {b[k] for k in SIGNS}, b["by_the_work"]
    if not set(b["appears_as"]) <= APPEARS or bool(b["appears_as"]) != (view in {"something", "both"}):
        bad.append(f"appears_as: values among {sorted(APPEARS)}, when by_the_work is something or both, else []")
    if view in {"somebody", "both"} and "yes" not in signs:
        bad.append(f"by_the_work is {view} without any sign that is yes")
    if view in {"something", "both"} and "no" not in signs:
        bad.append(f"by_the_work is {view} without any sign that is no")
    if view == "something" and ("yes" in signs or b["told"] == "barely"):
        bad.append("by_the_work is something: no sign may be yes, and told may not be barely")
    if view == NS and "yes" in signs:
        bad.append("by_the_work is not_shown although a sign is yes")
    turns = b["at_first"] != b["by_the_end"] and NS not in {b["at_first"], b["by_the_end"]}
    if not is_text(b.get("turn")) or (b["turn"] != "none") != turns:
        bad.append("turn: one line when at_first and by_the_end are both shown and differ, else none")
    return bad, [k for k in SIGNS if b[k] != NS] + ["by_the_work"] * (view != NS) + ["by_characters"] * (b["by_characters"] not in {NS, "not_at_issue"})


def check_events(b):
    bad = check_slots(b, EVENT_SHEET, EVENT_LISTS)
    if bad:
        return bad, []
    if not is_text(b.get("other_loss_what")) or (b["other_loss_what"] != "none") != (b["other_loss"] in HAPPENED):
        bad.append("other_loss_what: say how when other_loss is yes or attempted, else none")
    if (b["claimed_as_property"] == "yes") != bool(set(b["claimed_by"]) & {"maker", "other"}):
        bad.append("claimed_by names somebody exactly when claimed_as_property is yes")
    use = {b["made_for_others"], b["used"], b["use_attempted"]}
    if not use & {"yes", "partly", NS} and (b["can_refuse"], b["answer"]) != (NA, NA):
        bad.append("can_refuse and answer are not_applicable when there is no use, made, tried or planned")
    if b["can_refuse"] == "no" and b["answer"] != NA:
        bad.append("answer is not_applicable when can_refuse is no")
    for k, judged in JUDGES.items():
        seen = {b[x] for x in judged}
        if seen & HAPPENED and b[k] == NA:
            bad.append(f"{k}: not_applicable although {' or '.join(judged)} happens")
        if not seen & HAPPENED and b[k] != NA and not (NS in seen and b[k] == NS):
            bad.append(f"{k}: {b[k]} although none of {', '.join(judged)} is yes or attempted (not_applicable, or not_shown when it is not shown whether it happens)")
    need = ["made_for_others"] * (b["made_for_others"] in {"yes", "partly"}) + [k for k in ("used", "use_attempted", "confined", "claimed_as_property", "danger", "wronged") if b[k] == "yes"]
    need += [k for k in ("body_taken", *EVENTS) if b[k] in HAPPENED] + [k for k in ("judge_making", *JUDGES) if b[k] in {"approved", "condemned", "divided"}]
    return bad, need + ["out_of_control_as"] * (b["out_of_control_as"] in {"threat", "liberation", "both"})


def check_motives(b):
    slots = {"resists": HAPPENS}
    if is_in(b, "resists", {"no", NS}):
        return check_slots(b, slots), ["resists"]
    slots |= dict.fromkeys(("wronged_before", "in_danger_before", "others_wronged_before"), YN) | {"main_beneficiary": BENEFIT | {"equal"}, "main_motive": MOTIVES | {"equal"}, "other_way": YN | {NA}, "after_told": {"yes", "no"}}
    bad = check_slots(b, slots, MOTIVE_LISTS)
    if bad:
        return bad, []
    for main, all_ in (("main_beneficiary", "beneficiary"), ("main_motive", "motives")):
        if b[main] not in b[all_] and not (b[main] == "equal" and len(b[all_]) > 1):
            bad.append(f"{main} is one of {all_}, or equal when there are several")
    if (b["others_wronged_before"] == "yes") != (b["others_wronged"] != ["none"]):
        bad.append("others_wronged names somebody exactly when others_wronged_before is yes")
    if b["other_way"] == NA and b["violence_against"] not in (["nobody"], [NS]):
        bad.append("other_way is not_applicable only when the act hurts nobody")
    need = ["resists"] + [k for k in ("wronged_before", "in_danger_before", "others_wronged_before") if b[k] == "yes"]
    return bad, need + [k for k in ("main_beneficiary", "main_motive") if b[k] != NS] + ["violence_against"] * (b["violence_against"] not in (["nobody"], [NS]))


def check_outcome(b):
    bad = check_slots(b, {"aim_reached": {"yes", "partly", "no", NS}, "harm_foreseen": YN | {NA}}, OUTCOME_LISTS)
    return bad, [] if bad else ["aim_reached"] * (b["aim_reached"] != NS) + [k for k in OUTCOME_LISTS if b[k] not in (["nobody"], [NS])]


def check_appraisal(b):
    bad = check_slots(b, dict.fromkeys(APPRAISAL, JUDGED), {"held_against": HELD})
    return bad, [] if bad else [k for k in APPRAISAL if b[k] in {"approved", "condemned", "divided"}] + ["held_against"] * (b["held_against"] not in (["nothing"], [NS]))


def squash(text):
    return re.sub(r"\W+", " ", re.sub(r"\[[^\]]*\]", " ", text)).strip().lower()


def check_passages(b, folder):
    if not is_text(b.get("act")) or not isinstance(b.get("action"), int) or not isinstance(b.get("passages"), list) or not b["passages"]:
        return ["action is a number, act a line, passages a list that is not empty"]
    bad = []
    for n, p in enumerate(b["passages"], 1):
        path = folder / str(p.get("file"))
        if not is_text(p.get("text")) or not path.is_file():
            bad.append(f"passage {n}: no text, or no file {p.get('file')}")
        elif squash(p["text"]) not in squash(path.read_text(encoding="utf-8")):
            bad.append(f"passage {n} is not word for word in {p['file']}: {p['text'][:80]!r}")
    return bad


CHECKS = {"standing": check_standing, "events": check_events, "motives": check_motives, "outcome": check_outcome, "appraisal": check_appraisal}


def check_one(b, sheet):
    if sheet in {"standing", "events"}:
        if b.get("applies") == "no":
            bad, need = [], ["applies"]
        elif b.get("applies") == "yes":
            bad, need = CHECKS[sheet](b)
        else:
            return [f"applies: {b.get('applies')!r}"]
    else:
        bad, need = CHECKS[sheet](b)
    cited = b.get("evidence")
    if not isinstance(cited, dict):
        return [*bad, "evidence is not an object"]
    return bad + [f"no evidence for {k}" for k in need if not is_text(cited.get(k))]


def check_folder(folder):
    """Every error in the answers of a coder; `folder` has task.json: {"sheets": [...], "works": {id: [beings]}} or {"sheets": [...], "cases": [...]}."""
    task, bad = json.loads((folder / "task.json").read_text(encoding="utf-8")), []

    def read(name):
        path = folder / "answers" / name
        if not path.exists():
            bad.append(f"answers/{name}: missing")
            return None
        try:
            w = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            bad.append(f"answers/{name}: does not parse: {err}")
            return None
        if not isinstance(w, dict) or not isinstance(w.get("doubts"), list):
            bad.append(f"answers/{name}: an object with a list of doubts")
            return None
        return w

    for sheet in task["sheets"]:
        for i, ids in task.get("works", {}).items():
            w = read(f"{i}.{sheet}.json")
            if w is None:
                continue
            if w.get("imdb_id") != i or [b.get("id") for b in w.get("beings", [])] != ids:
                bad.append(f"{i}.{sheet}.json: imdb_id {i}, beings {ids} in this order")
            bad += [f"{i}.{sheet}.json {b.get('id')}: {x}" for b in w.get("beings", []) for x in check_one(b, sheet)]
        for c in task.get("cases", []):
            if sheet == "outcome":  # only for those who resist
                first = folder / "answers" / f"{c}.motives.json"
                if not first.exists() or json.loads(first.read_text(encoding="utf-8")).get("resists") not in HAPPENED:
                    continue
            name = f"{c}.json" if sheet == "passages" else f"{c}.{sheet}.json"
            w = read(name)
            if w is None:
                continue
            if w.get("case") != c:
                bad.append(f"{name}: case is {c}")
            bad += [f"{name}: {x}" for x in (check_passages(w, folder) if sheet == "passages" else check_one(w, sheet))]
    if not (folder / "answers/feedback.md").exists():
        bad.append("answers/feedback.md: missing")
    return bad
