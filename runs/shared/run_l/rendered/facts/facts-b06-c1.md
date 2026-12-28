You are fact coder facts-b06-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `runs/shared/sheets/facts_format.md` (your output format; follow its example exactly);
3. `runs/shared/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table of stories lists its arcs and episodes and their episode dossiers in `runs/shared/run_l/dossiers/episodes/`: read those too. The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2.2). The settled fields listed with a work are its `fields` (sheet §2.1).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, no other sheet, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Run `runs/shared/code/validate_coding.py` as the procedure says, but do not open its source: the sheet and the format are your rules.

**Your works (5):**
- tt10545296 — The Hunger Games: The Ballad of Songbirds & Snakes — dossier `runs/shared/run_l/dossiers/tt10545296.md`; enrichment `runs/shared/run_l/dossiers/tt10545296.enrichment.md`
    - fields: genetic (relevant), medical (mention), medical_research (mention)
- tt10603260 — Mike Tyson Mysteries "The Bucket List" — dossier `runs/shared/run_l/dossiers/tt10603260.md`; enrichment `runs/shared/run_l/dossiers/tt10603260.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central)
- tt12445718 — Scissor Seven "The Stan Trip" — dossier `runs/shared/run_l/dossiers/tt12445718.md`; enrichment `runs/shared/run_l/dossiers/tt12445718.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (mention), medical_research (mention)
- tt1273116 — New Tricks "Couldn't Organise One" — dossier `runs/shared/run_l/dossiers/tt1273116.md`; enrichment `runs/shared/run_l/dossiers/tt1273116.enrichment.md`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (mention)
- tt1277731 — Reptisaurus — dossier `runs/shared/run_l/dossiers/tt1277731.md`; enrichment `runs/shared/run_l/dossiers/tt1277731.enrichment.md`
    - fields: genetic (central), medical (mention), nature_study (mention)

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("facts-b06-c1") and `central_conflict` (sheet §2.2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). When the story ends, destroys or abandons a project of a field, its laboratory, institution, samples or records, code that as its own `halt` action (sheet §5.1, A7): it is easily left out. You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run runs/shared/code/validate_coding.py facts runs/shared/run_l/facts/facts-b06-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/shared/run_l/facts/facts-b06-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/shared/run_l/facts/facts-b06-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
