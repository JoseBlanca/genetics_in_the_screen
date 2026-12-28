You are enrichment agent enrich-b07-c1 for the dossiers of a database of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`).

Your brief is `runs/shared/sheets/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt13893766 — Bull "Cloak and Beaker" — dossier `runs/shared/run_l/dossiers/tt13893766.md`
- tt1393742 — Jesus Henry Christ — dossier `runs/shared/run_l/dossiers/tt1393742.md`
- tt1427241 — A Pierrot — dossier `runs/shared/run_l/dossiers/tt1427241.md`
- tt14623762 — Death Valley — dossier `runs/shared/run_l/dossiers/tt14623762.md`
- tt1496025 — Underworld: Awakening — dossier `runs/shared/run_l/dossiers/tt1496025.md`

For each title, start with `uv run runs/shared/code/enrich_context.py --run runs/shared/run_l <id>` (add `--episodes` for a series). Write only the files the brief names (`runs/shared/run_l/dossiers/<id>.enrichment.md`, `runs/shared/run_l/dossiers/<id>.md` for a title listed as "no dossier yet", episode dossiers in `runs/shared/run_l/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/shared/run_l/enrich/enrich-b07-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/shared/run_l/enrich/enrich-b07-c1/scratch/`. Never commit. End with the final message the brief asks for.
