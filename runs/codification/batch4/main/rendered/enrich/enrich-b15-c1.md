You are enrichment agent enrich-b15-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt5311542 — Never Look Away — dossier `works/dossiers/tt5311542.md`
- tt5884052 — Pokémon: Detective Pikachu — dossier `works/dossiers/tt5884052.md`
- tt6290584 — My Zoe — dossier `works/dossiers/tt6290584.md`
- tt11012250 — Vendetta: Part 2 — dossier `works/dossiers/tt11012250.md`
- tt12637626 — Konga TNT — dossier `works/dossiers/tt12637626.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/batch4/main/enrich/enrich-b15-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/batch4/main/enrich/enrich-b15-c1/scratch/`. Never commit. End with the final message the brief asks for.
