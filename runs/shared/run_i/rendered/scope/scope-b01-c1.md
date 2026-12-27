You are scope checker scope-b01-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, which fields its story has, how relevant each is to the plot, and, for genetics, in which groups, and which side the work takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md` (your sheet: read it in full first);
2. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `uv run runs/shared/code/enrich_context.py --run runs/shared/run_i <id>` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt0031716 — Never Say Die — dossier `runs/shared/run_i/dossiers/tt0031716.md`; enrichment `runs/shared/run_i/dossiers/tt0031716.enrichment.md`
- tt0046729 — The Atomic Kid — dossier `runs/shared/run_i/dossiers/tt0046729.md`; enrichment `runs/shared/run_i/dossiers/tt0046729.enrichment.md`
- tt0053775 — Doctor in Love — dossier `runs/shared/run_i/dossiers/tt0053775.md`; enrichment `runs/shared/run_i/dossiers/tt0053775.enrichment.md`
- tt0057829 — Intentions of Murder — dossier `runs/shared/run_i/dossiers/tt0057829.md`; enrichment `runs/shared/run_i/dossiers/tt0057829.enrichment.md`
- tt0062249 — The Sex of Angels — dossier `runs/shared/run_i/dossiers/tt0062249.md`; enrichment `runs/shared/run_i/dossiers/tt0062249.enrichment.md`

**Write**, in `runs/shared/run_i/scope/scope-b01-c1/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); then run `uv run runs/shared/code/codify.py check --run runs/shared/run_i --stage scope --agent scope-b01-c1` and fix every error it reports, until it reports none;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/shared/run_i/scope/scope-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each field, and the hardest calls.
