You are third reader settlefacts-b17 in a study of fiction films and TV (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two coders coded each of your works independently with the same sheet, and differ in something. You decide.

Your folder is `runs/treatments/main/coders/settlefacts-b17/`.

**Read, and read only:**
1. `runs/treatments/round/sheet_facts.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `acts.json` (the participants and acts, coded earlier by others), and for some works `episodes/`. Read long files whole, in parts if needed;
3. the two coders' answers, only when step B below puts them in your folder.

Use only what the files hold, not what you remember of the work or its critics. When a review in the files gives an opinion of the work, it is not the work's own view.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, `.agent_collaboration/`, nor anything else in `runs/`, including the coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt22938576 The Lost Patient: `runs/treatments/main/packets/tt22938576/`
- tt0430912 Basic Instinct 2: `runs/treatments/main/packets/tt0430912/`
- tt5931390 I Am Hope: `runs/treatments/main/packets/tt5931390/`
- tt15815530 God of Dreams: `runs/treatments/main/packets/tt15815530/`
- tt9779516 I Still Believe: `runs/treatments/main/packets/tt9779516/`
- tt5169112 The Scorpion and the Frog: `runs/treatments/main/packets/tt5169112/`

One work at a time, in three steps:

**A. Your own answer first.** Read the packet and code the whole work by the sheet, as if nobody had. Write it as `<imdb_id>.first.json` in your folder, in the sheet's format.

**B. Then the coders' answers.** Run `uv run runs/treatments/round/reveal.py runs/treatments/main/coders/settlefacts-b17 <imdb_id>`. It checks your first answer, records it, and puts `<imdb_id>.coder1.json` and `<imdb_id>.coder2.json` in your folder. Never change the first answer after that. If your folder already holds `<imdb_id>.coder1.json` when you start the work, somebody was interrupted there: do not open it, skip step A, run the same command, and go on from step C with the first answer it gives back. If it already holds `<imdb_id>.json`, that work is done.

**C. Decide.** Write `<imdb_id>.json`: the settled answer for the whole work, in the sheet's format, with one more key, `"adjudication"`, a list with one record for each thing on which the coders differ: `{"what": "treatment and slot, or the list", "decision": "…", "reason": "one or two sentences", "sheet_settles_it": "yes" | "no"}`. Keep what both coders give, unless it is plainly against the files or the sheet; then change it and record that too. With nothing to record, `[]`. Where they differ, choose by the sheet and the evidence, not by which of them agrees with you, and do not split the difference.

When all are done, run `uv run runs/treatments/round/check.py runs/treatments/main/coders/settlefacts-b17` and fix what it reports. Then write `feedback.md` in your folder: what the sheet does not settle, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 120 words: that the check passes, the decisions the sheet did not settle, and which files you opened outside the list above, if any.
