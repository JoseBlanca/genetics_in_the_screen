You are fact coder facts-b31-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `docs/agent_docs/sheets/facts_format.md` (your output format; follow its example exactly);
3. `docs/agent_docs/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table "The genetic stories" lists its arcs and episodes and their episode dossiers in `works/dossiers/episodes/`: read those too. The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the sheet folders A or B, notes or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything. Run `code/validate_coding.py` as the procedure says, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt7588054 — Roswell, New Mexico — dossier `works/dossiers/tt7588054.md`; enrichment `works/dossiers/tt7588054.enrichment.md`
    - settled storylines (units): Ep 1.1 "Pilot" (episode: tt8473540); The serum and the antidote (arc: tt9059974, tt9149020, tt9309880, tt9308344, tt9364380, tt9387230); The weapon that targets DNA (arc: tt9364380, tt9387230, tt10887608, tt11560998, tt11561004, tt11595656); Liz's medicine from alien DNA (arc: tt10887608, tt11251988, tt11560998, tt11561004, tt11595656); Maria's descent and the Caulfield trial (arc: tt11185536, tt11332942, tt11561004, tt11595656); Max, the Dictator's clone (arc: tt11568554, tt13428534, tt13890734, tt13890744, tt13890754, tt13949590, tt13971236, tt13996592, tt14140606, tt14303008, tt14303016, tt14303028); Shivani, the cure and the mist (arc: tt13977658, tt19406000, tt19406088, tt15806690, tt19406132, tt21027880, tt21636148, tt21819180); Jones's followers and the way to Oasis (arc: tt13977658, tt19406000, tt19406030, tt19406088, tt15806690, tt21027880, tt21636148, tt21819180)

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("facts-b31-c1") and `central_conflict` (sheet §2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). When the story ends, destroys or abandons a genetic project, its laboratory, samples or records, code that as its own `halt` action (sheet §5.1, A7): it is easily left out. You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run code/validate_coding.py facts runs/codification/batch5/main/facts/facts-b31-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/codification/batch5/main/facts/facts-b31-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/codification/batch5/main/facts/facts-b31-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
