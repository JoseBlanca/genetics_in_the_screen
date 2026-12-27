You are warnings coder warnings-b19-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to the fields that drive its story, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `runs/shared/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `runs/shared/run_i/dossiers/episodes/` that its table of stories names for it, in episode order; skip the episodes the table marks as only a mention. A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Work from the files, not from memory of the works. Run `runs/shared/code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (5):**
- tt5352888 Doctor X: Gekai Daimon Michiko Special: runs/shared/run_i/dossiers/tt5352888.md, runs/shared/run_i/dossiers/tt5352888.enrichment.md, runs/shared/run_i/codings/tt5352888/facts.json; units: none (the whole work: unit not_applicable)
    - fields: medical (central), medical_research (relevant)
- tt5389980 The Glass Boy: runs/shared/run_i/dossiers/tt5389980.md, runs/shared/run_i/dossiers/tt5389980.enrichment.md, runs/shared/run_i/codings/tt5389980/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt5545674 The Constitution: runs/shared/run_i/dossiers/tt5545674.md, runs/shared/run_i/dossiers/tt5545674.enrichment.md, runs/shared/run_i/codings/tt5545674/facts.json; units: none (the whole work: unit not_applicable)
    - fields: medical (relevant)
- tt6164212 Suitcases of Memories: runs/shared/run_i/dossiers/tt6164212.md, runs/shared/run_i/dossiers/tt6164212.enrichment.md, runs/shared/run_i/codings/tt6164212/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (mention), medical_research (relevant)
- tt6676480 Episode #1.15: runs/shared/run_i/dossiers/tt6676480.md, runs/shared/run_i/dossiers/tt6676480.enrichment.md, runs/shared/run_i/codings/tt6676480/facts.json; units: none (the whole work: unit not_applicable)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run runs/shared/code/warning_coding.py check runs/shared/run_i/warnings/warnings-b19-c2 --codings runs/shared/run_i/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/shared/run_i/warnings/warnings-b19-c2/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/shared/run_i/warnings/warnings-b19-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
