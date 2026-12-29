You are scope checker scope-b17-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, which fields its story has, how relevant each is to the plot, and, for genetics, in which groups, and which side the work takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md` (your sheet: read it in full first);
2. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `uv run runs/shared/code/enrich_context.py --run runs/shared/run_p <id>` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt23183590 — Soup Up — dossier `runs/shared/run_p/dossiers/tt23183590.md`; enrichment `runs/shared/run_p/dossiers/tt23183590.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
- tt2464362 — The Seed — dossier `runs/shared/run_p/dossiers/tt2464362.md`; enrichment `runs/shared/run_p/dossiers/tt2464362.enrichment.md`
- tt27576658 — Old Mr. Oak — dossier `runs/shared/run_p/dossiers/tt27576658.md`; enrichment `runs/shared/run_p/dossiers/tt27576658.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
- tt28306751 — Episode #1.6 — dossier `runs/shared/run_p/dossiers/tt28306751.md`; enrichment `runs/shared/run_p/dossiers/tt28306751.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
- tt28317181 — The Grapes of Joy — dossier `runs/shared/run_p/dossiers/tt28317181.md`; enrichment `runs/shared/run_p/dossiers/tt28317181.enrichment.md`

**Write**, in `runs/shared/run_p/scope/scope-b17-c1/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); then run `uv run runs/shared/code/codify.py check --run runs/shared/run_p --stage scope --agent scope-b17-c1` and fix every error it reports, until it reports none;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/shared/run_p/scope/scope-b17-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each field, and the hardest calls.
