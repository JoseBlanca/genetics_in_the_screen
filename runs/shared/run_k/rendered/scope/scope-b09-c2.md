You are scope checker scope-b09-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, which fields its story has, how relevant each is to the plot, and, for genetics, in which groups, and which side the work takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md` (your sheet: read it in full first);
2. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `uv run runs/shared/code/enrich_context.py --run runs/shared/run_k <id>` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt0302739 — The Lost World — dossier `runs/shared/run_k/dossiers/tt0302739.md`; enrichment `runs/shared/run_k/dossiers/tt0302739.enrichment.md`
- tt0310851 — The Case of the Whitechapel Vampire — dossier `runs/shared/run_k/dossiers/tt0310851.md`; enrichment `runs/shared/run_k/dossiers/tt0310851.enrichment.md`
- tt0311113 — Master and Commander: The Far Side of the World — dossier `runs/shared/run_k/dossiers/tt0311113.md`; enrichment `runs/shared/run_k/dossiers/tt0311113.enrichment.md`
- tt0313300 — The Blue Butterfly — dossier `runs/shared/run_k/dossiers/tt0313300.md`; enrichment `runs/shared/run_k/dossiers/tt0313300.enrichment.md`
- tt0329485 — The Butterfly — dossier `runs/shared/run_k/dossiers/tt0329485.md`; enrichment `runs/shared/run_k/dossiers/tt0329485.enrichment.md`

**Write**, in `runs/shared/run_k/scope/scope-b09-c2/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); then run `uv run runs/shared/code/codify.py check --run runs/shared/run_k --stage scope --agent scope-b09-c2` and fix every error it reports, until it reports none;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/shared/run_k/scope/scope-b09-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each field, and the hardest calls.
