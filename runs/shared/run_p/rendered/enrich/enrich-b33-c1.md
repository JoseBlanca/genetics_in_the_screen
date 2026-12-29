You are enrichment agent enrich-b33-c1 for the dossiers of a database of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`).

Your brief is `runs/shared/sheets/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (4):**
- tt15006372 — Journey of My Heart — dossier `runs/shared/run_p/dossiers/tt15006372.md`; enrichment, to be completed `runs/shared/run_p/dossiers/tt15006372.enrichment.md`
- tt1706680 — Seeds of Destruction — dossier `runs/shared/run_p/dossiers/tt1706680.md`
- tt4881806 — Jurassic World: Fallen Kingdom — dossier `runs/shared/run_p/dossiers/tt4881806.md`; enrichment, to be completed `runs/shared/run_p/dossiers/tt4881806.enrichment.md`
- tt7473084 — All About Eve — dossier `runs/shared/run_p/dossiers/tt7473084.md`

For each title, start with `uv run runs/shared/code/enrich_context.py --run runs/shared/run_p <id>` (add `--episodes` for a series). Write only the files the brief names (`runs/shared/run_p/dossiers/<id>.enrichment.md`, `runs/shared/run_p/dossiers/<id>.md` for a title listed as "no dossier yet", episode dossiers in `runs/shared/run_p/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/shared/run_p/enrich/enrich-b33-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/shared/run_p/enrich/enrich-b33-c1/scratch/`. Never commit. End with the final message the brief asks for.
