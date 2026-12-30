"""Check one coder's or third reader's files against the sheet of its pass, taken from the folder's name (facts, view, settlefacts, settleview).
Run: uv run runs/treatments/round/check.py <folder>"""
import hashlib
import json
import re
import sys
from pathlib import Path

from answers import MANY, ONE, VALUE, read_json

MOST = 6
OTHERS = {"other_person", "other_group", "other_animal"}
EVIDENCE = {"benefit", "harm", "pay"}


def find_treatment_problems(t, people, orders):
    if set(t) != {"id", "remedy", "recipients", "orders", "evidence", *ONE, *MANY}:
        return ["keys: " + ", ".join(sorted(set(t) ^ {"id", "remedy", "recipients", "orders", "evidence", *ONE, *MANY}))]
    bad = [k for k, v in ONE.items() if t[k] not in v]
    bad += [k for k, v in MANY.items() if not isinstance(t[k], list) or not set(t[k]) <= v or len(set(t[k])) != len(t[k])]
    pays = {t["pay_supply"], t["pay_test"], t["pay_crime"]}
    rules = {
        "remedy": bool(t["remedy"].strip()), "recipients": bool(t["recipients"]) and set(t["recipients"]) <= people | OTHERS,
        "orders": set(t["orders"]) <= orders and len(set(t["orders"])) == len(t["orders"]), "care is empty": bool(t["care"]),
        "evidence": set(t["evidence"]) == EVIDENCE and all(e.strip() for e in t["evidence"].values()),
        "lasts does not fit benefit": (t["benefit"] == "yes") != (t["lasts"] == "not_applicable"),
        "harm_from does not fit harm": (t["harm"] == "yes") != (t["harm_from"] == "not_applicable"),
        "no_harm_sign does not fit harm": (t["harm"] == "yes") == (t["no_harm_sign"] == "not_applicable"),
        "a death by the treatment not asked for is harm": t["died"] != "yes" or t["death_meant"] == "asked" or t["harm"] == "yes",
        "pay_risk does not fit who pays": (pays == {"nobody"}) == (t["pay_risk"] == "not_applicable"),
        "those who are deceived or forced do not give freely": not (t["pay_risk"] == "deceived" and pays & {"given", "taken", "unclear"} == {"given"}),
        "mindless_only, but nobody pays": "mindless_only" not in t["pay_note"] or pays != {"nobody"},
    }
    return bad + [k for k, ok in rules.items() if not ok]


def find_facts_problems(d, packet):
    if set(d) != {"imdb_id", "treatments", "left_out", "beyond_six", "doubts"}:
        return ["keys"]
    people, orders = {p["id"] for p in packet["participants"]}, {a["order"] for a in packet["acts"]}
    ts, bad = d["treatments"], []
    if len(ts) > MOST or [t["id"] for t in ts] != [f"T{n}" for n in range(1, len(ts) + 1)]:
        bad.append(f"ids T1, T2… in order, at most {MOST}")
    if ts and sum(t["weight"] == "main" for t in ts) != 1:
        bad.append("exactly one main treatment")
    if d["beyond_six"] and len(ts) != MOST:
        bad.append("beyond_six, but fewer than six treatments")
    if not ts and not d["doubts"]:
        bad.append("no treatment: say why in doubts")
    for t in ts:
        bad += [f"{t['id']}: {b}" for b in find_treatment_problems(t, people, orders)]
    used, out = {o for t in ts for o in t["orders"]}, set(d["left_out"])
    if used & out or not out <= orders or not set(packet["treatment_acts"]) <= used | out:
        bad.append("every order of treatment_acts in a treatment or in left_out, never in both")
    return bad


def find_view_problems(d, listed):
    if set(d) != {"imdb_id", "treatments", "doubts"}:
        return ["keys"]
    if sorted(t["id"] for t in d["treatments"]) != sorted(t["id"] for t in listed):
        return ["the treatments of treatments.json, once each"]
    return [t["id"] for t in d["treatments"] if set(t) != {"id", "value", "without_cost_to_others", "reason"} or t["value"] not in VALUE or t["without_cost_to_others"] not in VALUE
            or not t["reason"].strip() or (t["value"] == "cannot_tell") != (t["without_cost_to_others"] == "cannot_tell")]


def find_problems(d, i, packet, stage):
    """stage: facts or view."""
    found = find_view_problems(d, read_json(packet / "treatments.json")) if stage == "view" else find_facts_problems(d, read_json(packet / "acts.json"))
    return found + ([] if d["imdb_id"] == i else ["imdb_id"])


def find_settling_problems(folder, i, records):
    """The first answer was recorded before the coders' answers were given, and was not changed since."""
    seen = folder / "revealed.json"
    first = folder / f"{i}.first.json"
    if not first.exists() or not seen.exists() or i not in (log := read_json(seen)):
        return ["the coders' answers were not asked for with reveal.py"]
    bad = [] if hashlib.sha256(first.read_bytes()).hexdigest() == log[i] else ["the first answer was changed after the coders' answers were given"]
    ok = isinstance(records, list) and all(set(r) == {"what", "decision", "reason", "sheet_settles_it"} and r["sheet_settles_it"] in {"yes", "no"} for r in records)
    return bad if ok else [*bad, "adjudication"]


def main():
    folder = Path(sys.argv[1])
    stage = "view" if "view" in folder.name else "facts"
    ids = re.findall(r"^- (tt\d+)", (folder / "works.md").read_text(encoding="utf-8"), re.M)
    bad = []
    for i in ids:
        path = folder / f"{i}.json"
        if not path.exists():
            bad.append(f"{i}: missing")
            continue
        try:
            d = read_json(path)
            found = find_settling_problems(folder, i, d.pop("adjudication", None)) if folder.name.startswith("settle") else []
            bad += [f"{i}: {b}" for b in found + find_problems(d, i, folder.parents[1] / "packets" / i, stage)]
        except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
            bad.append(f"{i}: not in the sheet's format ({type(error).__name__}: {error})")
    print("\n".join(bad) or f"ok, {len(ids)} works")
    sys.exit(bool(bad) or not ids)


if __name__ == "__main__":
    main()
