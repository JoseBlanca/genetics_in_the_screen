You are warnings coder warnings-b09-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to the fields that drive its story, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `runs/shared/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that its table of stories names for it, in episode order; skip the episodes the table marks as only a mention. A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Work from the files, not from memory of the works. Run `runs/shared/code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (5):**
- tt1772984 My Best Bodyguard: runs/shared/run_l/dossiers/tt1772984.md, runs/shared/run_l/dossiers/tt1772984.enrichment.md, runs/shared/run_l/codings/tt1772984/facts.json; units: none (the whole work: unit not_applicable)
    - fields: genetic (central), medical (mention), medical_research (central)
- tt1805236 Gav-n: runs/shared/run_l/dossiers/tt1805236.md, runs/shared/run_l/dossiers/tt1805236.enrichment.md, runs/shared/run_l/codings/tt1805236/facts.json; units: none (the whole work: unit not_applicable)
    - fields: genetic (relevant)
- tt1856101 Blade Runner 2049: runs/shared/run_l/dossiers/tt1856101.md, runs/shared/run_l/dossiers/tt1856101.enrichment.md, runs/shared/run_l/codings/tt1856101/facts.json; units: none (the whole work: unit not_applicable)
    - fields: genetic (central), medical (mention), mind_not_stated (relevant)
- tt19359352 Guilty Minds "Plan Your Baby": runs/shared/run_l/dossiers/tt19359352.md, runs/shared/run_l/dossiers/tt19359352.enrichment.md, runs/shared/run_l/codings/tt19359352/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), reproductive (central), medical (mention)
- tt19798116 Maybe Baby: runs/shared/run_l/dossiers/tt19798116.md, runs/shared/run_l/dossiers/tt19798116.enrichment.md, runs/shared/run_l/codings/tt19798116/facts.json; units: none (the whole work: unit not_applicable)
    - fields: genetic (mention), reproductive (central), medical (relevant), psychological (mention)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run runs/shared/code/warning_coding.py check runs/shared/run_l/warnings/warnings-b09-c2 --codings runs/shared/run_l/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/shared/run_l/warnings/warnings-b09-c2/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/shared/run_l/warnings/warnings-b09-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
