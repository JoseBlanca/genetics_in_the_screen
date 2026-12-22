# Trim the episode dossiers of one series (tt12327578)

You work on one series: `works/dossiers/tt12327578.enrichment.md` (its series file, with the table "The genetic
stories" and its column of episode dossiers), and the episode dossiers in `works/dossiers/episodes/` that
the table links. Also read your enrichment agent's feedback, `runs/codification/batch2/main/enrich/enrich-b27-c1/feedback.md`.
Read nothing else: not `works/entries/`, `works/codings/`, `results/`, `docs/`, other series' files or
other agents' folders, and not the web.

The rule:

When the genetics is the series' premise but an episode has no genetic scene, that episode gets no
dossier. An episode keeps its dossier when a genetic act or claim drives at least one scene in it (a DNA
test that settles something, a breeding plan carried out, an engineered being made or studied, a line or
lecture on what is inherited that a scene turns on, a recap that adds new genetic material), and the first
and last episode of each arc keep theirs, so that where a story starts and ends can still be seen.
Genetic beings merely present on screen (cloned animals in a chase, a mutant in a fight) do not make a
genetic scene. Where the sources do not say whether something is genetic (an animal of unknown origin),
it is not a genetic scene. (Curator, 2026-12-21.)

Do this:
1. Decide, for every episode dossier the table links, keep or drop, reading the dossier where the series
   file does not settle it.
2. Edit only the series file: in the table, remove the links of dropped episodes (keep the episode
   ranges of the arcs as they are) and add, under the table, one line "Episode dossiers set aside
   (curator, 2026-12-21: no genetic scene): " followed by the dropped episodes as `S1E2 (tt…)`. Where a
   paragraph says that every episode has a dossier under the premise rule, correct it. Do not touch
   the episode dossiers themselves, and do not move or delete any file.
3. Write `runs/codification/batch2/main/enrich/prune-b27/prune.json`: {"series": "tt12327578", "keep": ["tt…", …], "drop": ["tt…", …],
   "why": {"tt…": "one line: why kept or dropped", …}}, every linked episode in keep or drop.
4. Run `uv run code/validate.py` and fix any error in the series file you caused.
5. End with a short message: how many kept and dropped, and any episode you were unsure of.
Your scratch folder is `runs/codification/batch2/main/enrich/prune-b27/scratch/`. Never commit.
