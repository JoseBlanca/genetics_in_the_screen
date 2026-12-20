import json, re, gzip
d = json.load(open("runs/plots/reading/b06/marks.json"))
st = [s for s in json.load(open("runs/plots/reading/stories.json")) if s["batch"] == "b06"]
assert [(s["imdb_id"], s["title"], s["story"]) for s in st] == [(s["imdb_id"], s["title"], s["story"]) for s in d]
defs = open("runs/plots/reading/definitions.md").read()
names = re.findall(r"^\d+\. (\w+):", defs, re.M)
assert len(names) == 23
def text(p):
    return gzip.open(p, "rt").read() if p.endswith(".gz") else open(p).read()
for s in d:
    assert list(s["moves"]) == names, s["story"]
    yes = {m for m, v in s["moves"].items() if v["mark"] == "yes"}
    assert set(s["order"]) == yes and len(s["order"]) == len(yes), s["story"]
    for m, v in s["moves"].items():
        assert v["mark"] in ("yes", "no", "unsure")
        if v["mark"] == "no":
            continue
        files = re.findall(r"\(((?:works|cache)/[^)\s]+)\)", v["why"])
        assert files, (s["story"], m)
        quotes = re.findall(r'"([^"]+)"', v["why"])
        assert quotes, (s["story"], m)
        body = "".join(text(f) for f in files)
        for q in quotes:
            if q not in body:
                print("MISSING", s["story"], m, repr(q))
print("checked", len(d))
