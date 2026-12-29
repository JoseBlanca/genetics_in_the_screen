You are scope checker scope-b10-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you decide whether it belongs in the database, which fields its story has, how relevant each is to the plot, and, for genetics, in which groups, and which side the work takes on nature versus nurture. Another checker decides the same works independently; the curator settles where you differ.

**Read, and read only:**
1. `runs/shared/sheets/scope_check.md` (your sheet: read it in full first);
2. for each work, the files listed with it, the episode dossiers and enrichment file the sheet names, and the dialogue files that `uv run runs/shared/code/enrich_context.py --run runs/shared/run_p <id>` lists (searched with `zgrep`, as the sheet says).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt0284769 — Askari — dossier `runs/shared/run_p/dossiers/tt0284769.md`; enrichment `runs/shared/run_p/dossiers/tt0284769.enrichment.md`
- tt0301339 — Gentle Ben — dossier `runs/shared/run_p/dossiers/tt0301339.md`; enrichment `runs/shared/run_p/dossiers/tt0301339.enrichment.md`
- tt0302531 — Endangered Species — dossier `runs/shared/run_p/dossiers/tt0302531.md`; enrichment `runs/shared/run_p/dossiers/tt0302531.enrichment.md`
- tt0302739 — The Lost World — dossier `runs/shared/run_p/dossiers/tt0302739.md`; enrichment `runs/shared/run_p/dossiers/tt0302739.enrichment.md`
- tt0305396 — The Crocodile Hunter: Collision Course — dossier `runs/shared/run_p/dossiers/tt0305396.md`; enrichment `runs/shared/run_p/dossiers/tt0305396.enrichment.md`

**Write**, in `runs/shared/run_p/scope/scope-b10-c2/` only:
- one `<imdb_id>.scope.json` per work, exactly in the sheet's format (valid JSON, no null); then run `uv run runs/shared/code/codify.py check --run runs/shared/run_p --stage scope --agent scope-b10-c2` and fix every error it reports, until it reports none;
- `feedback.md`: rules that were unclear, with the work and the passage; works whose dossier was too thin to decide; minutes per work.

Helper files only in `runs/shared/run_p/scope/scope-b10-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works checked, how many in and out of scope, the relevance of each field, and the hardest calls.
