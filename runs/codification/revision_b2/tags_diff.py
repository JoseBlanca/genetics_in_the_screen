"""Scratch: the fact-derived tags under the old and the revised facts, against the stored tags."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R/"code/codification")); H = Path(__file__).parent
import derive_tags as T
for f in sorted((H/"merged/all").glob("*.facts.json")):
    i = f.name.split(".")[0]; d = R/"works/codings"/i; st = json.load(open(d/"tags.json")); con = json.load(open(d/"conflicts.json"))
    def run(p):
        res = T.Result(); T.derive_from_facts(T.Facts(json.load(open(p))), res); return res
    a, b = run(d/"facts.json"), run(f)
    for t in b.tags:
        if a.tags.get(t) != b.tags[t]: print(i, st.get("title", ""), t, a.tags.get(t), "→", b.tags[t], "| stored", st["tags"].get(t), "|", b.basis[t][:250])
