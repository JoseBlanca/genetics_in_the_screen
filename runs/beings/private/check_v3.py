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
