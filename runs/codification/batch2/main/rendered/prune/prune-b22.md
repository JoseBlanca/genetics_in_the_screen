# Trim the episode dossiers of one series (tt1321713)

You work on one series: `works/dossiers/tt1321713.enrichment.md` (its series file, with the table "The genetic
stories" and its column of episode dossiers), and the episode dossiers in `works/dossiers/episodes/` that
the table links. Also read your enrichment agent's feedback, `runs/codification/batch2/main/enrich/enrich-b22-c1/feedback.md`.
Read nothing else: not `works/entries/`, `works/codings/`, `results/`, `docs/`, other series' files or
other agents' folders, and not the web.

The rule:

This series is a daily telenovela. It is coded from its series file alone: no chapter keeps a dossier
(curator, 2026-12-21). Rewrite the table so that its episode-dossier column says "none: coded from the
series file (curator, 2026-12-21)", and make sure the series file itself carries what the coders need:
the premise, each arc with the chapters where it begins, turns and ends (by chapter number and date), the
key genetic acts and claims with the chapter they come from, and the people doing genetic work. Take what
is missing from the chapter dossiers before they are set aside.

Do this:
1. Decide, for every episode dossier the table links, keep or drop, reading the dossier where the series
   file does not settle it.
2. Edit only the series file: in the table, remove the links of dropped episodes (keep the episode
   ranges of the arcs as they are) and add, under the table, one line "Episode dossiers set aside
   (curator, 2026-12-21: no genetic scene): " followed by the dropped episodes as `S1E2 (tt…)`. Where a
   paragraph says that every episode has a dossier under the premise rule, correct it. Do not touch
   the episode dossiers themselves, and do not move or delete any file.
3. Write `runs/codification/batch2/main/enrich/prune-b22/prune.json`: {"series": "tt1321713", "keep": ["tt…", …], "drop": ["tt…", …],
   "why": {"tt…": "one line: why kept or dropped", …}}, every linked episode in keep or drop.
4. Run `uv run code/validate.py` and fix any error in the series file you caused.
5. End with a short message: how many kept and dropped, and any episode you were unsure of.
Your scratch folder is `runs/codification/batch2/main/enrich/prune-b22/scratch/`. Never commit.
