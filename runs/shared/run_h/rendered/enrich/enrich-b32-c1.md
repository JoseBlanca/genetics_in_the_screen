You are enrichment agent enrich-b32-c1 for the dossiers of a database of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`).

Your brief is `runs/shared/sheets/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt10187680 — Forensic — dossier `runs/shared/run_h/dossiers/tt10187680.md`
- tt11580602 — Crispr Sistr — dossier `runs/shared/run_h/dossiers/tt11580602.md`; enrichment, to be completed `runs/shared/run_h/dossiers/tt11580602.enrichment.md`
- tt1174954 — Resident Evil: Degeneration — dossier `runs/shared/run_h/dossiers/tt1174954.md`; enrichment, to be completed `runs/shared/run_h/dossiers/tt1174954.enrichment.md`
- tt2592614 — Resident Evil: The Final Chapter — dossier `runs/shared/run_h/dossiers/tt2592614.md`
- tt4935110 — Collective Invention — dossier `runs/shared/run_h/dossiers/tt4935110.md`; enrichment, to be completed `runs/shared/run_h/dossiers/tt4935110.enrichment.md`

For each title, start with `uv run runs/shared/code/enrich_context.py --run runs/shared/run_h <id>` (add `--episodes` for a series). Write only the files the brief names (`runs/shared/run_h/dossiers/<id>.enrichment.md`, `runs/shared/run_h/dossiers/<id>.md` for a title listed as "no dossier yet", episode dossiers in `runs/shared/run_h/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/shared/run_h/enrich/enrich-b32-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/shared/run_h/enrich/enrich-b32-c1/scratch/`. Never commit. End with the final message the brief asks for.
