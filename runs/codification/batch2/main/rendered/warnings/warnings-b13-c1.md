You are warnings coder warnings-b13-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to genetics, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `docs/agent_docs/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `works/dossiers/episodes/` that its table "The genetic stories" names for it, in episode order; skip the episodes the table marks "genetics mentioned only". A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder and the fact codings listed with your works. Do not search the web or download anything. Work from the files, not from memory of the works. Run `code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (5):**
- tt6704606 Madam Secretary "Revelation": works/dossiers/tt6704606.md, works/dossiers/tt6704606.enrichment.md, runs/codification/batch2/main/codings/tt6704606/facts.json; units: none (the whole work: unit not_applicable)
- tt5981944 The Invisible Boy: Second Generation: works/dossiers/tt5981944.md, works/dossiers/tt5981944.enrichment.md, runs/codification/batch2/main/codings/tt5981944/facts.json; units: none (the whole work: unit not_applicable)
- tt5258074 Crossbreed: works/dossiers/tt5258074.md, works/dossiers/tt5258074.enrichment.md, runs/codification/batch2/main/codings/tt5258074/facts.json; units: none (the whole work: unit not_applicable)
- tt6034774 Loophole: works/dossiers/tt6034774.md, works/dossiers/tt6034774.enrichment.md, runs/codification/batch2/main/codings/tt6034774/facts.json; units: none (the whole work: unit not_applicable)
- tt11580602 Coroner "CRISPR SISTR": works/dossiers/tt11580602.md, works/dossiers/tt11580602.enrichment.md, runs/codification/batch2/main/codings/tt11580602/facts.json; units: none (the whole work: unit not_applicable)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run code/warning_coding.py check runs/codification/batch2/main/warnings/warnings-b13-c1 --codings runs/codification/batch2/main/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/codification/batch2/main/warnings/warnings-b13-c1/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/codification/batch2/main/warnings/warnings-b13-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
