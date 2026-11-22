import json
from tools import *
rows = json.load(open(V4 / "scratch/work.json"))
ids = {r["imdb_id"] for r in rows} | {r["series_id"] for r in rows if r["series_id"]}
wd = wikidata(ids)
json.dump(wd, open(V4 / "scratch/wd.json", "w"), indent=1, ensure_ascii=False)
for i in sorted(ids):
    e = wd.get(i)
    print(i, "NONE" if not e else (e["articles"].get("en"), len(e["articles"]), e["posters"]))
