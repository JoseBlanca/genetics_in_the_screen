"""The format check of the main run (sheets v3): check_v2 with the changes of 28 December. The resistance sheets are as in check_v2."""
import check_v2 as old
from check_v2 import EVENT_LISTS, EVENT_SHEET, HAPPENED, HAPPENS, JUDGED, JUDGES, NA, NS, SIGNS, YN, check_folder, check_slots, is_text

BREAKS = ("escapes", "released", "gets_loose", "disobeys", "refuses_function", "rebels")
NEW = {"break_dangerous": YN | {NA}, "harm_after_break": HAPPENS | {NA}}
OWN = ("escapes", "disobeys", "refuses_function", "rebels")
NEW_LISTS = {"blamed_after_break": EVENT_LISTS["blamed"], "breaks_from": {"controller", "jailer", "other", NS, NA}}
__all__ = ["BREAKS", "check_folder"]


def check_standing(b):
    bad, need = old_standing(b)
    bad = [x for x in bad if not x.startswith("by_the_work is both without any sign that is no")]  # the sheet no longer asks it
    if not is_text(b.get("first_sign")) or (b["first_sign"] == "none") != ("yes" not in {b.get(s) for s in SIGNS}):
        bad.append("first_sign: one line or from_the_start when a sign is yes, else none")
    return bad, need


def check_events(b):
    bad, need = old_events(b)
    new = check_slots(b, NEW, NEW_LISTS)
    if new or any(b.get(k) not in EVENT_SHEET[k] for k in BREAKS):
        return bad + new, need
    seen = {b[k] for k in BREAKS}
    happens = bool(seen & HAPPENED)
    if not is_text(b.get("first_break")) or (b["first_break"] != "none") != happens:
        bad.append("first_break: one line when it escapes, disobeys, refuses its function, rebels, is released or gets loose, else none")
    if any(b[k] in HAPPENED for k in OWN) == (b["breaks_from"] == [NA]):
        bad.append("breaks_from: not_applicable exactly when it does not escape, disobey, refuse its function or rebel")
    for k in NEW:
        if happens == (b[k] == NA) and not (not happens and NS in seen and b[k] == NS):
            bad.append(f"{k}: not_applicable exactly when nothing of what first_break lists happens (or not_shown when that is not shown)")
    if (b["harm_after_break"] in HAPPENED) == (b["blamed_after_break"] == [NA]):
        bad.append("blamed_after_break: not_applicable exactly when harm_after_break is not yes or attempted")
    unsure = b.get("cannot_tell")
    fields = {"judge_making", *JUDGES}
    if not isinstance(unsure, list) or not all(isinstance(x, str) for x in unsure) or not set(unsure) <= fields or any(b.get(x) not in {"no_side", NS} for x in unsure):
        bad.append(f"cannot_tell: a list among {sorted(fields)}, each answered no_side or not_shown; or []")
    return bad, need + ["break_dangerous"] * (b["break_dangerous"] == "yes") + ["harm_after_break"] * (b["harm_after_break"] in HAPPENED)


def check_order(b):
    bad = [] if b.get("order") in {"A_first", "B_first", "together", NS} else [f"order: {b.get('order')!r}"]
    return bad, ["order"] * (b.get("order") != NS)


old_standing, old_events = old.check_standing, old.check_events
old.CHECKS |= {"standing": check_standing, "events": check_events, "order": check_order}
assert JUDGED


def check_mind(b):
    if b.get("applies") == "no":
        return [], ["applies"]
    minds = {"person", "sentient", "non_sentient", "contested", NS}
    bad = check_slots(b, {"applies": {"yes"}, "mind": minds, "changes": YN, "other_mind": minds | {"none"}})
    if not bad and (b["changes"] == "yes") == (b["other_mind"] in {"none", b["mind"]}):
        bad.append("other_mind: another value of mind when changes is yes, else none")
    return bad, ["mind"] * (b.get("mind") != NS) + ["changes"] * (b.get("changes") == "yes")


def check_timing(b):
    if not is_text(b.get("which")):
        return ["which: one line, or none"], []
    if b["which"] == "none":
        return [], []
    views = {"approved", "condemned", "divided", "no_side", NS}
    slots = {"danger_before": YN, "danger_at": YN, "harm_innocents": HAPPENS, "harm_responsible": HAPPENS, "harm_responsible_when": {"in_the_act", "after", "both", NS, NA}, "view_at_the_time": views, "view_by_the_end": views}
    bad = check_slots(b, slots)
    if bad:
        return bad, []
    if (b["harm_responsible"] in HAPPENED) == (b["harm_responsible_when"] == NA):
        bad.append("harm_responsible_when: not_applicable exactly when harm_responsible is not yes or attempted")
    changed = b["view_at_the_time"] != b["view_by_the_end"] and NS not in {b["view_at_the_time"], b["view_by_the_end"]}
    if not is_text(b.get("view_changes_with")) or (b["view_changes_with"] != "none") != changed:
        bad.append("view_changes_with: the event when both views are shown and differ, else none")
    return bad, [k for k in slots if b[k] in HAPPENED | {"approved", "condemned", "divided"}]


old.CHECKS |= {"mind": check_mind, "timing": check_timing}
