"""Check the plot fields in a coder's folder. Run: uv run runs/plots/sequences/check_fields.py FOLDER"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3] / "works" / "codings"

def in_order(actions):
    """The `order` numbers in story order: an action added later stands after the one it names."""
    out = [a["order"] for a in actions if "placed_after" not in a]
    for a in actions:
        if "placed_after" in a: out.insert(out.index(a["placed_after"]) + 1 if a["placed_after"] in out else 0, a["order"])
    return out
def find_problems(d, name):
    if set(d) != {"imdb_id", "entries"} or d["imdb_id"] != name: return ["needs exactly imdb_id (the file name) and entries"]
    F = json.loads((ROOT / name / "facts.json").read_text(encoding="utf-8")); order = in_order(F["actions"]); ids = {p["id"] for p in F["participants"]}
    units = {u["label"] for u in F["units"]} or {"not_applicable"}; bad = []
    if sorted(e.get("unit", "") for e in d["entries"]) != sorted(units): bad.append(f"entries must be for {sorted(units)}")
    for e in d["entries"]:
        if set(e) != {"unit", "central", "turning_points", "missing_turns", "doubts"}: bad.append(f"fields differ: {sorted(e)}"); continue
        t = e["turning_points"]
        if e["central"] not in ids | {"none"}: bad.append(f"central {e['central']} is no participant")
        if unknown := [x for x in t if x not in order]: bad.append(f"no such actions: {unknown}")
        elif [order.index(x) for x in t] != sorted({order.index(x) for x in t}): bad.append("turning_points repeated or not in story order")
        if len(t) > 5 or len(t) < 3 and not e["doubts"]: bad.append(f"{len(t)} turning points: 3 to 5, or fewer with a doubt")
        if not all(isinstance(x, str) and x for k in ("missing_turns", "doubts") for x in e[k]): bad.append("missing_turns and doubts are lists of sentences")
    return bad
if __name__ == "__main__":
    files = sorted(Path(sys.argv[1]).glob("tt*.json")); n = 0
    for f in files:
        bad = find_problems(json.loads(f.read_text(encoding="utf-8")), f.stem); n += bool(bad)
        for b in bad: print(f.stem, b)
    print(len(files), "files,", n, "with problems")
