You are warnings coder warnings-b35-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to the fields that drive its story, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `runs/shared/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that its table of stories names for it, in episode order; skip the episodes the table marks as only a mention. A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Work from the files, not from memory of the works. Run `runs/shared/code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt6156584 Snowpiercer: runs/shared/run_l/dossiers/tt6156584.md, runs/shared/run_l/dossiers/tt6156584.enrichment.md, runs/shared/run_l/codings/tt6156584/facts.json; units: The Drawers, The cold treatment, The Gemini trials, Audrey's Nightcar sessions, S3E7 "Ouroboros", Alex's donor father
    - fields: The Drawers: medical (mention), medical_research (relevant); The cold treatment: genetic (central), medical (relevant), medical_research (central); The Gemini trials: medical_research (relevant); Audrey's Nightcar sessions: mind_not_stated (central); S3E7 "Ouroboros": medical (relevant); Alex's donor father: genetic (mention), reproductive (relevant)
    - settled storylines (units): The Drawers (arc: tt6900132, tt8157204, tt8157206, tt8157208, tt8157210, tt8157212, tt8157214, tt8157216, tt11162544, tt15215394, tt14979996, tt15079028, tt15061636); The cold treatment (arc: tt11146896, tt11165534, tt11165544, tt11165554, tt11170770, tt11162544, tt11162546, tt11162550, tt14979996, tt15215398, tt15127814, tt15061636, tt15155850, tt32020925, tt31805239, tt31805241, tt31805243, tt31805246, tt32020945); The Gemini trials (arc: tt31867311, tt31805239, tt31805241); Audrey's Nightcar sessions (arc: tt8157204, tt11162540, tt11162546, tt15127818); S3E7 "Ouroboros" (episode: tt15127818); Alex's donor father (arc: tt31805246, tt32020945)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run runs/shared/code/warning_coding.py check runs/shared/run_l/warnings/warnings-b35-c1 --codings runs/shared/run_l/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/shared/run_l/warnings/warnings-b35-c1/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/shared/run_l/warnings/warnings-b35-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
