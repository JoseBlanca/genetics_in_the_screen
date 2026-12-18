"""Collect the settled tags of the second revision batch into derived_b2/tags_settled/.

Takes batch2/<agent>/<id>.tags.json and fills `eugenic_enhancement` where the older hand files lacked
it from batch2/batch2-eugenh/eugenic_enhancement.json.
Usage: uv run runs/codification/trial100/collect_tags_b2.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
out = HERE / "derived_b2/tags_settled"
out.mkdir(parents=True, exist_ok=True)
eh = json.loads((HERE / "batch2/batch2-eugenh/eugenic_enhancement.json").read_text())
n = 0
for a in json.loads((HERE / "batch2/plan.json").read_text()):
    for w in a["works"]:
        d = json.loads((HERE / "batch2" / a["name"] / f"{w}.tags.json").read_text())
        if "eugenic_enhancement" not in d["tags"]:
            e = eh[w]
            d["tags"]["eugenic_enhancement"] = e["value"]
            if e["value"] == "yes":
                d.setdefault("evidence", {})["eugenic_enhancement"] = e["evidence"]
            d.setdefault("settled", []).append({"tag": "eugenic_enhancement", "value": e["value"], "rule": "none",
                                               "hand": "missing", "reason": e["reason"]})
        (out / f"{w}.tags.json").write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
        n += 1
print(n, "settled tag files in", out)
