You are warnings coder warnings-b04-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to the fields that drive its story, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `runs/shared/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that its table of stories names for it, in episode order; skip the episodes the table marks as only a mention. A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Work from the files, not from memory of the works. Run `runs/shared/code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (5):**
- tt0504733 Acapulco H.E.A.T. "Code Name: Perfect Specimen": runs/shared/run_l/dossiers/tt0504733.md, runs/shared/run_l/dossiers/tt0504733.enrichment.md, runs/shared/run_l/codings/tt0504733/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (mention), medical_research (central)
- tt0519432 Batman Beyond "Splicers": runs/shared/run_l/dossiers/tt0519432.md, runs/shared/run_l/dossiers/tt0519432.enrichment.md, runs/shared/run_l/codings/tt0519432/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant), medical_research (mention)
- tt0616583 John Doe "Doe or Die": runs/shared/run_l/dossiers/tt0616583.md, runs/shared/run_l/dossiers/tt0616583.enrichment.md, runs/shared/run_l/codings/tt0616583/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant)
- tt0629573 Law & Order: Criminal Intent "Shibboleth": runs/shared/run_l/dossiers/tt0629573.md, runs/shared/run_l/dossiers/tt0629573.enrichment.md, runs/shared/run_l/codings/tt0629573/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (mention), psychological (relevant)
- tt0652156 Mr. Show with Bob and David "Life Is Precious and God and the Bible": runs/shared/run_l/dossiers/tt0652156.md, runs/shared/run_l/dossiers/tt0652156.enrichment.md, runs/shared/run_l/codings/tt0652156/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (relevant)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run runs/shared/code/warning_coding.py check runs/shared/run_l/warnings/warnings-b04-c1 --codings runs/shared/run_l/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/shared/run_l/warnings/warnings-b04-c1/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/shared/run_l/warnings/warnings-b04-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
