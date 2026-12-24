You are enrichment agent enrich-b14-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt3829266 — The Predator — dossier `works/dossiers/tt3829266.md`
- tt5834278 — The Directive — dossier `works/dossiers/tt5834278.md`
- tt9021332 — When You Take an Unexpected Path — dossier `works/dossiers/tt9021332.md`
- tt9106932 — If You Don't Like My Story, Write Your Own — dossier `works/dossiers/tt9106932.md`
- tt11946300 — Deep Blue Sea 3 — dossier `works/dossiers/tt11946300.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/batch6/main/enrich/enrich-b14-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/batch6/main/enrich/enrich-b14-c1/scratch/`. Never commit. End with the final message the brief asks for.
