"""Check one reader's files against its sheet. Run: uv run runs/research_views/check.py <folder of the reader>"""
import json
import re
import sys
from pathlib import Path

TARGETS = {"finding_out", "holding", "telling", "means", "making", "later_use", "unclear"}
QUESTIONS = {"finds_out", "makes_or_changes", "tried_on_somebody", "subjects_hurt", "without_agreement", "researcher_hurt", "animals_hurt", "others_hurt_later", "used_by_others", "good_comes", "blocked", "risk_only"}


def is_text(x):
    return isinstance(x, str) and bool(x.strip())


def find_reason_problems(d):
    if set(d) != {"imdb_id", "entries", "main_objection", "main_approval", "harmless_finding", "doubts"}:
        return ["keys"]
    bad = []
    for n, e in enumerate(d["entries"], 1):
        if set(e) != {"kind", "target", "also", "how", "who", "work", "weight", "passage"}:
            bad.append(f"entry {n}: keys")
        elif (e["kind"] not in {"objection", "approval"} or e["target"] not in TARGETS or not set(e["also"]) <= TARGETS - {e["target"]} or e["how"] not in {"said", "shown"}
              or e["work"] not in {"backs", "rejects", "leaves_open"} or e["weight"] not in {"central", "passing"} or not is_text(e["who"]) or not is_text(e["passage"]) or e["passage"] == "none"):
            bad.append(f"entry {n}: a value outside the sheet, or no passage")
    if bad:
        return bad
    for key, kind in (("main_objection", "objection"), ("main_approval", "approval")):
        backed = {e["target"] for e in d["entries"] if e["kind"] == kind and e["work"] == "backs"}
        if d[key] not in (backed or {"none"}):
            bad.append(f"{key} must be the target of a backed entry, and none only when there is none")
    h = d["harmless_finding"]
    if set(h) != {"answer", "passage"} or h["answer"] not in {"approves", "objects", "silent"} or not is_text(h["passage"]) or (h["answer"] == "silent") != (h["passage"] == "none"):
        bad.append("harmless_finding")
    return bad


def find_event_problems(d):
    if set(d) != {"imdb_id", "research", "answers", "doubts"} or not is_text(d["research"]) or set(d["answers"]) != QUESTIONS:
        return ["keys, research or questions"]
    bad = []
    for q, a in d["answers"].items():
        if set(a) != {"answer", "basis", "evidence"} or a["answer"] not in {"yes", "no", "not_told"} or a["basis"] not in {"shown", "said", "none"} or not is_text(a["evidence"]):
            bad.append(q)
        elif a["answer"] == "yes" and (a["basis"] == "none" or a["evidence"] == "none") or a["answer"] == "no" and "none" in (a["basis"], a["evidence"]) or a["answer"] == "not_told" and a["basis"] != "none":
            bad.append(f"{q}: basis or evidence does not fit the answer")
    return bad


def main():
    folder = Path(sys.argv[1])
    find = find_event_problems if folder.name.startswith("events") else find_reason_problems
    ids = re.findall(r"^- (tt\d+)", (folder / "works.md").read_text(encoding="utf-8"), re.M)
    bad = []
    for i in ids:
        path = folder / f"{i}.json"
        if not path.exists():
            bad.append(f"{i}: missing")
            continue
        try:
            d = json.loads(path.read_text(encoding="utf-8"))
            bad += [f"{i}: {b}" for b in find(d)]
            if d["imdb_id"] != i or not isinstance(d["doubts"], list):
                bad.append(f"{i}: imdb_id or doubts")
        except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
            bad.append(f"{i}: not in the sheet's format ({type(error).__name__}: {error})")
    print("\n".join(bad) or f"ok, {len(ids)} works")
    sys.exit(bool(bad) or not ids)


if __name__ == "__main__":
    main()
