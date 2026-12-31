You are warnings coder warnings-b01-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to the fields that drive its story, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/run_v/rules/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `runs/shared/run_v/rules/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `runs/shared/run_v/dossiers/episodes/` that its table of stories names for it, in episode order; skip the episodes the table marks as only a mention. A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Work from the files, not from memory of the works. Run `runs/shared/code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (5):**
- tt0053200 A Question of Infidelity: runs/shared/run_v/dossiers/tt0053200.md, runs/shared/run_v/dossiers/tt0053200.enrichment.md, runs/shared/run_v/codings/tt0053200/facts.json; units: none (the whole work: unit not_applicable)
    - fields: genetic (mention), reproductive (central), medical (relevant)
- tt0074475 Embryo: runs/shared/run_v/dossiers/tt0074475.md, runs/shared/run_v/dossiers/tt0074475.enrichment.md, runs/shared/run_v/codings/tt0074475/facts.json; units: none (the whole work: unit not_applicable)
    - fields: genetic (mention), reproductive (central), medical (relevant), medical_research (central), veterinary (relevant)
- tt5536610 Private Life: runs/shared/run_v/dossiers/tt5536610.md, runs/shared/run_v/dossiers/tt5536610.enrichment.md, runs/shared/run_v/codings/tt5536610/facts.json; units: none (the whole work: unit not_applicable)
    - fields: genetic (mention), reproductive (central), medical (mention), mind_not_stated (mention)
- tt1621426 Natural Selection: runs/shared/run_v/dossiers/tt1621426.md, runs/shared/run_v/dossiers/tt1621426.enrichment.md, runs/shared/run_v/codings/tt1621426/facts.json; units: none (the whole work: unit not_applicable)
    - fields: reproductive (relevant), medical (relevant)
- tt2209159 Modern Family: Aunt Mommy: runs/shared/run_v/dossiers/tt2209159.md, runs/shared/run_v/dossiers/tt2209159.enrichment.md, runs/shared/run_v/codings/tt2209159/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), reproductive (central)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run runs/shared/code/warning_coding.py check runs/shared/run_v/warnings/warnings-b01-c2 --codings runs/shared/run_v/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/shared/run_v/warnings/warnings-b01-c2/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/shared/run_v/warnings/warnings-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
