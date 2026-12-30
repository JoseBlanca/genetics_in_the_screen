"""Check one coder's files against the sheet. Run: uv run runs/psychology_split/check.py <folder of the coder>"""

import json
import re
import sys
from pathlib import Path

VALUES = {"positive", "negative", "mixed", "neutral", "not_shown", "cannot_tell"}
KINDS = ("care", "imposed_care", "experiment", "other_ends")


def find_problems(answer, imdb_id, expected, known):
    keys = {"imdb_id", "acts", "doubts", *KINDS}
    if set(answer) - {"adjudication"} != keys:
        return [f"keys must be exactly {sorted(keys)}"]
    bad, acts = [], answer["acts"]
    if answer["imdb_id"] != imdb_id or not isinstance(answer["doubts"], list):
        bad.append("imdb_id or doubts")
    if set(acts) != {*KINDS, "not_sorted"}:
        return [*bad, "acts needs exactly the five lists"]
    given = {order for orders in acts.values() for order in orders}
    if expected - given or given - known:
        bad.append(f"missing acts {sorted(expected - given)}, unknown acts {sorted(given - known)}")
    if given - expected and not answer["doubts"]:
        bad.append(f"acts outside activity_acts not named in doubts: {sorted(given - expected)}")
    if double := set(acts["not_sorted"]) & {order for kind in KINDS for order in acts[kind]}:
        bad.append(f"not_sorted acts with another kind: {sorted(double)}")
    for kind in KINDS:
        value = answer[kind]["value"]
        if value not in VALUES or not answer[kind]["reason"].strip():
            bad.append(f"{kind}: value {value!r} or no reason")
        if acts[kind] and value == "not_shown":
            bad.append(f"{kind}: not_shown with acts")
        if not acts[kind] and value != "not_shown" and not answer["doubts"]:
            bad.append(f"{kind}: judged with no act, and doubts does not say which one is missing")
    return bad


def main():
    folder = Path(sys.argv[1])
    ids = re.findall(r"^- (tt\d+)", (folder / "works.md").read_text(encoding="utf-8"), re.M)
    bad = []
    for imdb_id in ids:
        path = folder / f"{imdb_id}.json"
        if not path.exists():
            bad.append(f"{imdb_id}: missing")
            continue
        packet = json.loads((folder.parents[1] / "packets" / imdb_id / "acts.json").read_text(encoding="utf-8"))
        try:
            bad += [f"{imdb_id}: {b}" for b in find_problems(json.loads(path.read_text(encoding="utf-8")), imdb_id, set(packet["activity_acts"]), {a["order"] for a in packet["acts"]})]
        except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
            bad.append(f"{imdb_id}: not in the sheet's format ({type(error).__name__}: {error})")
    print("\n".join(bad) or f"ok, {len(ids)} works")
    sys.exit(bool(bad) or not ids)


if __name__ == "__main__":
    main()
