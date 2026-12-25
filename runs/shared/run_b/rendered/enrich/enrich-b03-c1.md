You are enrichment agent enrich-b03-c1 for the dossiers of a database of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`).

Your brief is `runs/shared/sheets/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt11539996 — Relay — dossier `runs/shared/run_b/dossiers/tt11539996.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt11539996.enrichment.md`
- tt2397461 — Clifford the Big Red Dog — dossier `runs/shared/run_b/dossiers/tt2397461.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt2397461.enrichment.md`
- tt27331322 — Le début du silence — dossier `runs/shared/run_b/dossiers/tt27331322.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt27331322.enrichment.md`
- tt6290584 — My Zoe — dossier `runs/shared/run_b/dossiers/tt6290584.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt6290584.enrichment.md`
- tt6931938 — Jenny — dossier `runs/shared/run_b/dossiers/tt6931938.md`; enrichment, to be completed `runs/shared/run_b/dossiers/tt6931938.enrichment.md`

For each title, start with `uv run runs/shared/code/enrich_context.py --run runs/shared/run_b <id>` (add `--episodes` for a series). Write only the files the brief names (`runs/shared/run_b/dossiers/<id>.enrichment.md`, `runs/shared/run_b/dossiers/<id>.md` for a title listed as "no dossier yet", episode dossiers in `runs/shared/run_b/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/shared/run_b/enrich/enrich-b03-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/shared/run_b/enrich/enrich-b03-c1/scratch/`. Never commit. End with the final message the brief asks for.
