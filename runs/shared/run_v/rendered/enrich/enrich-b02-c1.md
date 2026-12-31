You are enrichment agent enrich-b02-c1 for the dossiers of a database of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`).

Your brief is `runs/shared/run_v/rules/sheets/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt0053200 — A Question of Infidelity — dossier `runs/shared/run_v/dossiers/tt0053200.md`; enrichment, to be completed `runs/shared/run_v/dossiers/tt0053200.enrichment.md`
- tt0074475 — Embryo — dossier `runs/shared/run_v/dossiers/tt0074475.md`; enrichment, to be completed `runs/shared/run_v/dossiers/tt0074475.enrichment.md`
- tt5536610 — Private Life — dossier `runs/shared/run_v/dossiers/tt5536610.md`; enrichment, to be completed `runs/shared/run_v/dossiers/tt5536610.enrichment.md`
- tt1621426 — Natural Selection — dossier `runs/shared/run_v/dossiers/tt1621426.md`; enrichment, to be completed `runs/shared/run_v/dossiers/tt1621426.enrichment.md`
- tt2209159 — Modern Family: Aunt Mommy — dossier `runs/shared/run_v/dossiers/tt2209159.md`

A title with a file `runs/shared/run_v/dossiers/<id>.story.md` is one story of a series: read that file first; your brief says what to write.

For each title, start with `uv run runs/shared/code/enrich_context.py --run runs/shared/run_v <id>` (add `--episodes` for a series). Write only the files the brief names (`runs/shared/run_v/dossiers/<id>.enrichment.md`, `runs/shared/run_v/dossiers/<id>.md` for a title listed as "no dossier yet", episode dossiers in `runs/shared/run_v/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/shared/run_v/enrich/enrich-b02-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/shared/run_v/enrich/enrich-b02-c1/scratch/`. Never commit. End with the final message the brief asks for.
