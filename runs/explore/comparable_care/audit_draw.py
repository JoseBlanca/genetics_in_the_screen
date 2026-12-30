"""Draws the works for the direct reading of patient outcomes. No verdict is read or written. Writes audit_sample.csv (what the reader sees) and
audit_key.csv (the derived outcome, not opened until the reading is saved)."""
import random

from common import outcome, works, write

SEED = 20261250
TAKE = {"none_coded": 5, "helps": 2, "harm": 1}  # Weighted to "nothing coded", where a success can have been missed.

rng = random.Random(SEED)
groups = {}
for (f, i), w in sorted(works().items()):
    if f != "genetics" and w["acts"]:  # Genetics was read directly by two blind coders.
        o = outcome(w["acts"])
        groups.setdefault((f, o if o in TAKE else "harm"), []).append((f, i, w["title"], "|".join(str(a["order"]) for a in w["acts"]), o))
got = [(*r, len(groups[k])) for k in sorted(groups) for r in rng.sample(groups[k], TAKE[k[1]])]
rng.shuffle(got)
write("audit_sample.csv", ("field", "imdb_id", "title", "acts"), [r[:4] for r in got])
write("audit_key.csv", ("field", "imdb_id", "derived", "works_in_group"), [(r[0], r[1], r[4], r[5]) for r in got])
