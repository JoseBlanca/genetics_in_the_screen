import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
V4 = ROOT / "agents/posters_v4"
d = json.load(open(V4 / "input.json"))
items = [x for x in d if x["image"] != "pending"]
flag = [1,3,6,14,21,22,26,28,30,31,34,37,40,41,42,43,51,56,57,59,64,66,67,72,75,77,78,79,81,85,86,90,92,95,97,100,101,104,109,110,112,113,114,115,118,123,130,131,134,138,142,160,161,164,168,171,172,176,184,191,199,203,207,208,214,216,217,218,225,230,232,238,243,248,269,270,271,272,276,277,278,280,281,283,285,286,287,288,292,293,297,300,302,305,307,310,312,314,315,319,325,338]
work = [items[i] for i in flag] + [x for x in d if x["image"] == "pending"]
rows = []
for x in work:
    e = json.load(open(ROOT / "data/titles" / f"{x['imdb_id']}.json"))
    ep = e.get("episode")
    if not isinstance(ep, dict): ep = {}
    rows.append({"imdb_id": x["imdb_id"], "title": x["title"], "year": x["year"], "type": x["type"],
                 "series": ep.get("series_title", ""), "series_id": ep.get("series_imdb_id", ""),
                 "season": ep.get("season", ""), "cur": x["image"] if x["image"] == "pending" else x["image"]["source_page"]})
json.dump(rows, open(V4 / "scratch/work.json", "w"), indent=1, ensure_ascii=False)
for r in sorted(rows, key=lambda r: (r["type"], r["series"], str(r["season"]))):
    print(r["imdb_id"], r["type"][:3], r["year"], r["title"][:30].ljust(30), "|", r["series"], r["season"])
print(len(rows))
