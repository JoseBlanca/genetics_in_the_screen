"""Check one coder's files against its sheet. Run: uv run runs/being_pilot/check.py runs/being_pilot/main/coders/<agent>"""
import json
import sys
from pathlib import Path

ABLE = {"yes", "no", "disputed", "not_shown"}
ONE = {"kind": {"human", "part_human", "animal", "other", "plant", "microbe"}, **dict.fromkeys(("feels", "knows_itself", "plans", "uses_language", "has_bonds"), ABLE),
       "by_characters": {"all", "divided", "none", "not_at_issue"}, "by_the_work": {"somebody", "something", "both", "not_shown"}, "made_to_be_used": {"yes", "partly", "no", "not_shown"},
       "used": {"yes", "attempted", "no", "not_shown"}, "agrees_to_use": {"yes", "no", "cannot", "changes", "not_shown", "not_applicable"},
       "out_of_control": {"yes", "attempted", "no", "never_controlled", "not_shown"}, "shown_as": {"threat", "liberation", "both", "neither", "not_applicable"}}
MANY = {"made_for": {"labour", "fighting", "body_parts", "food_or_material", "spectacle_or_sale", "experiment", "reproduction", "company", "its_own_good", "other", "none_stated"},
        "how": {"escapes", "is_let_out", "disobeys", "attacks_maker_or_keeper", "attacks_others", "multiplies_or_spreads", "none"},
        "blamed": {"the_being", "its_maker", "its_user_or_keeper", "whoever_let_it_out", "nobody", "not_applicable"}}
CITED = ("feels", "knows_itself", "plans", "uses_language", "has_bonds", "by_characters", "by_the_work", "made_to_be_used", "used", "out_of_control", "shown_as")
WARNING = {"present": {"yes", "no"}, "weight": {"central", "passing", "not_applicable"}, "how": {"shown", "voiced", "both", "not_applicable"}, "stance": {"endorsed", "rejected", "open", "not_applicable"}}
KINDS = {"human", "part_human", "animal", "other"}


def check_being(b):
    bad = [f"{k}: {b.get(k)!r}" for k, v in ONE.items() if b.get(k) not in v]
    bad += [f"{k}: {b.get(k)!r}" for k, v in MANY.items() if not isinstance(b.get(k), list) or not b[k] or not set(b[k]) <= v]
    bad += [f"{k} is not a list" for k in ("deniers", "used_by") if not isinstance(b.get(k), list)]
    cited = b.get("evidence")
    if not isinstance(cited, dict):
        return [*bad, "evidence is not an object"]
    bad += [f"no evidence for {k}" for k in CITED if b.get(k) not in {"not_shown", "not_applicable", "not_at_issue"} and not str(cited.get(k) or "").strip()]
    if (b.get("shown_as") == "not_applicable") != (b.get("out_of_control") in {"no", "never_controlled", "not_shown"}):
        bad.append("shown_as is not_applicable exactly when out_of_control is no, never_controlled or not_shown")
    if b.get("used") == "no" and b.get("agrees_to_use") != "not_applicable":
        bad.append("agrees_to_use must be not_applicable when used is no")
    return bad


def check_warning(w):
    bad = [f"{k}: {w.get(k)!r}" for k, v in WARNING.items() if w.get(k) not in v]
    yes = w.get("present") == "yes"
    if any((w.get(k) == "not_applicable") == yes for k in ("weight", "how", "stance")):
        bad.append("weight, how and stance are not_applicable exactly when present is no")
    if not isinstance(w.get("about"), list) or not set(w["about"]) <= KINDS or bool(w["about"]) != yes:
        bad.append(f"about: {w.get('about')!r}")
    if not isinstance(w.get("evidence"), list) or (yes and not w["evidence"]):
        bad.append("evidence")
    return bad if str(w.get("sentence") or "").strip() else [*bad, "no sentence"]


def main():
    folder = Path(sys.argv[1])
    bad, works = [], json.loads((folder / "works.json").read_text(encoding="utf-8"))
    for i, ids in works.items():
        path = folder / f"{i}.json"
        if not path.exists():
            bad.append(f"{i}: missing")
            continue
        try:
            w = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            bad.append(f"{i}: does not parse: {err}")
            continue
        if w.get("imdb_id") != i or not isinstance(w.get("doubts"), list):
            bad.append(f"{i}: imdb_id or doubts")
        if ids:
            if [b.get("id") for b in w.get("beings", [])] != ids:
                bad.append(f"{i}: beings must be {ids}, in this order")
            bad += [f"{i} {b.get('id')}: {x}" for b in w.get("beings", []) for x in check_being(b)]
        else:
            bad += [f"{i}: {x}" for x in check_warning(w)]
    print("\n".join(bad) or f"ok, {len(works)} works")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
