You are enrichment agent enri-p2-b11-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (5):**
- tt0770828 — Man of Steel — dossier `works/dossiers/tt0770828.md`
- tt3512956 — Spermicide — dossier `works/dossiers/tt3512956.md`
- tt4006604 — Arrow "My Name Is Oliver Queen" — dossier `works/dossiers/tt4006604.md`
- tt4404474 — Potato Salad — dossier `works/dossiers/tt4404474.md`
- tt0825283 — Maximum Ride — dossier `works/dossiers/tt0825283.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/trial100/enrich/enri-p2-b11-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/trial100/enrich/enri-p2-b11-c1/scratch/`. Never commit. End with the final message the brief asks for.
