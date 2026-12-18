You are enrichment agent enri-p2-b06-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt0101962 — Godzilla vs. King Ghidorah — dossier `works/dossiers/tt0101962.md`
- tt0110093 — I Love Trouble — dossier `works/dossiers/tt0110093.md`
- tt0111301 — Street Fighter — dossier `works/dossiers/tt0111301.md`
- tt0610945 — The Incredible Hulk "Man to Man, Beast to Beast" — dossier `works/dossiers/tt0610945.md`
- tt0118912 — DNA — dossier `works/dossiers/tt0118912.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/trial100/enrich/enri-p2-b06-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/trial100/enrich/enri-p2-b06-c1/scratch/`. Never commit. End with the final message the brief asks for.
