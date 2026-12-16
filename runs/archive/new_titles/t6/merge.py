"""Merge batch files into texts_patch.json and evaluation.json."""
import json, glob, re, pathlib
here = pathlib.Path(__file__).parent
root = here.parents[2]
inp = json.load(open(here / "input.json"))
rated = {x["id"]: x["rated"] for x in inp}
patch, ev = {}, {}
for f in sorted(glob.glob(str(here / "batches" / "*.json"))):
    for tid, d in json.load(open(f)).items():
        first = open(root / "data/dossiers" / f"{tid}.md").readline()
        urls = [u.strip() for u in re.search(r"sources:(.*?)-->", first).group(1).split(",")]
        srcs = d.get("sources") or urls
        assert all(s in urls for s in srcs), (tid, srcs)
        txt = lambda t: {"text": t, "origin": "ai", "reviewed": "no", "sources": srcs}
        p = {"plot.en": txt(d["plot"]), "genetics_summary.en": txt(d["gen"])}
        if "title_en" in d:
            p["title.en"] = d["title_en"]
        patch[tid] = p
        e = dict(d["eval"])
        e["sources"] = srcs
        if rated[tid]:
            keys = ["practitioners", "intervention_outcome", "overall_portrayal", "themes", "confidence", "sources", "amendments"]
            e.setdefault("amendments", [])
        else:
            keys = ["themes", "confidence", "sources"]
        assert set(keys) <= set(e), (tid, set(keys) - set(e))
        ev[tid] = {k: e[k] for k in keys}
json.dump(patch, open(here / "texts_patch.json", "w"), indent=1, ensure_ascii=False)
json.dump(ev, open(here / "evaluation.json", "w"), indent=1, ensure_ascii=False)
missing = [x["id"] for x in inp if x["id"] not in ev]
print(len(ev), "done; missing:", len(missing))
for tid, p in patch.items():
    for k in ("plot.en", "genetics_summary.en"):
        n = len(p[k]["text"].split())
        if not (70 <= n <= 190): print("length", tid, k, n)
