You are fact coder facts-b17-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `docs/agent_docs/sheets/facts_format.md` (your output format; follow its example exactly);
3. `docs/agent_docs/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table "The genetic stories" lists its arcs and episodes and their episode dossiers in `works/dossiers/episodes/`: read those too. The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the sheet folders A or B, notes or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything. Run `code/validate_coding.py` as the procedure says, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt0123816 — Earth: Final Conflict — dossier `works/dossiers/tt0123816.md`; enrichment `works/dossiers/tt0123816.enrichment.md`
    - settled storylines (units): Ep 1.3 "Miracle" (episode: tt0568687); Ep 1.7 "Resurrection" (episode: tt0568700); The skrills (arc: tt0568704, tt0568658); Rayna and the probe (arc: tt0568725, tt0568654, tt0568719); Rho'ha (arc: tt0568694, tt0568681); Ep 1.19 "Through the Looking Glass" (episode: tt0568733); Liam, the human-Kimera hybrid (arc: tt0568722, tt0568719, tt0568731, tt0568660); Ep 2.5 "Moonscape" (episode: tt0568688); Ep 2.9 "Between Heaven and Hell" (episode: tt0568640); Ep 2.13 "Second Chances" (episode: tt0568705); Lili and the human-Jaridian child (arc: tt0568729, tt0568634, tt0568720); Ep 3.7 "A Little Bit of Heaven" (episode: tt0568630); Ep 3.8 "Pad'ar" (episode: tt0568693); The joining of Taelons and Jaridians (arc: tt0568632, tt0568728, tt0568698); Ep 4.2 "First Breath" (episode: tt0568663); Sandoval's genes in the clinic embryos (arc: tt0568685, tt0568647); The Atavus-human hybrids (arc: tt0568727, tt0568711, tt0568714, tt0568668, tt0568643, tt0568649, tt0568636, tt0568651, tt0568715, tt0568653, tt0568672, tt0568639, tt0568712, tt0568709, tt0568723)

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("facts-b17-c1") and `central_conflict` (sheet §2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). When the story ends, destroys or abandons a genetic project, its laboratory, samples or records, code that as its own `halt` action (sheet §5.1, A7): it is easily left out. You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run code/validate_coding.py facts runs/codification/batch6/main/facts/facts-b17-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/codification/batch6/main/facts/facts-b17-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/codification/batch6/main/facts/facts-b17-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
