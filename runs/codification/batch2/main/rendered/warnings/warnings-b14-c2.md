You are warnings coder warnings-b14-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to genetics, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `docs/agent_docs/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `works/dossiers/episodes/` that its table "The genetic stories" names for it, in episode order; skip the episodes the table marks "genetics mentioned only". A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder and the fact codings listed with your works. Do not search the web or download anything. Work from the files, not from memory of the works. Run `code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (5):**
- tt12837488 World of Tomorrow Episode Three: The Absent Destinations of David Prime: works/dossiers/tt12837488.md, works/dossiers/tt12837488.enrichment.md, runs/codification/batch2/main/codings/tt12837488/facts.json; units: none (the whole work: unit not_applicable)
- tt8322060 Tremors: Shrieker Island: works/dossiers/tt8322060.md, works/dossiers/tt8322060.enrichment.md, runs/codification/batch2/main/codings/tt8322060/facts.json; units: none (the whole work: unit not_applicable)
- tt9896768 The Immortal Wars: Rebirth: works/dossiers/tt9896768.md, works/dossiers/tt9896768.enrichment.md, runs/codification/batch2/main/codings/tt9896768/facts.json; units: none (the whole work: unit not_applicable)
- tt15662488 Silent Witness "History - Part Six": works/dossiers/tt15662488.md, works/dossiers/tt15662488.enrichment.md, runs/codification/batch2/main/codings/tt15662488/facts.json; units: none (the whole work: unit not_applicable)
- tt22881862 NCIS: Los Angeles "Survival of the Fittest": works/dossiers/tt22881862.md, works/dossiers/tt22881862.enrichment.md, runs/codification/batch2/main/codings/tt22881862/facts.json; units: none (the whole work: unit not_applicable)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run code/warning_coding.py check runs/codification/batch2/main/warnings/warnings-b14-c2 --codings runs/codification/batch2/main/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/codification/batch2/main/warnings/warnings-b14-c2/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/codification/batch2/main/warnings/warnings-b14-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
