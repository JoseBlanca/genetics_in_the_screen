"""Check one coder's files against the sheet of its pass (facts or view, from the folder's name). Run: uv run runs/treatments/check.py <folder of the coder>"""
import json
import re
import sys
from pathlib import Path

ONE = {
    "given": {"yes", "stopped", "not_told"}, "benefit": {"yes", "no", "not_told"}, "harm": {"yes", "no", "not_told"},
    "lasts": {"yes", "lost_later", "not_told", "not_applicable"},
    "stance": {"agreed", "guardian_agreed", "against_will", "deceived_or_not_told", "cannot_decide", "not_stated"},
    "familiar": {"ordinary", "new", "untested", "not_told"}, "others_pay": {"nobody", "given", "taken", "unclear"}, "weight": {"main", "minor"},
}
VALUE = {"positive", "negative", "mixed", "neutral", "cannot_tell"}
MOST = 6


def find_facts_problems(d, packet):
    if set(d) != {"imdb_id", "treatments", "left_out", "doubts"}:
        return ["keys"]
    people, orders = {p["id"] for p in packet["participants"]}, {a["order"] for a in packet["acts"]}
    ts, bad = d["treatments"], []
    if len(ts) > MOST or [t["id"] for t in ts] != [f"T{n}" for n in range(1, len(ts) + 1)]:
        bad.append(f"ids T1, T2… in order, at most {MOST}")
    if ts and sum(t["weight"] == "main" for t in ts) != 1:
        bad.append("exactly one main treatment")
    if not ts and not d["doubts"]:
        bad.append("no treatment: say why in doubts")
    for t in ts:
        i = t["id"]
        if set(t) != {"id", "remedy", "recipients", "orders", "evidence", *ONE}:
            bad.append(f"{i}: keys")
            continue
        bad += [f"{i}: {k}" for k, v in ONE.items() if t[k] not in v]
        if not t["remedy"].strip() or not t["recipients"] or any(r not in people and not r.startswith("other: ") for r in t["recipients"]):
            bad.append(f"{i}: remedy or recipients")
        if not set(t["orders"]) <= orders or len(set(t["orders"])) != len(t["orders"]):
            bad.append(f"{i}: orders")
        if set(t["evidence"]) != {"benefit", "harm", "others_pay"} or not all(e.strip() for e in t["evidence"].values()):
            bad.append(f"{i}: evidence")
        if (t["benefit"] == "yes") == (t["lasts"] == "not_applicable"):
            bad.append(f"{i}: lasts does not fit benefit")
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
            or not t["reason"].strip() or "cannot_tell" in (t["value"], t["without_cost_to_others"]) and t["value"] != t["without_cost_to_others"]]


def main():
    folder = Path(sys.argv[1])
    ids = re.findall(r"^- (tt\d+)", (folder / "works.md").read_text(encoding="utf-8"), re.M)
    bad = []
    for i in ids:
        path = folder / f"{i}.json"
        if not path.exists():
            bad.append(f"{i}: missing")
            continue
        packet = folder.parents[1] / "packets" / i
        try:
            d = json.loads(path.read_text(encoding="utf-8"))
            if folder.name.startswith("view"):
                found = find_view_problems(d, json.loads((packet / "treatments.json").read_text(encoding="utf-8")))
            else:
                found = find_facts_problems(d, json.loads((packet / "acts.json").read_text(encoding="utf-8")))
            bad += [f"{i}: {b}" for b in found + ([] if d["imdb_id"] == i else ["imdb_id"])]
        except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
            bad.append(f"{i}: not in the sheet's format ({type(error).__name__}: {error})")
    print("\n".join(bad) or f"ok, {len(ids)} works")
    sys.exit(bool(bad) or not ids)


if __name__ == "__main__":
    main()
