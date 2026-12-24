You are fact coder facts-b21-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `docs/agent_docs/sheets/facts_format.md` (your output format; follow its example exactly);
3. `docs/agent_docs/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table "The genetic stories" lists its arcs and episodes and their episode dossiers in `works/dossiers/episodes/`: read those too. The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the sheet folders A or B, notes or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything. Run `code/validate_coding.py` as the procedure says, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt0429422 — ReGenesis — dossier `works/dossiers/tt0429422.md`; enrichment `works/dossiers/tt0429422.enrichment.md`
    - settled storylines (units): Mick (arc: tt0683338, tt0683347, tt0683348, tt0683345, tt0683353, tt0683342); Miranda (arc: tt0683338, tt0683347, tt0683348, tt0683350, tt0683353, tt0683351, tt0683346, tt0683349); Cloned Christ (arc: tt0683348, tt0683345); Prions (arc: tt0683345, tt0683350); Gene doping (arc: tt0683345, tt0683350); Leukemia trial (arc: tt0683353, tt0683342); Ep 1.7 "Faint Hope" (episode: tt0683342); Spanish flu (arc: tt0683353, tt0683342, tt0683351, tt0683346, tt0683349); Ep 1.8 "Blackout" (episode: tt0683339); Mexico (arc: tt0683352, tt0784492); Bob's dog (arc: tt0683351, tt0683346); Ep 2.1 "China" (episode: tt0683340); HIV escape mutant (arc: tt0683340, tt0784490); Korean line / Lethargica (arc: tt0683341, tt0683344, tt0683343, tt0825136, tt0683354, tt0802069, tt0844798, tt0756585); Engineered marijuana (arc: tt0683341, tt0683344); Cuba (arc: tt0683344, tt0825137, tt0683343); Ep 2.9 "Gene in a Bottle" (episode: tt0805308); Owen (arc: tt0683354, tt0939404, tt0939405, tt0878786); GM fish and the inversion (arc: tt0802069, tt0844798); Greenway (arc: tt1002507, tt1002508); The chimera (arc: tt1002507, tt1002508); Resistant C. difficile (arc: tt1022437, tt0954805); Smallpox (arc: tt0976019, tt0900881, tt1046754, tt1046753); Ep 3.10 "Unbearable" (episode: tt0943747); Magnetobacterium (arc: tt0910465, tt1046754, tt1046753, tt1197598); Bob, Roth and the clone (arc: tt0900881, tt0943747, tt0910465, tt1046754, tt1046753, tt1197598, tt1202128, tt1202131, tt1202130, tt1202126, tt1202132, tt1229316, tt1229313, tt1229314, tt1229315); Hep C (arc: tt1202128, tt1202131, tt1202130); Ep 4.9 "Unbottled" (episode: tt1202132); Ep 4.11 "Bloodless" (episode: tt1229313)

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("facts-b21-c1") and `central_conflict` (sheet §2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). When the story ends, destroys or abandons a genetic project, its laboratory, samples or records, code that as its own `halt` action (sheet §5.1, A7): it is easily left out. You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run code/validate_coding.py facts runs/codification/batch6/main/facts/facts-b21-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/codification/batch6/main/facts/facts-b21-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/codification/batch6/main/facts/facts-b21-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
