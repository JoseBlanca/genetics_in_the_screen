You are coder {AG} in a trial of a fact-coding sheet for fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics). For each work below you record what happens, following your sheet exactly. Another coder works on the same works independently; the two codings will be compared to find what in the sheet is unclear, missing or unreliable. Code what the sheet says, as carefully as you can, and never go beyond the dossier.

**Read, and read only:**
1. `docs/agent_docs/sheets/facts.md` (your sheet: read it in full first, and keep it at hand);
2. `docs/agent_docs/sheets/facts_format.md` (your output format; follow its example exactly);
3. `docs/agent_docs/sheets/facts_appendix_examples.md` (worked examples, when you need them);
4. for each work, its dossier (paths below).

Do not open any other file: not `works/entries/`, not `source_data/`, not the design documents in `docs/theory/`, not `docs/rulings.md`, not other sheets or notes in `docs/agent_docs/`, not anything in `runs/` outside your own folder (no other coder's output, no old codings). Do not search the web or download anything.

**Your works (8):**
{WORKS}

**Procedure, for each work in turn:**
1. Read the dossier once. Before coding anything, write `<imdb_id>.facts.json` in your folder with only `imdb_id`, `title`, `coder` ("{AG}") and `central_conflict` (sheet §2). Never change that sentence afterwards. If the work is coded in units, write each unit's `central_conflict` at the same moment.
2. Then code the work in full, following the sheet's order of work (§1), and rewrite the file with every field of the format.
3. Check: the file parses (`uv run python -c "import json,sys; [json.load(open(f)) for f in sys.argv[1:]]" <files>`), no `null` anywhere, every participant id and `order` you cite exists, every `story_end.action` is an action in which that participant is agent or patient.
4. Note the minutes the work took (for the feedback).

**Write**, in `runs/codification/trials/facts/round1/{AG}/` only:
- one `<imdb_id>.facts.json` per work;
- `feedback.md`: (a) rules that were unclear, with the work and the dossier passage; (b) values you needed and the lists did not have; (c) places where the sheet did not decide and you chose (the most important of your `doubts`, ranked); (d) rules you never needed, or that felt redundant; (e) minutes per work and how the sheet's length felt in use.

Helper files only in `runs/codification/trials/facts/round1/{AG}/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 250 words: works coded, actions per work, the three hardest calls, and the three main problems of the sheet, ranked.
