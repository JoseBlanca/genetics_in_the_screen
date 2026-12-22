"""Scratch: settle the facts and the adjudicated conflicts of the five nature-nurture works of batch 2
(coded with tags only) into works/codings/<id>/ (the curator, 2026-12-22); meta.json gains their sources.
Run: uv run runs/codification/nn_batch2/settle.py"""
import json, shutil
from pathlib import Path
H = Path(__file__).parent; R = H.parents[2]
IDS = ["tt0064285", "tt0087365", "tt0096386", "tt0708779", "tt2073016"]
NOTE = "facts and conflicts coded 2026-12-22 in runs/codification/nn_batch2 (tags_only track gains them); "
for i in IDS:
    d = R / "works/codings" / i
    src = {"facts": H / "facts/facts-b01-c1" / f"{i}.facts.json", "conflicts": H / "conflicts/conflicts-b01-adj" / f"{i}.conflicts.json"}
    meta = json.load(open(d / "meta.json"))
    for s, p in src.items():
        shutil.copy(p, d / f"{s}.json"); meta["sources"][s] = str(p.relative_to(R))
    meta["agents"].update({"facts": [{"name": "facts-b01-c1", "role": "coder", "model": "opus"}],
                           "conflicts": [{"name": n, "role": r, "model": "opus"} for n, r in
                                         (("conflicts-b01-c1", "coder"), ("conflicts-b01-c2", "coder"), ("conflicts-b01-adj", "adjudicator"))]})
    meta["rules_version"] = NOTE + meta["rules_version"].removeprefix(NOTE)
    (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
print(len(IDS), "settled")
