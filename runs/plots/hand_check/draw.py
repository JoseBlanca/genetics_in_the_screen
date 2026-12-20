"""Draw the 15 stories of round 2, none of round 1 and all with MIN_ACTIONS or more coded actions.
Round 1 was drawn the same way from all the stories, with seed 20261220.
Run from the project root: uv run runs/plots/hand_check/draw.py"""
import json, random, sys
from pathlib import Path
sys.path.insert(0, "code/analysis")
import plot_moves as pm
SEED = 20261221
MIN_ACTIONS = 5
works = pm.read_works(pm.CODINGS, pm.WORKS)
HERE = Path("runs/plots/hand_check")
seen = {(s["imdb_id"], s["story"]) for s in json.loads((HERE / "round1/stories.json").read_text())}
stories = [(w.imdb_id, u) for w in works for u in w.units
           if (w.imdb_id, u) not in seen and sum(a.unit == u for a in w.actions) >= MIN_ACTIONS]
picked = random.Random(SEED).sample(stories, 15)
out = []
for n, (i, u) in enumerate(picked):
    f = json.loads((pm.CODINGS / i / "facts.json").read_text())
    unit = next((x for x in f["units"] if x["label"] == u), {"label": u, "kind": "whole work"})
    out.append({"reader": f"r{n % 3 + 1}", "imdb_id": i, "title": f["title"], "story": u, "kind": unit["kind"],
                "conflict": unit.get("central_conflict", f["central_conflict"])})
(HERE / "round2/stories.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
for o in out: print(o["reader"], o["imdb_id"], o["title"], "|", o["story"], "|", Path(f"works/dossiers/{o['imdb_id']}.md").stat().st_size)
