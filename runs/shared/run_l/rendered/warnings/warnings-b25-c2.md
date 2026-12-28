You are warnings coder warnings-b25-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to the fields that drive its story, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `runs/shared/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that its table of stories names for it, in episode order; skip the episodes the table marks as only a mention. A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Work from the files, not from memory of the works. Run `runs/shared/code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt1258189 Survivors: runs/shared/run_l/dossiers/tt1258189.md, runs/shared/run_l/dossiers/tt1258189.enrichment.md, runs/shared/run_l/codings/tt1258189/facts.json; units: The laboratory, Anya the doctor, Ep 1.1 "Episode 1": the epidemic, Bob's broken leg, Ep 1.3 "Episode 3": Kate's family in isolation, Ep 2.5 "Episode 5": Sarah's quarantine
    - fields: The laboratory: genetic (relevant), medical_research (central); Anya the doctor: medical (central), psychiatric (mention); Ep 1.1 "Episode 1": the epidemic: medical (relevant); Bob's broken leg: medical (relevant); Ep 1.3 "Episode 3": Kate's family in isolation: medical (central); Ep 2.5 "Episode 5": Sarah's quarantine: medical (central)
    - settled storylines (units): The laboratory (arc: tt1319024, tt1326101, tt1326102, tt1326104, tt1310628, tt1581226, tt1581227, tt1581230, tt1581231); Anya the doctor (arc: tt1319024, tt1326101, tt1326104, tt1310628, tt1581226, tt1581229, tt1581231); Ep 1.1 "Episode 1": the epidemic (episode: tt1319024); Bob's broken leg (arc: tt1326101, tt1310628); Ep 1.3 "Episode 3": Kate's family in isolation (episode: tt1326102); Ep 2.5 "Episode 5": Sarah's quarantine (episode: tt1581230)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run runs/shared/code/warning_coding.py check runs/shared/run_l/warnings/warnings-b25-c2 --codings runs/shared/run_l/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/shared/run_l/warnings/warnings-b25-c2/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/shared/run_l/warnings/warnings-b25-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
