You are enrichment agent enrich-b13-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt3743126 — Sharktopus vs. Pteracuda — dossier `works/dossiers/tt3743126.md`
- tt3823912 — Team Hot Wheels: The Origin of Awesome! — dossier `works/dossiers/tt3823912.md`
- tt3949660 — Teenage Mutant Ninja Turtles: Out of the Shadows — dossier `works/dossiers/tt3949660.md`
- tt13696224 — Episode #2.10 — dossier `works/dossiers/tt13696224.md`
- tt3450958 — War for the Planet of the Apes — dossier `works/dossiers/tt3450958.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/batch5/main/enrich/enrich-b13-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/batch5/main/enrich/enrich-b13-c1/scratch/`. Never commit. End with the final message the brief asks for.
