"""One row per work and field: portrayal, prominence, type, year, genres, weight. Writes field_works.csv and snapshot.json (the hash of every
shared coding read, since another session is coding again some works of applied nature: run_t).
Works enter a field through the list drawn for it, never because the coding found the field in passing (those are `drawn` = no).
Run: uv run python runs/explore/cross_field/build_table.py"""
import gzip, hashlib
from common import *

ACT = {"nature_study": ("nature", V1/"nature.csv"), "medical": ("treating", V1/"medicine.csv"), "medical_research": ("research", V1/"medicine.csv")}
lists = {"nature_study": load("runs/nature/lists.json")["naturalists"], "nature_practice": load("runs/nature_applied/lists.json")["applied"],
         "psychiatric": load("runs/mind/lists.json")["psychiatrists"]}
med = load("runs/medical/research/lists.json")
lists["medical"], lists["medical_research"] = med["practitioners"], med["scientists"]
# Wrong subtitles, replaced by the next of the draw: runs/shared/run_r/doubts.md, runs/nature_applied, runs/shared/run_p/doubts.md
MED = {"tt0884193": "tt0479697", "tt0508899": "tt0096783"}  # misfiled texts (code/medical_portrayals.py)
for f in ("medical", "medical_research"): lists[f] = [{**w, "imdb_id": MED.get(w["imdb_id"], w["imdb_id"])} for w in lists[f]]
SWAP = {"psychiatric": ({"tt0865892", "tt0687760"}, ["tt0349995", "tt0108530"])}  # applied nature: lists.json already has the replacement

shared, snap = {}, {}
for d in sorted(SHARED.iterdir()):
    if not (d/"meta.json").exists(): continue
    b = b"".join((d/n).read_bytes() for n in ("facts.json","derived.json","judgements.json","meta.json") if (d/n).exists())
    snap[d.name] = hashlib.sha256(b).hexdigest()
    g = lambda n: json.loads((d/n).read_text(encoding="utf-8")) if (d/n).exists() else {}
    shared[d.name] = {"meta": g("meta.json"), "facts": g("facts.json"), "derived": g("derived.json"), "judgements": g("judgements.json")}
def portrayals(i):
    return {b["field"]: b["portrayal"] for b in shared[i]["derived"].get("by_field", []) if b["portrayal"] in VALUES}
def relevance(i):
    return {f["field"]: f["relevance"] for f in shared[i]["facts"].get("fields", []) if f["unit"] == UNIT}

if __name__ == "__main__":
    out, lost = [], []
    drawn = {}
    for f, L in lists.items():
        info = {w["imdb_id"]: w for w in L}
        gone, new = SWAP.get(f, (set(), []))
        ids = [i for i in info if i not in gone] + new
        assert len(ids) == len(set(ids)) == 100, (f, len(ids))
        drawn[f] = set(ids)
        for i in ids:
            w = info.get(i, {})
            weight = w.get("weight", "not_applicable")
            if i not in shared: lost.append((f, i, w.get("title", ""), "not_coded")); continue
            if shared[i]["meta"]["track"] != "full": lost.append((f, i, w.get("title", ""), "tags_only")); continue
            p = portrayals(i)
            if f not in p: lost.append((f, i, w.get("title", ""), "field_does_not_drive")); continue
            out.append([f, i, shared[i]["facts"]["title"], p[f], relevance(i)[f], weight, "yes"])
        if f in ACT:  # the same as v1's own table, work by work
            a, path = ACT[f]
            v1 = {r["imdb_id"]: r["portrayal"] for r in rows(path) if r["activity"] == a and r["portrayal"] in VALUES}
            mine = {r[1]: r[3] for r in out if r[0] == f}
            assert v1 == mine, (f, set(v1.items()) ^ set(mine.items()))
    for i in RATED:
        w = WORKS[i]; s = SETTLED.get(i, {}) if v1_group(i) == "both" else {}
        out.append(["genetics", i, w["title"], w["overall_portrayal"], w["relevance"], "not_applicable", "yes"])
        for k in ("research", "application"):
            if s.get(k) in VALUES: out.append([f"genetic_{k}", i, w["title"], s[k], w["relevance"], "not_applicable", "yes"])
    for i in shared:  # fields met in passing, for the comparisons inside a work only
        for f, v in portrayals(i).items():
            if i not in drawn.get(f, set()): out.append([f, i, shared[i]["facts"]["title"], v, relevance(i).get(f, "not_stated"), "not_applicable", "no"])
    want, imdb = {r[1] for r in out}, {}
    with gzip.open(ROOT/"cache/imdb/title.basics.tsv.gz", "rt", encoding="utf-8") as h:
        for line in h:
            i = line[:line.index("\t")]
            if i in want: c = line.rstrip("\n").split("\t"); imdb[i] = (c[1], c[5], c[8])
    for r in out:
        t, y, g = imdb.get(r[1], ("not_stated", "not_stated", "not_stated"))
        if r[1] in WORKS: y = WORKS[r[1]]["year"]
        kind = "film" if t in ("movie", "tvMovie", "video", "short", "tvShort") else "tv" if t.startswith("tv") else "not_stated"
        r += [kind, t, y, g.replace("\\N", "not_stated").replace(",", "|")]
    write("field_works.csv", ("field","imdb_id","title","portrayal","relevance","weight","drawn","medium","imdb_type","year","genres"), sorted(out, key=lambda r: (r[6] != "yes", r[0], r[1])))
    write("left_out.csv", ("field","imdb_id","title","reason"), lost)
    (HERE/"snapshot.json").write_text(json.dumps({"shared_codings": len(snap), "sha256": snap}, indent=1, sort_keys=True)+"\n", encoding="utf-8")
    c = collections.defaultdict(collections.Counter)
    for r in out:
        if r[6] == "yes": c[r[0]][r[3]] += 1
    for f, v in c.items(): print(f, sum(v.values()), [v[x] for x in VALUES])
    print(collections.Counter((l[0], l[3]) for l in lost)); print([l for l in lost if l[0] in("psychiatric","nature_practice")])
    print("no imdb row:", [i for i in want if i not in imdb])
