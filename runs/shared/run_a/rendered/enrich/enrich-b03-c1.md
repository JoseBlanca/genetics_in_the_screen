You are enrichment agent enrich-b03-c1 for the dossiers of a database of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`).

Your brief is `runs/shared/sheets/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (3):**
- tt0121490 — I Don't Give a Damn — no dossier yet: write it, `runs/shared/run_a/dossiers/tt0121490.md`
- tt0251474 — What Makes a Family — no dossier yet: write it, `runs/shared/run_a/dossiers/tt0251474.md`
- tt0527351 — Bad Fortune — no dossier yet: write it, `runs/shared/run_a/dossiers/tt0527351.md`

For each title, start with `uv run runs/shared/code/enrich_context.py --run runs/shared/run_a <id>` (add `--episodes` for a series). Write only the files the brief names (`runs/shared/run_a/dossiers/<id>.enrichment.md`, `runs/shared/run_a/dossiers/<id>.md` for a title listed as "no dossier yet", episode dossiers in `runs/shared/run_a/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/shared/run_a/enrich/enrich-b03-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/shared/run_a/enrich/enrich-b03-c1/scratch/`. Never commit. End with the final message the brief asks for.
