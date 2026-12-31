You are fact coder facts-b21-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `docs/agent_docs/sheets/facts_format.md` (your output format; follow its example exactly);
3. `docs/agent_docs/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table "The genetic stories" lists its arcs and episodes and their episode dossiers in `works/dossiers/episodes/`: read those too. The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the sheet folders A or B, notes or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything. Run `code/validate_coding.py` as the procedure says, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt0213327 — Andromeda — dossier `works/dossiers/tt0213327.md`; enrichment `works/dossiers/tt0213327.enrichment.md`
    - settled storylines (units): Ep 1.5 "Double Helix" (episode: tt0512235); Ep 1.9 "A Rose in the Ashes" (episode: tt0512215); The reincarnated Progenitor (arc: tt0512256, tt0512310, tt0512246, tt0512312, tt0512233, tt0512231, tt0512265, tt0512302); Ep 1.15 "Forced Perspective" (episode: tt0512242); Ep 1.18 "The Devil Take the Hindmost" (episode: tt0512271); Ep 2.8 "Home Fires" (episode: tt0512245); Genetic purity: Genites and Templars (arc: tt0512246, tt0512309, tt0512217); Ep 3.14 "The Right Horse" (episode: tt0512288); Ep 4.14 "The Others" (episode: tt0512285); Ep 5.3 "Phear Phactor Phenom" (episode: tt0512260); The mother of the Nietzscheans (arc: tt0512264, tt0512255, tt0512259, tt0512257, tt0512277)

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("facts-b21-c1") and `central_conflict` (sheet §2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). When the story ends, destroys or abandons a genetic project, its laboratory, samples or records, code that as its own `halt` action (sheet §5.1, A7): it is easily left out. You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run code/validate_coding.py facts runs/codification/batch4/main/facts/facts-b21-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/codification/batch4/main/facts/facts-b21-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/codification/batch4/main/facts/facts-b21-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
