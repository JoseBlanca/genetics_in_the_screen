You are scope checker scope-b03-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, which fields its story has, how relevant each is to the plot, and, for genetics, in which groups, and which side the work takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md` (your sheet: read it in full first);
2. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `uv run runs/shared/code/enrich_context.py --run runs/shared/run_h <id>` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt0074851 — The Man Who Fell to Earth — dossier `runs/shared/run_h/dossiers/tt0074851.md`; enrichment `runs/shared/run_h/dossiers/tt0074851.enrichment.md`
- tt0076361 — Mansion of the Doomed — dossier `runs/shared/run_h/dossiers/tt0076361.md`; enrichment `runs/shared/run_h/dossiers/tt0076361.enrichment.md`
- tt0080966 — Joni — dossier `runs/shared/run_h/dossiers/tt0080966.md`; enrichment `runs/shared/run_h/dossiers/tt0080966.enrichment.md`
- tt0083863 — Demon Is on the Island — dossier `runs/shared/run_h/dossiers/tt0083863.md`; enrichment `runs/shared/run_h/dossiers/tt0083863.enrichment.md`
- tt0084673 — Shocktrauma — dossier `runs/shared/run_h/dossiers/tt0084673.md`; enrichment `runs/shared/run_h/dossiers/tt0084673.enrichment.md`

**Write**, in `runs/shared/run_h/scope/scope-b03-c1/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); then run `uv run runs/shared/code/codify.py check --run runs/shared/run_h --stage scope --agent scope-b03-c1` and fix every error it reports, until it reports none;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/shared/run_h/scope/scope-b03-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each field, and the hardest calls.
