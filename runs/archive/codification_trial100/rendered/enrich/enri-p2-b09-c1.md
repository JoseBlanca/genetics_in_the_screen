You are enrichment agent enri-p2-b09-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt0825346 — And Then Came Love — dossier `works/dossiers/tt0825346.md`
- tt1174954 — Resident Evil: Degeneration — dossier `works/dossiers/tt1174954.md`
- tt1185876 — Chuck "Chuck Versus the Ex" — dossier `works/dossiers/tt1185876.md`
- tt1256105 — Criminal Minds "Masterpiece" — dossier `works/dossiers/tt1256105.md`
- tt3570210 — The Last Chance — dossier `works/dossiers/tt3570210.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/trial100/enrich/enri-p2-b09-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/trial100/enrich/enri-p2-b09-c1/scratch/`. Never commit. End with the final message the brief asks for.
