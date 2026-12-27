You are scope checker scope-b19-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, which fields its story has, how relevant each is to the plot, and, for genetics, in which groups, and which side the work takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md` (your sheet: read it in full first);
2. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `uv run runs/shared/code/enrich_context.py --run runs/shared/run_i <id>` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt5352888 — Doctor X: Gekai Daimon Michiko Special — dossier `runs/shared/run_i/dossiers/tt5352888.md`; enrichment `runs/shared/run_i/dossiers/tt5352888.enrichment.md`
- tt5389980 — The Glass Boy — dossier `runs/shared/run_i/dossiers/tt5389980.md`; enrichment `runs/shared/run_i/dossiers/tt5389980.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
- tt5545674 — The Constitution — dossier `runs/shared/run_i/dossiers/tt5545674.md`; enrichment `runs/shared/run_i/dossiers/tt5545674.enrichment.md`
- tt6164212 — Suitcases of Memories — dossier `runs/shared/run_i/dossiers/tt6164212.md`; enrichment `runs/shared/run_i/dossiers/tt6164212.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
- tt6676480 — Episode #1.15 — dossier `runs/shared/run_i/dossiers/tt6676480.md`; enrichment `runs/shared/run_i/dossiers/tt6676480.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence

**Write**, in `runs/shared/run_i/scope/scope-b19-c2/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); then run `uv run runs/shared/code/codify.py check --run runs/shared/run_i --stage scope --agent scope-b19-c2` and fix every error it reports, until it reports none;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/shared/run_i/scope/scope-b19-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each field, and the hardest calls.
