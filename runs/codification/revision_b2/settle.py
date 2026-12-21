"""Scratch: settle the revised facts and judgements into works/codings/, with derived.json and meta.json."""
import json, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R/"code/codification")); H = Path(__file__).parent
import derive_common as C, derive_portrayal as D
out = []
for f in sorted((H/"merged/all").glob("*.facts.json")):
    i = f.name.split(".")[0]; d = R/"works/codings"/i; j = f.with_name(f"{i}.judgements.json")
    ju = j if j.exists() else d/"judgements.json"
    der, rep = D.derive(C.load_json(ju), i, C.Facts(C.load_json(f)), C.Conflicts(C.load_json(d/"conflicts.json")))
    assert not rep.as_dict()["errors"], (i, rep.as_dict()["errors"])
    out.append((i, d, f, j, der))
for i, d, f, j, der in out:
    m = json.load(open(d/"meta.json")); rev = json.load(open(f))["revision"]
    m["sources"]["facts"] = str(f.relative_to(R)); shutil.copy(f, d/"facts.json")
    if j.exists(): m["sources"]["judgements"] = str(j.relative_to(R)); shutil.copy(j, d/"judgements.json")
    if json.load(open(d/"derived.json")) != der:
        (d/"derived.json").write_text(json.dumps(der, ensure_ascii=False, indent=1) + "\n"); m["sources"]["derived"] = "derived from the settled files, " + str((H/"settle.py").relative_to(R))
    m["rules_version"] = "facts: draft of 2026-12-20 (pending items 1 and 5-9 applied by revision); " + m["rules_version"].removeprefix("facts: draft of 2026-12-20 (pending items 1 and 5-9 applied by revision); ")
    m["settled"] = "2026-12-20"; (d/"meta.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n")
print(len(out), "settled;", sum(x[3].exists() for x in out), "with new judgements")
