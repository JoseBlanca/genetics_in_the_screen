"""Check one coder's files. Run: uv run runs/activity/check.py runs/activity/main/coders/<name>"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; d = Path(sys.argv[1])
V = {"positive","negative","mixed","neutral","not_shown","cannot_tell"}; bad = []
ids = re.findall(r"^- (tt\d+)", (d/"works.md").read_text(encoding="utf-8"), re.M)
for i in ids:
    f = d/f"{i}.json"
    if not f.exists(): bad.append(f"{i}: missing"); continue
    x = json.loads(f.read_text(encoding="utf-8"))
    known = {a["order"] for a in json.loads((HERE/"main/packets"/i/"facts.json").read_text(encoding="utf-8"))["actions"]}
    if x.get("imdb_id") != i or not isinstance(x.get("doubts"), list): bad.append(f"{i}: imdb_id or doubts")
    lists = []
    for k in ("research","application"):
        a = x[k]; lists.append(set(a["acts"]))
        if a["value"] not in V: bad.append(f"{i}: {k} value {a['value']!r}")
        if not a["reason"].strip(): bad.append(f"{i}: {k} no reason")
        if set(a["acts"]) - known: bad.append(f"{i}: {k} unknown acts {set(a['acts'])-known}")
        if a["value"] == "not_shown" and a["acts"]: bad.append(f"{i}: {k} not_shown with acts")
    if set(x["acts_in_both"]) != lists[0] & lists[1]: bad.append(f"{i}: acts_in_both is not the acts in both lists: {sorted(lists[0]&lists[1])}")
print("\n".join(bad) or f"ok, {len(ids)} works"); sys.exit(bool(bad))
