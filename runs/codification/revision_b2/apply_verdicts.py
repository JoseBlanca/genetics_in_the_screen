"""Scratch: apply the two consistency revisers' verdicts to the revised facts in rev_bNN/ and write merged/all/."""
import json, re, shutil
from pathlib import Path
H = Path(__file__).parent
files = {f.name.split(".")[0]: f for f in H.glob("rev_b[0-9]*/*.facts.json")}
backup = H/"before_verdicts"; backup.mkdir(exist_ok=True)
for f in files.values():
    if not (backup/f.name).exists(): shutil.copy(f, backup/f.name)
new = {i: json.load(open(backup/f.name)) for i, f in files.items()}
old = {i: json.load(open(H/"input"/f.name)) for i, f in files.items()}
# kept as changes: their other traits change after the same act
KEEP_CHANGE = {("tt0374455","AN"),("tt0374455","WC"),("tt2122656","GA"),("tt0459392","PA"),("tt4303142","MA"),("tt4303142","TE"),("tt3570210","SCAV"),("tt0610945","WL")}
log = []
def record(d, rule, where, field, before, after, reason):
    d["revision"] = [r for r in d["revision"] if not (r["where"] == where and r["field"] == field)]
    if json.dumps(before) != json.dumps(after):
        s = lambda v: v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
        d["revision"].append({"rule": rule, "where": where, "field": field, "before": s(before), "after": s(after), "reason": reason})
for v in json.load(open(H/"consistency_5/verdicts.json")):
    if v["verdict"] == "keep": continue
    i, pid = v["imdb_id"], v["where"].split()[-1]; assert v["where"].startswith("participant")
    if (i, pid) in KEEP_CHANGE: log.append(f"{i} {pid}: not applied (other traits change after the same act)"); continue
    d = new[i]; p = next(p for p in d["participants"] if p["id"] == pid); o = next(p for p in old[i]["participants"] if p["id"] == pid)
    ch = [c for c in p["changes"] if c["trait"] != "origin"]
    if v["verdict"] == "undo": p["origin"] = o["origin"]; p["changes"] = ch + [c for c in o["changes"] if c["trait"] == "origin"]
    elif v["to"] == "origin: altered": p["origin"] = "altered"; p["changes"] = ch
    else:
        n = int(re.fullmatch(r"changes: altered after (\d+)", v["to"])[1]); p["origin"] = "natural"
        p["changes"] = ch + [{"trait": "origin", "value": "altered", "after": n, "because_of": [n]}]
    for k in ("origin", "changes"): record(d, 5, v["where"], k, o[k], p[k], v["reason"])
    log.append(f"{i} {pid}: {v['verdict']} {v['to']}")
for v in json.load(open(H/"consistency_8/verdicts.json")):
    if v["verdict"] == "keep": continue
    i, n = v["imdb_id"], int(v["where"].split()[-1]); d = new[i]
    a = next(a for a in d["actions"] if a["order"] == n); o = next((a for a in old[i]["actions"] if a["order"] == n), None)
    if o is None:
        assert v["verdict"] == "undo"
        cites = [b["order"] for b in d["actions"] if n in (b.get("caused_by") or [])] + [p["id"] for p in d["participants"] if f'"after": {n},' in json.dumps(p.get("changes", [])) or any(s.get("action") == n for s in p.get("story_end") or [] if isinstance(s, dict))]
        assert not cites, (i, n, cites)
        d["actions"] = [b for b in d["actions"] if b["order"] != n]; d["revision"] = [r for r in d["revision"] if r["where"] != v["where"]]
    elif v["verdict"] == "undo":
        for k in [k for k in a if a[k] != o.get(k)]: log.append(f"   {i} {n}: {k} back") 
        others = {r["field"] for r in d["revision"] if r["where"] == v["where"] and r["rule"] != 8}; assert not others - {"trait","agents"}, others
        a["evidence_extra"] = o["evidence_extra"]
        a["defies"] = [x for x in o["defies"] if x != "warning"] or ["none"]  # a mark older than the revision goes too
        record(d, 8, v["where"], "defies", o["defies"], a["defies"], v["reason"]); record(d, 8, v["where"], "evidence_extra", 0, 0, "")
    else:
        a["defies"] = [x for x in a["defies"] if x not in ("none", "not_stated")] + ["warning"]
        record(d, 8, v["where"], "defies", o["defies"], a["defies"], v["reason"])
    log.append(f"{i} action {n}: {v['verdict']} {v['to']}")
for i, f in files.items():
    s = json.dumps(new[i], ensure_ascii=False, indent=2) + "\n"; f.write_text(s); (H/"merged/all"/f.name).write_text(s)
(H/"verdicts_applied.txt").write_text("\n".join(log) + "\n"); print("\n".join(log))
