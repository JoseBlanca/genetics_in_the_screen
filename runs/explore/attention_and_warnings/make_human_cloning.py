"""Writes human_cloning.csv: which catalogue works tagged `cloning` or `de_extinction` clone people.
Read by Claude (one reader, 2026-12-28) from the sentences of each entry's AI-written genetics summary (or plot)
that mention cloning, cut at 360 characters, in random order, without title or year (years blanked).
people: a person, human or human-like (clones of superheroes, half-aliens and talking cartoon characters included),
is copied, or copying people is planned or central. not_people: only animals, dinosaurs, monsters, robots, plants,
cells or organs. unclear: the sentences do not say. IDS is the order the texts were read in."""
import csv, hashlib, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code/analysis"))
import themes_over_time as T
NOT_PEOPLE = {1,23,30,36,42,43,44,48,51,57,61,63,65,78,84,89,90,97,98,109,114,123,126,128,130,134,138,144,154,159,161,163,
    171,175,177,179,182,199,207,210,225,235,238,245,249,259,261,262,269,309,321,323,334,337,348,351,355,375,376,377,385,394}
UNCLEAR = {15,59,92,93,103,104,233,266,277,287}
pop, _ = T.select_in_scope(T.read_population(ROOT / "results/why_they_fear_us/v1/inputs/population.csv"))
ids = sorted((i for i, t in zip(pop.imdb_id, pop.themes) if {"cloning", "de_extinction"} & set(t)),
             key=lambda i: hashlib.sha256(i.encode()).hexdigest())
assert len(ids) == 395
rows = [(i, "not_people" if n in NOT_PEOPLE else "unclear" if n in UNCLEAR else "people") for n, i in enumerate(ids)]
with open(Path(__file__).parent / "human_cloning.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["imdb_id", "clones"]); w.writerows(sorted(rows))
