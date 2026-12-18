You are fact coder fact-p2-b05-c1 in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Some works are coded by a second coder independently, to measure agreement: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `docs/agent_docs/sheets/facts_format.md` (your output format; follow its example exactly);
3. `docs/agent_docs/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table "The genetic stories" lists its arcs and episodes and their episode dossiers in `works/dossiers/episodes/`: read those too, and use its arcs and episodes as your units.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not other sheets or notes in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5):**
- tt1147511 — Doraemon: Nobita and the Birth of Japan — dossier `works/dossiers/tt1147511.md`; enrichment `works/dossiers/tt1147511.enrichment.md`
- tt0101962 — Godzilla vs. King Ghidorah — dossier `works/dossiers/tt0101962.md`; enrichment `works/dossiers/tt0101962.enrichment.md`
- tt0110093 — I Love Trouble — dossier `works/dossiers/tt0110093.md`; enrichment `works/dossiers/tt0110093.enrichment.md`
- tt0610945 — The Incredible Hulk "Man to Man, Beast to Beast" — dossier `works/dossiers/tt0610945.md`; enrichment `works/dossiers/tt0610945.enrichment.md`
- tt0118912 — DNA — dossier `works/dossiers/tt0118912.md`; enrichment `works/dossiers/tt0118912.enrichment.md`

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("fact-p2-b05-c1") and `central_conflict` (sheet §2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run code/validate_coding.py facts runs/codification/trial100/facts/fact-p2-b05-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/codification/trial100/facts/fact-p2-b05-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/codification/trial100/facts/fact-p2-b05-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
