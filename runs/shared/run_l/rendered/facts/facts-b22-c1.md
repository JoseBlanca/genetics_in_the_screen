You are fact coder facts-b22-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `runs/shared/sheets/facts_format.md` (your output format; follow its example exactly);
3. `runs/shared/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table of stories lists its arcs and episodes and their episode dossiers in `runs/shared/run_l/dossiers/episodes/`: read those too. The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2.2). The settled fields listed with a work are its `fields` (sheet §2.1).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, no other sheet, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Run `runs/shared/code/validate_coding.py` as the procedure says, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt1043813 — Titans — dossier `runs/shared/run_l/dossiers/tt1043813.md`; enrichment `runs/shared/run_l/dossiers/tt1043813.enrichment.md`
    - fields: genetic (relevant), medical (relevant), medical_research (relevant), psychiatric (relevant), psychological (relevant), mind_not_stated (mention)
    - fields of its storylines: Caulder and Gar (tt7342436, tt23221718): genetic (relevant), medical (relevant), medical_research (central); Agnews Asylum (tt7342442): medical_research (relevant), psychiatric (relevant); Hank's concussions (tt7342448): medical (relevant), psychological (mention); Conner, the clone (tt7342452, tt9225720, tt9225722, tt9225728, tt10883300, tt15698938, tt22640470): genetic (central), medical (relevant), medical_research (mention); Cadmus's brain control (tt9225728, tt9225730, tt9225734, tt10883300): genetic (relevant), psychiatric (central); Slade's enhancement (tt9225712, tt9225724, tt9225734): genetic (relevant), medical_research (relevant); Justin and Kory (tt9225730, tt11265782, tt14067480, tt14135926): psychiatric (mention); The stolen Ebola strain (tt11265782): genetic (mention); Crane's drug (tt11265782, tt13851778, tt14135952, tt14094034, tt14135956, tt13441242, tt14795406, tt14795412, tt14795422): medical (mention), medical_research (central), mind_not_stated (mention); The bomb in Hank's chest (tt13606778): medical (relevant); Jason's therapy (tt13851778): psychological (relevant); The victims' mutation (tt22640478): genetic (relevant); The virus inside Conner (tt22640484): genetic (relevant), medical (central); Conner revived (tt23221722): medical (relevant)
    - settled storylines (units): Caulder (arc: tt7342436, tt23221718); Ep 7 "Asylum" (episode: tt7342442); Conner and Cadmus (arc: tt9225720, tt9225722, tt9225728, tt9225730, tt9225734, tt10883300, tt15698938); Slade (arc: tt9225724, tt9225730, tt9225734, tt10883300); Crane (arc: tt11265782, tt13851778, tt14135952, tt14094034, tt14135956, tt14795422); S3 Ep 3 "Hank & Dove" (episode: tt13606778); S4 Ep 3 "Jinx" (episode: tt22640478); S4 Ep 5 "Inside Man" (episode: tt22640484); S4 Ep 12 "Titans Forever" (episode: tt23221722)

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("facts-b22-c1") and `central_conflict` (sheet §2.2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). When the story ends, destroys or abandons a project of a field, its laboratory, institution, samples or records, code that as its own `halt` action (sheet §5.1, A7): it is easily left out. You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run runs/shared/code/validate_coding.py facts runs/shared/run_l/facts/facts-b22-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/shared/run_l/facts/facts-b22-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/shared/run_l/facts/facts-b22-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
