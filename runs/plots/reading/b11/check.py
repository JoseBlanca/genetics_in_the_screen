import json, gzip, re
R="/Users/jose/analyses/film_and_genetics/"
S=json.load(open(R+"runs/plots/reading/b11/marks.json"))
st={x["imdb_id"]:x for x in json.load(open(R+"runs/plots/reading/stories.json")) if x["batch"]=="b11"}
defs=open(R+"runs/plots/reading/definitions.md").read()
names=re.findall(r"^\d+\. (\w+):", defs, re.M); assert len(names)==23
assert {x["imdb_id"] for x in S}==set(st)
def read(f):
    return gzip.open(R+f,"rt").read() if f.endswith(".gz") else open(R+f).read()
bad=0
for x in S:
    s=st[x["imdb_id"]]; assert x["title"]==s["title"] and x["story"]==s["story"]
    assert set(x["moves"])==set(names)
    yes=[m for m,v in x["moves"].items() if v["mark"]=="yes"]
    assert sorted(yes)==sorted(x["order"]) and len(set(x["order"]))==len(x["order"]), x["imdb_id"]
    for m,v in x["moves"].items():
        assert v["mark"] in ("yes","no","unsure")
        if v["mark"]=="no": continue
        fm=re.search(r"\(([^()]+\.(?:txt|gz))\)\.?$", v["why"]); assert fm, (x["imdb_id"],m)
        txt=read(fm.group(1)).replace("''","'")
        qs=re.findall(r'"([^"]+)"', v["why"])
        assert qs, (x["imdb_id"],m)
        for q in qs:
            for part in q.split(" ... "):
                part=part.strip()
                if part.replace("''","'") not in txt and part not in read(fm.group(1)):
                    print("MISSING", x["imdb_id"], m, repr(part)); bad+=1
print("bad", bad, "stories", len(S))
