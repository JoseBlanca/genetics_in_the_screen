You are enrichment agent enrich-b02-c1 for the dossiers of a database of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`).

Your brief is `runs/shared/sheets/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt0460745 — Chaos Theory — dossier `runs/shared/run_b/dossiers/tt0460745.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt0460745.enrichment.md`
- tt0487928 — Dante 01 — dossier `runs/shared/run_b/dossiers/tt0487928.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt0487928.enrichment.md`
- tt0497532 — Bagi, the Monster of Mighty Nature — dossier `runs/shared/run_b/dossiers/tt0497532.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt0497532.enrichment.md`
- tt0827559 — Place of Angels — dossier `runs/shared/run_b/dossiers/tt0827559.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt0827559.enrichment.md`
- tt0844894 — Species: The Awakening — dossier `runs/shared/run_b/dossiers/tt0844894.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt0844894.enrichment.md`

For each title, start with `uv run runs/shared/code/enrich_context.py --run runs/shared/run_b <id>` (add `--episodes` for a series). Write only the files the brief names (`runs/shared/run_b/dossiers/<id>.enrichment.md`, `runs/shared/run_b/dossiers/<id>.md` for a title listed as "no dossier yet", episode dossiers in `runs/shared/run_b/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/shared/run_b/enrich/enrich-b02-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/shared/run_b/enrich/enrich-b02-c1/scratch/`. Never commit. End with the final message the brief asks for.
