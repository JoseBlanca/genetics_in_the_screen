You are enrichment agent enrich-b16-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt11535228 — Emergency Declaration — dossier `works/dossiers/tt11535228.md`
- tt14552064 — Trucking Live in Front of a Fully Vaccinated Studio Audience — dossier `works/dossiers/tt14552064.md`
- tt15478076 — Inherited — dossier `works/dossiers/tt15478076.md`
- tt15058024 — The Rise of the Beast — dossier `works/dossiers/tt15058024.md`
- tt22713098 — Episode #2.24 — dossier `works/dossiers/tt22713098.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/batch3/main/enrich/enrich-b16-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/batch3/main/enrich/enrich-b16-c1/scratch/`. Never commit. End with the final message the brief asks for.
