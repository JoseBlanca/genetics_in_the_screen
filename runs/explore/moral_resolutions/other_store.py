"""Inquiry against intervention outside v1: MT-A2 with knowledge for science or mankind, and MT-A1, in the settled works of the
comparison groups (runs/shared/codings: medicine, naturalists, psychology...) that are not in v1. Same key and answers, other thread rule. Prints only.
Run: uv run runs/explore/moral_resolutions/other_store.py"""
import collections
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
v1 = {r["imdb_id"] for r in csv.DictReader((ROOT / "results/why_they_fear_us/v1/inputs/codings/works.csv").open(encoding="utf-8"))}
c, w, dropped = collections.Counter(), collections.defaultdict(set), 0
for p in sorted((ROOT / "runs/shared/codings").glob("*/conflicts.json")):
    if p.parent.name in v1:
        dropped += 1
        continue
    exp = {q["id"]: set(q.get("expertise", [])) for q in json.loads((p.parent / "facts.json").read_text(encoding="utf-8"))["participants"]}
    for e in json.loads(p.read_text(encoding="utf-8"))["entries"]:
        if e["code"] == "MT-A1":
            kind = "making (A1)"
        elif e["code"] == "MT-A2" and e["poles"][1]["whose"] in {"science", "humankind"}:
            kind = "inquiry (A2, science or mankind)"
        else:
            continue
        science = any(exp.get(b, set()) & {"scientist", "naturalist", "explorer"} for b in e["poles"][1]["bearers"])
        for frame in ["all"] + (["scientist bears pole 2, opposition"] if science and e["mode"] == "opposition" else []):
            c[frame, kind, e["answer"]] += 1
            w[frame, kind].add(p.parent.name)
print("works also in v1, left out", dropped)
for k in sorted(w):
    print(k, "works", len(w[k]), {a: n for (f, q, a), n in c.items() if (f, q) == k})
