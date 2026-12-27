You are scope checker scope-b01-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, which fields its story has, how relevant each is to the plot, and, for genetics, in which groups, and which side the work takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md` (your sheet: read it in full first);
2. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `uv run runs/shared/code/enrich_context.py --run runs/shared/run_j <id>` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt0044917 — Amazing Monsieur Fabre — dossier `runs/shared/run_j/dossiers/tt0044917.md`; enrichment `runs/shared/run_j/dossiers/tt0044917.enrichment.md`
- tt0046876 — Creature from the Black Lagoon — dossier `runs/shared/run_j/dossiers/tt0046876.md`; enrichment `runs/shared/run_j/dossiers/tt0046876.enrichment.md`
- tt0052667 — Caltiki, the Immortal Monster — dossier `runs/shared/run_j/dossiers/tt0052667.md`; enrichment `runs/shared/run_j/dossiers/tt0052667.enrichment.md`
- tt0067482 — A New Leaf — dossier `runs/shared/run_j/dossiers/tt0067482.md`; enrichment `runs/shared/run_j/dossiers/tt0067482.enrichment.md`
- tt0069005 — Night of the Lepus — dossier `runs/shared/run_j/dossiers/tt0069005.md`; enrichment `runs/shared/run_j/dossiers/tt0069005.enrichment.md`

**Write**, in `runs/shared/run_j/scope/scope-b01-c2/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); then run `uv run runs/shared/code/codify.py check --run runs/shared/run_j --stage scope --agent scope-b01-c2` and fix every error it reports, until it reports none;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/shared/run_j/scope/scope-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each field, and the hardest calls.
