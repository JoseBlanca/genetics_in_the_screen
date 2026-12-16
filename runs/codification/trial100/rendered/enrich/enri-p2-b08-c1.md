You are enrichment agent enri-p2-b08-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt0289658 — No Ordinary Baby — dossier `works/dossiers/tt0289658.md`
- tt0253754 — Star Trek: Nemesis — dossier `works/dossiers/tt0253754.md`
- tt0396514 — Brilliant — dossier `works/dossiers/tt0396514.md`
- tt0459392 — Hammerhead: Shark Frenzy — dossier `works/dossiers/tt0459392.md`
- tt0466391 — Painkiller Jane — dossier `works/dossiers/tt0466391.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/trial100/enrich/enri-p2-b08-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/trial100/enrich/enri-p2-b08-c1/scratch/`. Never commit. End with the final message the brief asks for.
