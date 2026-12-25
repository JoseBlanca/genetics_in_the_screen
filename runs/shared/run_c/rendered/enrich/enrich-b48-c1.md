You are enrichment agent enrich-b48-c1 for the dossiers of a database of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`).

Your brief is `runs/shared/sheets/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (3):**
- tt0874608 — Inspector Lewis — no dossier yet: write it, `runs/shared/run_c/dossiers/tt0874608.md`
    - find and write only the episodes with a story on this field: reproductive
    - leads, to be checked (there may be other episodes): The Lions of Nemea: Part 2 (tt3695910)
- tt6925076 — Across the Ocean to See You — no dossier yet: write it, `runs/shared/run_c/dossiers/tt6925076.md`
    - find and write only the episodes with a story on this field: reproductive
    - leads, to be checked (there may be other episodes): Episode #1.1 (tt6955406)
- tt4655480 — Chicago Med — no dossier yet: write it, `runs/shared/run_c/dossiers/tt4655480.md`
    - find and write only the episodes with a story on this field: reproductive
    - leads, to be checked (there may be other episodes): The Ground Shifts Beneath Us (tt11529298)

For each title, start with `uv run runs/shared/code/enrich_context.py --run runs/shared/run_c <id>` (add `--episodes` for a series). Write only the files the brief names (`runs/shared/run_c/dossiers/<id>.enrichment.md`, `runs/shared/run_c/dossiers/<id>.md` for a title listed as "no dossier yet", episode dossiers in `runs/shared/run_c/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/shared/run_c/enrich/enrich-b48-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/shared/run_c/enrich/enrich-b48-c1/scratch/`. Never commit. End with the final message the brief asks for.
