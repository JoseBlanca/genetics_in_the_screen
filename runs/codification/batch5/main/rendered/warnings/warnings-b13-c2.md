You are warnings coder warnings-b13-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to genetics, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `docs/agent_docs/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `works/dossiers/episodes/` that its table "The genetic stories" names for it, in episode order; skip the episodes the table marks "genetics mentioned only". A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder and the fact codings listed with your works. Do not search the web or download anything. Work from the files, not from memory of the works. Run `code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (5):**
- tt13696224 Episode #2.10: works/dossiers/tt13696224.md, works/dossiers/tt13696224.enrichment.md, runs/codification/batch5/main/codings/tt13696224/facts.json; units: none (the whole work: unit not_applicable)
- tt3450958 War for the Planet of the Apes: works/dossiers/tt3450958.md, works/dossiers/tt3450958.enrichment.md, runs/codification/batch5/main/codings/tt3450958/facts.json; units: none (the whole work: unit not_applicable)
- tt5475468 20 Weeks: works/dossiers/tt5475468.md, works/dossiers/tt5475468.enrichment.md, runs/codification/batch5/main/codings/tt5475468/facts.json; units: none (the whole work: unit not_applicable)
- tt6172666 Avengers of Justice: Farce Wars: works/dossiers/tt6172666.md, works/dossiers/tt6172666.enrichment.md, runs/codification/batch5/main/codings/tt6172666/facts.json; units: none (the whole work: unit not_applicable)
- tt1025100 Gemini Man: works/dossiers/tt1025100.md, works/dossiers/tt1025100.enrichment.md, runs/codification/batch5/main/codings/tt1025100/facts.json; units: none (the whole work: unit not_applicable)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run code/warning_coding.py check runs/codification/batch5/main/warnings/warnings-b13-c2 --codings runs/codification/batch5/main/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/codification/batch5/main/warnings/warnings-b13-c2/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/codification/batch5/main/warnings/warnings-b13-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
