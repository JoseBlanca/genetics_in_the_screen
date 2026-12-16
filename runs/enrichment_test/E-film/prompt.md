You are enrichment agent E-film for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (1):**
- tt3967856 — Okja — dossier `works/dossiers/tt3967856.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/enrichment_test/E-film/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, and minutes per title.

Helper files only in `runs/enrichment_test/E-film/scratch/`. Never commit. End with the final message the brief asks for.

This is a test of the brief: in `feedback.md`, be specific about what in the brief slowed you down, was ambiguous, or produced something you doubt.
