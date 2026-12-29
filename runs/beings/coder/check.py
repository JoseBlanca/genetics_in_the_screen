"""Check a coder's files against its sheets. Run: uv run runs/beings/coder/check.py FOLDER"""
import json
import sys
from pathlib import Path

NS, NA = "not_shown", "not_applicable"
SIGNS = ("perspective", "wishes", "suffering", "relationships", "loss", "welfare")
VIEW = {"somebody", "something", "both", NS}
YN, HAPPENS = {"yes", "no", NS}, {"yes", "attempted", "no", NS}
JUDGED = {"approved", "condemned", "divided", "no_side", NS, NA}
EVENTS = ("escapes", "released", "disobeys", "refuses_function", "rebels", "harms_controller", "harms_innocents", "harms_opponents", "other_loss")
STANDING = dict.fromkeys(SIGNS, YN) | dict.fromkeys(("by_the_work", "at_first", "by_the_end"), VIEW) | {"by_characters": {"all", "divided", "none", "not_at_issue", NS}}
EVENT_SHEET = {"made_for_others": {"yes", "partly", "no", NS}, "used": YN, "use_attempted": YN, "confined": YN, "can_refuse": YN | {NA}, "answer": {"agrees", "refuses", "changes", NS, NA}, "controlled": YN,
               **dict.fromkeys(EVENTS, HAPPENS), **dict.fromkeys(("judge_making", "judge_use", "judge_breaking_away", "judge_release", "judge_harm_controller", "judge_harm_innocents"), JUDGED),
               "consequences": {"good", "bad", "both", "none", NS, NA}, "danger": YN, "wronged": YN, "out_of_control_as": {"threat", "liberation", "both", "neither", NS, NA}}
MADE_FOR = {"labour", "fighting", "body_parts", "food_or_material", "spectacle_or_sale", "experiment", "reproduction", "company", "power_or_mission", "its_own_good", "other", "none", NS}
BLAMED = {"itself", "maker", "user_or_keeper", "releaser", "other", "nobody", NS, NA}
HAPPENED = {"yes", "attempted"}


def is_text(x):
    return isinstance(x, str) and bool(x.strip())


def check_list(b, k, allowed=None):
    v = b.get(k)
    if not isinstance(v, list) or not all(is_text(x) for x in v):
        return [f"{k} is not a list of texts"]
    if allowed is None:
        return []
    bad = [] if v and set(v) <= allowed else [f"{k}: {v}"]
    return bad + ([f"{k}: {', '.join(set(v) & {'none', 'nobody', NS, NA})} stands alone"] if len(v) > 1 and set(v) & {"none", "nobody", NS, NA} else [])


def check_standing(b):
    bad = [f"{k}: {b.get(k)!r}" for k, v in STANDING.items() if b.get(k) not in v]
    bad += check_list(b, "deniers") + check_list(b, "recognisers")
    signs = {b.get(k) for k in SIGNS}
    view = b.get("by_the_work")
    if view in {"somebody", "both"} and "yes" not in signs:
        bad.append(f"by_the_work is {view} without any sign that is yes")
    if view == "something" and ("yes" in signs or "no" not in signs):
        bad.append("by_the_work is something: needs a sign that is no, and none that is yes")
    if view == NS and signs & {"yes", "no"}:
        bad.append("by_the_work is not_shown although a sign is yes or no")
    if not is_text(b.get("turn")) or (b.get("turn") != "none") != (b.get("at_first") != b.get("by_the_end")):
        bad.append("turn: one line when at_first and by_the_end differ, else none")
    need = [k for k in SIGNS if b.get(k) in {"yes", "no"}] + ["by_the_work"] * (view != NS) + ["by_characters"] * (b.get("by_characters") not in {NS, "not_at_issue"})
    return bad, need


def check_events(b):
    bad = [f"{k}: {b.get(k)!r}" for k, v in EVENT_SHEET.items() if b.get(k) not in v]
    bad += check_list(b, "made_for", MADE_FOR) + check_list(b, "blamed", BLAMED)
    if not is_text(b.get("other_loss_what")) or (b.get("other_loss_what") != "none") != (b.get("other_loss") in HAPPENED):
        bad.append("other_loss_what: say how when other_loss is yes or attempted, else none")
    use = b.get("made_for_others") in {"yes", "partly"} or "yes" in {b.get("used"), b.get("use_attempted")}
    if not use and (b.get("can_refuse"), b.get("answer")) != (NA, NA) and NS not in {b.get("made_for_others"), b.get("used"), b.get("use_attempted")}:
        bad.append("can_refuse and answer are not_applicable when there is no use, made, tried or planned")
    if b.get("can_refuse") == "no" and b.get("answer") != NA:
        bad.append("answer is not_applicable when can_refuse is no")
    acts = {"judge_use": [b.get(k) == "yes" for k in ("used", "use_attempted", "confined")], "judge_breaking_away": [b.get(k) in HAPPENED for k in ("escapes", "disobeys", "refuses_function", "rebels")],
            "judge_release": [b.get("released") in HAPPENED], "judge_harm_controller": [b.get("harms_controller") in HAPPENED], "judge_harm_innocents": [b.get("harms_innocents") in HAPPENED]}
    for k, happened in acts.items():
        if any(happened) == (b.get(k) == NA):
            bad.append(f"{k}: not_applicable exactly when what it judges does not happen (here it {'does' if any(happened) else 'does not'})")
    need = ["made_for_others"] * (b.get("made_for_others") in {"yes", "partly"}) + [k for k in ("used", "use_attempted", "confined", "danger", "wronged") if b.get(k) == "yes"]
    need += [k for k in EVENTS if b.get(k) in HAPPENED] + [k for k in EVENT_SHEET if k.startswith("judge_") and b.get(k) in {"approved", "condemned", "divided"}]
    return bad, need + ["out_of_control_as"] * (b.get("out_of_control_as") in {"threat", "liberation", "both"})


def check_being(b, sheet):
    cited = b.get("evidence")
    if not isinstance(cited, dict):
        return ["evidence is not an object"]
    if b.get("applies") == "no":
        bad, need = [], ["applies"]
    elif b.get("applies") == "yes":
        bad, need = {"standing": check_standing, "events": check_events}[sheet](b)
    else:
        return [f"applies: {b.get('applies')!r}"]
    return bad + [f"no evidence for {k}" for k in need if not is_text(cited.get(k))]


def main():
    folder = Path(sys.argv[1])
    task = json.loads((folder / "works.json").read_text(encoding="utf-8"))
    bad = []
    for i, ids in task["works"].items():
        for sheet in task["sheets"]:
            path = folder / f"{i}.{sheet}.json"
            if not path.exists():
                bad.append(f"{path.name}: missing")
                continue
            try:
                w = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as err:
                bad.append(f"{path.name}: does not parse: {err}")
                continue
            if w.get("imdb_id") != i or not isinstance(w.get("doubts"), list) or not isinstance(w.get("beings"), list):
                bad.append(f"{path.name}: imdb_id, doubts or beings")
                continue
            if [b.get("id") for b in w["beings"]] != ids:
                bad.append(f"{path.name}: beings must be {ids}, in this order")
            bad += [f"{path.name} {b.get('id')}: {x}" for b in w["beings"] for x in check_being(b, sheet)]
    print("\n".join(bad) or f"ok, {len(task['works'])} works")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
