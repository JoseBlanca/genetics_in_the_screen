"""Merge parts/*.json into texts_patch.json and evaluation.json."""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
inp = {t["id"]: t for t in json.loads((HERE / "input.json").read_text())}


def dossier_urls(tid):
    first = (ROOT / "data/dossiers" / f"{tid}.md").read_text().splitlines()[0]
    m = re.search(r"sources:\s*(.*?)\s*-->", first)
    return [u.strip() for u in m.group(1).split(",") if u.strip()]


texts, evals = {}, {}
for part in sorted((HERE / "parts").glob("*.json")):
    for tid, e in json.loads(part.read_text()).items():
        assert tid in inp, tid
        urls = dossier_urls(tid)
        src = [urls[i] for i in e["srci"]] if "srci" in e else urls
        gsrc = [urls[i] for i in e["gsrci"]] if "gsrci" in e else src
        patch = {
            "plot.en": {"text": e["plot"], "origin": "ai", "reviewed": "no", "sources": src},
            "genetics_summary.en": {"text": e["gen"], "origin": "ai", "reviewed": "no", "sources": gsrc},
        }
        if "title_en" in e:
            patch["title.en"] = e["title_en"]
        texts[tid] = patch
        ev_src = sorted(set(src) | set(gsrc), key=urls.index)
        if inp[tid]["rated"]:
            evals[tid] = {
                "practitioners": e["practitioners"],
                "intervention_outcome": {"value": e["outcome"][0], "rationale": e["outcome"][1]},
                "overall_portrayal": {"value": e["portrayal"][0], "rationale": e["portrayal"][1]},
                "themes": e["themes"],
                "confidence": e["confidence"],
                "sources": ev_src,
                "amendments": e.get("amendments", []),
            }
        else:
            evals[tid] = {"themes": e["themes"], "confidence": e["confidence"], "sources": ev_src}
        for k in ("plot", "gen"):
            n = len(e[k].split())
            if not (70 <= n <= 190):
                print(f"WARN {tid} {k} {n} words")

(HERE / "texts_patch.json").write_text(json.dumps(texts, indent=1, ensure_ascii=False) + "\n")
(HERE / "evaluation.json").write_text(json.dumps(evals, indent=1, ensure_ascii=False) + "\n")
print(f"{len(texts)} texts, {len(evals)} evals; missing: {sorted(set(inp) - set(evals))}")
