You are scope checker scope-b16-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, which fields its story has, how relevant each is to the plot, and, for genetics, in which groups, and which side the work takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md` (your sheet: read it in full first);
2. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `uv run runs/shared/code/enrich_context.py --run runs/shared/run_k <id>` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt1712931 — Lost: Epilogue - The New Man in Charge — dossier `runs/shared/run_k/dossiers/tt1712931.md`; enrichment `runs/shared/run_k/dossiers/tt1712931.enrichment.md`
- tt1724809 — Bird Boy/Flower Power — dossier `runs/shared/run_k/dossiers/tt1724809.md`; enrichment `runs/shared/run_k/dossiers/tt1724809.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
- tt1907779 — The Dinosaur Project — dossier `runs/shared/run_k/dossiers/tt1907779.md`; enrichment `runs/shared/run_k/dossiers/tt1907779.enrichment.md`
- tt2070471 — Instinct — dossier `runs/shared/run_k/dossiers/tt2070471.md`; enrichment `runs/shared/run_k/dossiers/tt2070471.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
- tt21065316 — Jurassic Domination — dossier `runs/shared/run_k/dossiers/tt21065316.md`; enrichment `runs/shared/run_k/dossiers/tt21065316.enrichment.md`

**Write**, in `runs/shared/run_k/scope/scope-b16-c2/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); then run `uv run runs/shared/code/codify.py check --run runs/shared/run_k --stage scope --agent scope-b16-c2` and fix every error it reports, until it reports none;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/shared/run_k/scope/scope-b16-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each field, and the hardest calls.
