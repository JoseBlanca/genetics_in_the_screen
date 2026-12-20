"""Share the stories not read in round 2 of the hand check among batches. Run from the project root."""
import json, sys
from itertools import groupby
from pathlib import Path
sys.path.insert(0, "code/analysis")
import plot_moves as pm
SIZE = 6
done = {(s["imdb_id"], s["story"]) for s in json.loads(Path("runs/plots/hand_check/round2/stories.json").read_text())}
todo = [(w, u) for w, u in pm.select_stories(pm.read_works(pm.CODINGS, pm.WORKS)) if (w.imdb_id, u) not in done]
chunks = []
for _, g in groupby(todo, key=lambda x: x[0].imdb_id):
    g = list(g); n = -(-len(g) // SIZE)
    chunks += [g[i::n] for i in range(n)]
batches = []
for c in sorted(chunks, key=len, reverse=True):  # first fit, so the stories of a work stay together
    home = next((b for b in batches if len(b) + len(c) <= SIZE), None)
    if home is None: batches.append(list(c))
    else: home.extend(c)
if len(batches[-1]) == 1:
    last = batches.pop()
    batches[-1].extend(last)
out = []
for n, b in enumerate(batches, 1):
    Path(f"runs/plots/reading/b{n:02}").mkdir(exist_ok=True)
    for w, u in b:
        f = json.loads((pm.CODINGS / w.imdb_id / "facts.json").read_text())
        unit = next((x for x in f["units"] if x["label"] == u), {})
        out.append({"batch": f"b{n:02}", "imdb_id": w.imdb_id, "title": w.title, "story": u,
                    "conflict": unit.get("central_conflict", f["central_conflict"])})
Path("runs/plots/reading/stories.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
assert len({(o["imdb_id"], o["story"]) for o in out}) == len(out) == len(todo)
print(len(out), len(batches), [len(b) for b in batches])
