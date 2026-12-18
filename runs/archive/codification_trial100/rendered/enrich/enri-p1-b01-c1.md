You are enrichment agent enri-p1-b01-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt0052187 — She Demons — dossier `works/dossiers/tt0052187.md`
- tt1021759 — The Many Loves of Dobie Gillis "The Fast White Mouse" — dossier `works/dossiers/tt1021759.md`
- tt0076458 — The Night They Took Miss Beautiful — dossier `works/dossiers/tt0076458.md`
- tt0080100 — The Visitor — dossier `works/dossiers/tt0080100.md`
- tt0080768 — Virus — dossier `works/dossiers/tt0080768.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/trial100/enrich/enri-p1-b01-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/trial100/enrich/enri-p1-b01-c1/scratch/`. Never commit. End with the final message the brief asks for.
