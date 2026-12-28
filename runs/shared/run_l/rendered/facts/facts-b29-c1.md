You are fact coder facts-b29-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `runs/shared/sheets/facts_format.md` (your output format; follow its example exactly);
3. `runs/shared/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table of stories lists its arcs and episodes and their episode dossiers in `runs/shared/run_l/dossiers/episodes/`: read those too. The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2.2). The settled fields listed with a work are its `fields` (sheet §2.1).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, no other sheet, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Run `runs/shared/code/validate_coding.py` as the procedure says, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt1740299 — The Man in the High Castle — dossier `runs/shared/run_l/dossiers/tt1740299.md`; enrichment `runs/shared/run_l/dossiers/tt1740299.enrichment.md`
    - fields: genetic (relevant), medical (relevant), medical_research (mention), psychiatric (relevant), mind_not_stated (mention)
    - fields of its storylines: Thomas Smith's inherited disease (tt4845296, tt5646866, tt5673892, tt5880462, tt5880476, tt6014326, tt6039452, tt5952350, tt6386614, tt6386620, tt6386624, tt6386632, tt6386636, tt6386638, tt6386640): genetic (central), medical (relevant); Lebensborn (tt5833860, tt5880462, tt6014326, tt6386614, tt6386620, tt6386632, tt6386630, tt6386636): genetic (relevant); Helen's analysis with Dr. Ryan (tt6386620, tt6386624, tt6386628, tt6386632, tt6386630, tt6386634, tt6386636): genetic (mention), psychiatric (central); Juliana's racial assessment (tt5646866): genetic (mention); Bell's sterilisation (tt8856420): genetic (mention), medical (mention); The Eugenics class (tt8856422): genetic (mention)
    - settled storylines (units): Thomas Smith's inherited disease (arc: tt4845296, tt5646866, tt5673892, tt5880462, tt5880476, tt6039452, tt5952350, tt6386614, tt6386620, tt6386624, tt6386632, tt6386636, tt6386638, tt6386640); Lebensborn (arc: tt5833860, tt5880462, tt6386614, tt6386620, tt6386632, tt6386630, tt6386636); Helen's analysis with Dr. Ryan (arc: tt6386620, tt6386624, tt6386632, tt6386630, tt6386634, tt6386636)

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("facts-b29-c1") and `central_conflict` (sheet §2.2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). When the story ends, destroys or abandons a project of a field, its laboratory, institution, samples or records, code that as its own `halt` action (sheet §5.1, A7): it is easily left out. You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run runs/shared/code/validate_coding.py facts runs/shared/run_l/facts/facts-b29-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/shared/run_l/facts/facts-b29-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/shared/run_l/facts/facts-b29-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
