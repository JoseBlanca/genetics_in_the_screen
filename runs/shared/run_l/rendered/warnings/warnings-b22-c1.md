You are warnings coder warnings-b22-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet. For each work below you record the dangers the work attaches to the fields that drive its story, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/warnings/warnings.md` (your sheet: read it in full first, and keep it at hand) and `runs/shared/sheets/warnings/warnings_format.md` (your output);
2. for each work, the files listed with it: its dossier, its enrichment (evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read, for each unit (storyline) the fact coding has, the enrichment's paragraph on that story and then the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that its table of stories names for it, in episode order; skip the episodes the table marks as only a mention. A series whose fact coding has no units is one story: read the episode dossiers the table names, and write `unit: not_applicable` in every entry.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` or `results/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Work from the files, not from memory of the works. Run `runs/shared/code/warning_coding.py` as below, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt1043813 Titans: runs/shared/run_l/dossiers/tt1043813.md, runs/shared/run_l/dossiers/tt1043813.enrichment.md, runs/shared/run_l/codings/tt1043813/facts.json; units: Caulder, Ep 7 "Asylum", Conner and Cadmus, Slade, Crane, S3 Ep 3 "Hank & Dove", S4 Ep 3 "Jinx", S4 Ep 5 "Inside Man", S4 Ep 12 "Titans Forever"
    - fields: Caulder: genetic (relevant), medical (relevant), medical_research (central); Ep 7 "Asylum": medical_research (relevant), psychiatric (relevant); Conner and Cadmus: genetic (central), medical (relevant), medical_research (mention), psychiatric (central); Slade: genetic (relevant), medical_research (relevant); Crane: genetic (mention), medical (mention), medical_research (central), psychiatric (mention), psychological (relevant), mind_not_stated (mention); S3 Ep 3 "Hank & Dove": medical (relevant); S4 Ep 3 "Jinx": genetic (relevant); S4 Ep 5 "Inside Man": genetic (relevant), medical (central); S4 Ep 12 "Titans Forever": medical (relevant), medical_research (mention)
    - settled storylines (units): Caulder (arc: tt7342436, tt23221718); Ep 7 "Asylum" (episode: tt7342442); Conner and Cadmus (arc: tt9225720, tt9225722, tt9225728, tt9225730, tt9225734, tt10883300, tt15698938); Slade (arc: tt9225724, tt9225730, tt9225734, tt10883300); Crane (arc: tt11265782, tt13851778, tt14135952, tt14094034, tt14135956, tt14795422); S3 Ep 3 "Hank & Dove" (episode: tt13606778); S4 Ep 3 "Jinx" (episode: tt22640478); S4 Ep 5 "Inside Man" (episode: tt22640484); S4 Ep 12 "Titans Forever" (episode: tt23221722)

**Procedure, for each work in turn:** read the files; write `<imdb_id>.warnings.json`; then run `uv run runs/shared/code/warning_coding.py check runs/shared/run_l/warnings/warnings-b22-c1 --codings runs/shared/run_l/codings` and fix every error it reports, until it reports none.

**Write**, in `runs/shared/run_l/warnings/warnings-b22-c1/` only:
- one `<imdb_id>.warnings.json` per work;
- `feedback.md`: where the sheet was unclear or forced a choice, naming the works and the rule or code; every danger you put under `other`; minutes per work.

Helper files only in `runs/shared/run_l/warnings/warnings-b22-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works coded, entries per work, the check's final result, and the three hardest calls.
