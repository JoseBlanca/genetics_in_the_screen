You are third reader settleview-b02 in a study of fiction films and TV (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two coders coded each of your works independently with the same sheet, and differ in something. You decide.

Your folder is `runs/treatments/main/coders/settleview-b02/`.

**Read, and read only:**
1. `runs/treatments/round/sheet_view.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `acts.json` (the participants and acts, coded earlier by others), `treatments.json` (the treatments to judge), and for some works `episodes/`. Read long files whole, in parts if needed;
3. the two coders' answers, only when step B below puts them in your folder.

Use only what the files hold, not what you remember of the work or its critics. When a review in the files gives an opinion of the work, it is not the work's own view.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, `.agent_collaboration/`, nor anything else in `runs/`, including the coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt0928177 One Out of Two: `runs/treatments/main/packets/tt0928177/`
- tt0095689 La mort mystérieuse de Nina Chéreau: `runs/treatments/main/packets/tt0095689/`
- tt6659936 Every Time I Die: `runs/treatments/main/packets/tt6659936/`
- tt0326036 Who Killed Bambi?: `runs/treatments/main/packets/tt0326036/`
- tt9249086 The Truth Will Set You Free (And Other Lies): `runs/treatments/main/packets/tt9249086/`
- tt0091553 You'll Die at Midnight: `runs/treatments/main/packets/tt0091553/`

One work at a time, in three steps:

**A. Your own answer first.** Read the packet and code the whole work by the sheet, as if nobody had. Write it as `<imdb_id>.first.json` in your folder, in the sheet's format.

**B. Then the coders' answers.** Run `uv run runs/treatments/round/reveal.py runs/treatments/main/coders/settleview-b02 <imdb_id>`. It checks your first answer, records it, and puts `<imdb_id>.coder1.json` and `<imdb_id>.coder2.json` in your folder. Never change the first answer after that. If your folder already holds `<imdb_id>.coder1.json` when you start the work, somebody was interrupted there: do not open it, skip step A, run the same command, and go on from step C with the first answer it gives back. If it already holds `<imdb_id>.json`, that work is done.

**C. Decide.** Write `<imdb_id>.json`: the settled answer for the whole work, in the sheet's format, with one more key, `"adjudication"`, a list with one record for each thing on which the coders differ: `{"what": "treatment and slot, or the list", "decision": "…", "reason": "one or two sentences", "sheet_settles_it": "yes" | "no"}`. Keep what both coders give, unless it is plainly against the files or the sheet; then change it and record that too. With nothing to record, `[]`. Where they differ, choose by the sheet and the evidence, not by which of them agrees with you, and do not split the difference.

When all are done, run `uv run runs/treatments/round/check.py runs/treatments/main/coders/settleview-b02` and fix what it reports. Then write `feedback.md` in your folder: what the sheet does not settle, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 120 words: that the check passes, the decisions the sheet did not settle, and which files you opened outside the list above, if any.
