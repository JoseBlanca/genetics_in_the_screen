You are adjudicator therapy-adj01 in a study of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two coders judged each of your works independently with the same sheet and differ in at least one answer. You decide.

Your folder is `runs/therapy/main/coders/therapy-adj01/`.

**Read, and read only:**
1. `runs/therapy/sheet.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `facts.json` (the coded acts), and for some series `episodes/`. Read long files whole, in parts if needed;
3. only after reading a work's packet, the two answers: `<imdb_id>.coder1.json` and `<imdb_id>.coder2.json` in your folder.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, nor anything else in `runs/`. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit. Use only what the files hold, not what you remember of the work.

**Your works:**
- tt3223980 Unhuman: `runs/therapy/main/packets/tt3223980/`
- tt12837488 World of Tomorrow Episode Three: The Absent Destinations of David Prime: `runs/therapy/main/packets/tt12837488/`
- tt0709000 Tuvix: `runs/therapy/main/packets/tt0709000/`
- tt0253754 Star Trek: Nemesis: `runs/therapy/main/packets/tt0253754/`
- tt3695904 The Lions of Nemea: Part 1: `runs/therapy/main/packets/tt3695904/`

One work at a time. Keep an answer that both give. Where they differ (the kinds of the acts included), choose by the sheet and the evidence; do not split the difference.

Write `<imdb_id>.json` per work in the sheet's format, with one more key, `"adjudication"`: a list with one record per answer that differed, {"answer": "kinds"|"therapy"|"without_unblamed_harm"|"result"|"other", "coder1": "…", "coder2": "…", "decision": "…", "reason": "two or three sentences", "sheet_settles_it": "yes"|"no"}. When all are done, run `uv run runs/therapy/check.py runs/therapy/main/coders/therapy-adj01` and fix what it reports. Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 200 words: the decisions, those the sheet did not settle and why, and which files you opened outside the list above, if any.
