You are enrichment agent enrich-b10-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt1002863 — Now I Know, Don't Be Scared — dossier `works/dossiers/tt1002863.md`
- tt0950753 — The Last Man — dossier `works/dossiers/tt0950753.md`
- tt0963194 — Repo! The Genetic Opera — dossier `works/dossiers/tt0963194.md`
- tt1071203 — Reflections — dossier `works/dossiers/tt1071203.md`
- tt1190080 — 2012 — dossier `works/dossiers/tt1190080.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/batch3/main/enrich/enrich-b10-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/batch3/main/enrich/enrich-b10-c1/scratch/`. Never commit. End with the final message the brief asks for.
