You are enrichment agent enrich-b04-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt0592582 — The Greatest American Hero "Heaven Is in Your Genes" — dossier `works/dossiers/tt0592582.md`
- tt0087182 — Dune — dossier `works/dossiers/tt0087182.md`
- tt0087365 — Greystoke: The Legend of Tarzan, Lord of the Apes — dossier `works/dossiers/tt0087365.md`
- tt0562872 — Doctor Who (1963) "Resurrection of the Daleks" — dossier `works/dossiers/tt0562872.md`
- tt0091343 — The Kindred — dossier `works/dossiers/tt0091343.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/batch2/main/enrich/enrich-b04-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/batch2/main/enrich/enrich-b04-c1/scratch/`. Never commit. End with the final message the brief asks for.
