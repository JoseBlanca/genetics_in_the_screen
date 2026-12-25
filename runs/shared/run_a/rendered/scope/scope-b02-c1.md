You are scope checker scope-b02-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, which fields its story has, how relevant each is to the plot, and, for genetics, in which groups, and which side the work takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md` (your sheet: read it in full first);
2. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `uv run runs/shared/code/enrich_context.py --run runs/shared/run_a <id>` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt0109193 — The Babymaker: The Dr. Cecil Jacobson Story — dossier `runs/shared/run_a/dossiers/tt0109193.md`; enrichment `runs/shared/run_a/dossiers/tt0109193.enrichment.md`
- tt0121490 — I Don't Give a Damn — dossier `runs/shared/run_a/dossiers/tt0121490.md`; enrichment `runs/shared/run_a/dossiers/tt0121490.enrichment.md`
- tt0251474 — What Makes a Family — dossier `runs/shared/run_a/dossiers/tt0251474.md`; enrichment `runs/shared/run_a/dossiers/tt0251474.enrichment.md`
- tt0527351 — Bad Fortune — dossier `runs/shared/run_a/dossiers/tt0527351.md`; enrichment `runs/shared/run_a/dossiers/tt0527351.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
- tt0582375 — Dark Victory — dossier `runs/shared/run_a/dossiers/tt0582375.md`; enrichment `runs/shared/run_a/dossiers/tt0582375.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence

**Write**, in `runs/shared/run_a/scope/scope-b02-c1/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); then run `uv run runs/shared/code/codify.py check --run runs/shared/run_a --stage scope --agent scope-b02-c1` and fix every error it reports, until it reports none;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/shared/run_a/scope/scope-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each field, and the hardest calls.
