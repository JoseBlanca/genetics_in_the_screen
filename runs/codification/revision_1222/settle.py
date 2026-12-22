"""Scratch: settle the targeted revision of 2026-12-22 (merged/<id>/) into works/codings/<id>/: the revised
files, derived.json re-derived from the settled files, and meta.json (sources, rules_version, settled).
Derives everything first and stops on any derivation error before writing.
Run: uv run runs/codification/revision_1222/settle.py"""
import json, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R/"code/codification")); H = Path(__file__).parent
import derive_common as C, derive_portrayal as D
NOTE = "revision of 2026-12-22 (AC-H1 restated, portrayal cure rule, W6b, carry-over, trait origin) applied; "
FILES = ("facts", "conflicts", "judgements", "warnings")
plan = []
for m in sorted(p for p in (H/"merged").iterdir() if p.is_dir()):
    i = m.name; d = R/"works/codings"/i
    use = {s: (m/f"{s}.json" if (m/f"{s}.json").exists() else d/f"{s}.json") for s in FILES}
    der = None
    if use["judgements"].exists() and (d/"derived.json").exists():
        der, rep = D.derive(C.load_json(use["judgements"]), i, C.Facts(C.load_json(use["facts"])),
                            C.Conflicts(C.load_json(use["conflicts"])))
        assert not rep.as_dict()["errors"], (i, rep.as_dict()["errors"])
    plan.append((i, d, m, der))
changed_derived = 0
for i, d, m, der in plan:
    meta = json.load(open(d/"meta.json"))
    for s in FILES:
        if (m/f"{s}.json").exists():
            shutil.copy(m/f"{s}.json", d/f"{s}.json"); meta["sources"][s] = str((m/f"{s}.json").relative_to(R))
    if der is not None and json.load(open(d/"derived.json")) != der:
        (d/"derived.json").write_text(json.dumps(der, ensure_ascii=False, indent=1) + "\n")
        meta["sources"]["derived"] = "derived from the settled files, " + str((H/"settle.py").relative_to(R))
        changed_derived += 1
    meta["rules_version"] = NOTE + meta["rules_version"].removeprefix(NOTE)
    meta["settled"] = "2026-12-22"
    (d/"meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
print(len(plan), "works settled;", changed_derived, "derived.json changed")
