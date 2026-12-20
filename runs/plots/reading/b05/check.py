import json, re, gzip
from pathlib import Path
d = json.loads(Path("runs/plots/reading/b05/marks.json").read_text())
st = [s for s in json.loads(Path("runs/plots/reading/stories.json").read_text()) if s["batch"]=="b05"]
assert [(s["imdb_id"],s["title"],s["story"]) for s in st] == [(s["imdb_id"],s["title"],s["story"]) for s in d]
bad = 0
for s in d:
    assert len(s["moves"]) == 23
    yes = {k for k,v in s["moves"].items() if v["mark"]=="yes"}
    assert set(s["order"]) == yes and len(s["order"]) == len(yes), (s["story"], yes ^ set(s["order"]))
    for k,v in s["moves"].items():
        assert v["mark"] in ("yes","no","unsure")
        if v["mark"] != "no":
            hits = re.findall(r'"(.+)" \[([^\]]+)\]$', v["why"])
            assert hits, (s["story"], k)
            q, f = hits[0]
            p = Path(f)
            t = gzip.open(p,"rt").read() if f.endswith(".gz") else p.read_text()
            norm = lambda x: re.sub(r"\s+"," ",x)
            if norm(q) not in norm(t):
                bad += 1; print("MISSING", s["story"], k, q[:80], f)
print("bad", bad)
