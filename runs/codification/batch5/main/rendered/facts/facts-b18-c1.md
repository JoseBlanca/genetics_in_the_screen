You are fact coder facts-b18-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record what happens, following your sheet exactly. Code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `docs/agent_docs/sheets/facts_format.md` (your output format; follow its example exactly);
3. `docs/agent_docs/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, the files listed with it: its dossier and its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier; evidence like the dossier, with the same source labels: where the enrichment corrects the dossier, follow the enrichment). For a series, the enrichment file's table "The genetic stories" lists its arcs and episodes and their episode dossiers in `works/dossiers/episodes/`: read those too. The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the sheet folders A or B, notes or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything. Run `code/validate_coding.py` as the procedure says, but do not open its source: the sheet and the format are your rules.

**Your works (1):**
- tt0131613 — Teenage Mutant Ninja Turtles — dossier `works/dossiers/tt0131613.md`; enrichment `works/dossiers/tt0131613.enrichment.md`
    - settled storylines (units): Origin and Splinter's cure (arc: tt0767631, tt0767566, tt0767600, tt0767605); Baxter Stockman (arc: tt0767565, tt0767554, tt0782613, tt0809059); Ep 2.8 "Invasion of the Punk Frogs" (episode: tt0767573); Ep 2.12 "The Catwoman from Channel Six" (episode: tt0767616); Ep 3.24 "Mutagen Monster" (episode: tt0767584); Ep 3.30 "Leatherhead: Terror of the Swamp" (episode: tt0764613); Ep 3.31 "Michelangelo's Birthday" (episode: tt0767582); Ep 3.40 "The Gang's All Here" (episode: tt0767620); Ep 4.33 "Slash: The Evil Turtle from Dimension X" (episode: tt0767603); Ep 4.35 "Were-Rats from Channel 6" (episode: tt0767639); Ep 4.40 "Rebel Without a Fin" (episode: tt0767595); Ep 4.42 "Michelangelo Meets Bugman" (episode: tt0767580); Ep 4.44 "What's Michelangelo Good For?" (episode: tt0719069); Ep 4.51 "Big Bug Blunder" (episode: tt0767551); Ep 5.2 "Michaelangelo Meets Mondo Gecko" (episode: tt0782617); Ep 5.3 "Enter: Mutagen Man" (episode: tt0782612); Ep 5.5 "Muckman Messes Up" (episode: tt0782619); Ep 5.6 "Michaelangelo Meets Bugman Again" (episode: tt0782616); Ep 5.7 "Napoleon Bonafrog: Colossus of the Swamps" (episode: tt0782621); Ep 5.10 "Donatello's Duplicate" (episode: tt0782611); Ep 5.11 "The Ice Creature Cometh" (episode: tt0782625); Ep 5.19 "Planet of the Turtleoids: Part 1" (episode: tt1846335); Ep 6.11 "Donatello Trashes Slash" (episode: tt0823104); Ep 6.13 "Snakes Alive!" (episode: tt0822270); Ep 7.11 "Dirk Savage: Mutant Hunter!" (episode: tt0809810); Ep 7.12 "Invasion of the Krangazoids" (episode: tt0809056); Ep 8.2 "Wrath of the Rat King" (episode: tt0823118); H.A.V.O.C. (arc: tt0822266, tt0823106, tt0823105); Ep 8.8 "Turtle Trek" (episode: tt0823117); The unstable mutations (arc: tt0888403, tt0888399, tt0888404, tt0888401, tt0888402, tt0888398, tt0793275, tt0719066, tt0719067, tt0719062, tt0793276)

**Procedure, for each work in turn:**
1. Read the dossier (and enrichment notes) once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("facts-b18-c1") and `central_conflict` (sheet §2); in a work coded in units, each unit's `central_conflict` too. Never change these sentences afterwards.
2. Code the work in full, following the sheet's order of work (§1). When the story ends, destroys or abandons a genetic project, its laboratory, samples or records, code that as its own `halt` action (sheet §5.1, A7): it is easily left out. You may leave out any slot at its default (format, "Defaults"); write every slot whose value is a choice.
3. Run `uv run code/validate_coding.py facts runs/codification/batch5/main/facts/facts-b18-c1 --fill`. It writes the defaults you left out and reports errors; fix every error and run it again until it reports none. Read its warnings: change what is wrong, leave what is right.
4. Note the minutes the work took.

**Write**, in `runs/codification/batch5/main/facts/facts-b18-c1/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) the most important places where the sheet did not decide, ranked; (d) units of series too thin to code (label and why); (e) minutes per work.

Helper files only in `runs/codification/batch5/main/facts/facts-b18-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, actions per work, the validator's final result, and the three hardest calls.
