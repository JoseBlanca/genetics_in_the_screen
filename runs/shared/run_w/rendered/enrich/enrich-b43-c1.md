You are enrichment agent enrich-b43-c1 for the dossiers of a database of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`).

Your brief is `runs/shared/run_w/rules/sheets/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt4278476 — Masters of Sex: Three's a Crowd — dossier `runs/shared/run_w/dossiers/tt4278476.md`
- tt4371322 — Brooklyn Nine-Nine: Hostage Situation — dossier `runs/shared/run_w/dossiers/tt4371322.md`
- tt27115960 — Mother and Son: Donation — dossier `runs/shared/run_w/dossiers/tt27115960.md`
- tt4156326 — The Mysteries of Laura: The Mystery of the Fertility Fatality — dossier `runs/shared/run_w/dossiers/tt4156326.md`
- tt37923446 — Chicago Med: Found Family — dossier `runs/shared/run_w/dossiers/tt37923446.md`

A title with a file `runs/shared/run_w/dossiers/<id>.story.md` is one story of a series: read that file first; your brief says what to write.

For each title, start with `uv run runs/shared/code/enrich_context.py --run runs/shared/run_w <id>` (add `--episodes` for a series). Write only the files the brief names (`runs/shared/run_w/dossiers/<id>.enrichment.md`, `runs/shared/run_w/dossiers/<id>.md` for a title listed as "no dossier yet", episode dossiers in `runs/shared/run_w/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/shared/run_w/enrich/enrich-b43-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/shared/run_w/enrich/enrich-b43-c1/scratch/`. Never commit. End with the final message the brief asks for.
