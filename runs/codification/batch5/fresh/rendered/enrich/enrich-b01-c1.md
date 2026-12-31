You are enrichment agent enrich-b01-c1 for the dossiers of a database of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md; run Python only with `uv run`).

Your brief is `docs/agent_docs/enrich_dossiers.md`: read it in full first and follow it exactly. It says what to read (and what never to open), how to fetch pages and check dialogue, the evidence rules, and what to write.

**Your titles (1):**
- tt0115123 — The Burning Zone — dossier `works/dossiers/tt0115123.md`

For each title, start with `uv run code/enrich_context.py <id>` (`--episodes` for a series). Write only the files the brief names (`works/dossiers/<id>.enrichment.md`, episode dossiers in `works/dossiers/episodes/`, fetched pages in `works/sources/<id>/`), plus your notes in `runs/codification/batch5/fresh/enrich/enrich-b01-c1/`:
- `feedback.md`: what in the brief was unclear or did not fit, titles whose sources were too thin, minutes per title, and a section "Questions for the curator" (episodes you doubt belong, with a line on each plot; "none" if none).

Helper files only in `runs/codification/batch5/fresh/enrich/enrich-b01-c1/scratch/`. Never commit. End with the final message the brief asks for.

## Added for this work (the curator, 2026-12-24)
An enrichment of this series exists already (`works/dossiers/tt0115123.enrichment.md`). Start from it, keep what is right in it, and correct it: its table of genetic stories is empty because it asked for stated genetic work. By the curator's ruling, a germ that researchers develop, hold or deploy as a weapon counts as a genetic story, also a natural germ and also when the sources never mention genes. Fill the table on that basis, write the episode dossiers it calls for ("Blood Covenant", tt0533933, at least), and say for "Midnight of the Carrier" and for The Dawn exactly what the sources state about germs and in which episodes. State only what the sources say: where they do not say that something is a germ, write so.
