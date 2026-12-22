You are enrichment agent enrich-b09-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt0270688 — Teknolust — dossier `works/dossiers/tt0270688.md`
- tt0347016 — In Your Hands — dossier `works/dossiers/tt0347016.md`
- tt0443567 — Left Behind: World at War — dossier `works/dossiers/tt0443567.md`
- tt0432021 — Resident Evil: Extinction — dossier `works/dossiers/tt0432021.md`
- tt0768212 — The Last Mimzy — dossier `works/dossiers/tt0768212.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/batch2/main/enrich/enrich-b09-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/batch2/main/enrich/enrich-b09-c1/scratch/`. Never commit. End with the final message the brief asks for.
