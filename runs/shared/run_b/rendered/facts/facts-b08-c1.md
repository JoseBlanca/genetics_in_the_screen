You are fact coder facts-b08-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `runs/shared/sheets/facts_format.md` (your output format; follow its example exactly);
3. `runs/shared/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table of stories lists its arcs and episodes and their episode dossiers in `runs/shared/run_b/dossiers/episodes/`: read those too. The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2.2). The settled fields listed with a work are its `fields` (sheet §2.1).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, no other sheet, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything. Run `runs/shared/code/validate_coding.py` as the procedure says, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt7020164 — The Fatal Mission — dossier `runs/shared/run_b/dossiers/tt7020164.md`; enrichment `runs/shared/run_b/dossiers/tt7020164.enrichment.md`
    - fields: genetic (relevant), medical (relevant)
    - fields of its storylines: Germ warfare in Tengchong (tt7171550, tt7171552, tt7171558, tt7171592, tt7171614): genetic (central); The new weapon of the Kachin Hills (tt7171612, tt7171618, tt7171624, tt7171622, tt7171626, tt7171628, tt7171630): genetic (relevant); The American patient (tt7171568, tt7171570, tt7171574, tt7171588): medical (relevant); Captain Liao's wound (tt7171602, tt7171604, tt7171606): medical (central); The poisonous trees (tt7171560, tt7171564): medical (central); The brother's transfusion (tt7171556): medical (central); An Zi's wounds (tt7171552, tt7171558): medical (relevant)
    - settled storylines (units): Germ warfare in Tengchong (arc: tt7171550, tt7171552, tt7171558, tt7171592, tt7171614); An Zi's wounds (arc: tt7171552, tt7171558); Ep 7 "The brother's transfusion" (episode: tt7171556); The poisonous trees (arc: tt7171560, tt7171564); The American patient (arc: tt7171568, tt7171570, tt7171574, tt7171588); Captain Liao's wound (arc: tt7171602, tt7171604, tt7171606); The new weapon of the Kachin Hills (arc: tt7171612, tt7171618, tt7171626, tt7171630)

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("facts-b08-c1") and `central_conflict` (sheet §2.2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). When the story ends, destroys or abandons a project of a field, its laboratory, institution, samples or records, code that as its own `halt` action (sheet §5.1, A7): it is easily left out. You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run runs/shared/code/validate_coding.py facts runs/shared/run_b/facts/facts-b08-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/shared/run_b/facts/facts-b08-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/shared/run_b/facts/facts-b08-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
