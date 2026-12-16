You are enrichment agent enri-p1-b03-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt1242460 — We Need to Talk About Kevin — dossier `works/dossiers/tt1242460.md`
- tt1920846 — Another World — dossier `works/dossiers/tt1920846.md`
- tt7086706 — Deep Blue Sea 2 — dossier `works/dossiers/tt7086706.md`
- tt8782974 — Mommy's Little Princess — dossier `works/dossiers/tt8782974.md`
- tt11839578 — The Twilight Zone "8" — dossier `works/dossiers/tt11839578.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/trial100/enrich/enri-p1-b03-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/trial100/enrich/enri-p1-b03-c1/scratch/`. Never commit. End with the final message the brief asks for.
