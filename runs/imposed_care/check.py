"""Check one coder's files against the sheet of its pass (facts or view, from the folder's name). Run: uv run runs/imposed_care/check.py <folder of the coder>"""
import json
import re
import sys
from pathlib import Path

STANCE = {"agreed", "reluctant", "pressed", "refused", "tricked_in", "deceived_within", "not_told", "cannot_decide", "declined", "not_stated", "no_patient"}
FORCED = {"pressed", "refused", "tricked_in", "deceived_within", "not_told"}
BY = {"practitioner", "institution", "court_or_police", "family", "employer_or_school", "other"}
SERVES = {"patient", "safety_of_others", "knowledge", "other_end", "not_told"}
ONE = {"confined": {"yes", "no", "not_told"}, "by_whom": {"practitioner", "impostor_means_to_help", "impostor_other", "other_person", "not_told"}, "patient_outcome": {"benefit", "harm", "both", "none", "not_told"}, "others_harmed": {"yes", "no"}}
VALUE = {"positive", "negative", "mixed", "neutral", "cannot_tell"}


def find_problems(d, i, expected, view):
    if set(d) != {"imdb_id", "acts", "doubts"} | (set() if view else {"missing"}):
        return ["keys"]
    bad = [] if d["imdb_id"] == i else ["imdb_id"]
    if sorted(a["order"] for a in d["acts"]) != sorted(expected):
        bad.append(f"orders must be exactly {sorted(expected)}, once each")
    for a in d["acts"]:
        o = a["order"]
        if view:
            if set(a) != {"order", "value", "reason"} or a["value"] not in VALUE or not a["reason"].strip():
                bad.append(f"act {o}")
            continue
        if set(a) != {"order", "stance", "imposed_by", "serves", "evidence", *ONE}:
            bad.append(f"act {o}: keys")
            continue
        if not a["stance"] or not set(a["stance"]) <= STANCE or not a["serves"] or not set(a["serves"]) <= SERVES or not a["evidence"].strip():
            bad.append(f"act {o}: stance, serves or evidence")
        forced = bool(FORCED & set(a["stance"]))
        if forced and (not a["imposed_by"] or not set(a["imposed_by"]) <= BY) or not forced and a["imposed_by"] != ["nobody"]:
            bad.append(f"act {o}: imposed_by does not fit the stance")
        bad += [f"act {o}: {k}" for k, v in ONE.items() if a[k] not in v]
    return bad


def main():
    folder = Path(sys.argv[1])
    view = folder.name.startswith("view")
    ids = re.findall(r"^- (tt\d+)", (folder / "works.md").read_text(encoding="utf-8"), re.M)
    bad = []
    for i in ids:
        path = folder / f"{i}.json"
        if not path.exists():
            bad.append(f"{i}: missing")
            continue
        packet = json.loads((folder.parents[1] / "packets" / i / "acts.json").read_text(encoding="utf-8"))
        try:
            bad += [f"{i}: {b}" for b in find_problems(json.loads(path.read_text(encoding="utf-8")), i, packet["activity_acts"], view)]
        except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
            bad.append(f"{i}: not in the sheet's format ({type(error).__name__}: {error})")
    print("\n".join(bad) or f"ok, {len(ids)} works")
    sys.exit(bool(bad) or not ids)


if __name__ == "__main__":
    main()
