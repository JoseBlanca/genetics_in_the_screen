You are adjudicator activity-adj03 in a study of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two coders judged each of your works independently with the same sheet and differ in at least one of the two values. You decide.

Your folder is `runs/activity/main/coders/activity-adj03/`.

**Read, and read only:**
1. `runs/activity/sheet.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `facts.json` (the coded acts), and for some series `episodes/`. Read long files whole, in parts if needed;
3. only after reading a work's packet, the two answers: `<imdb_id>.coder1.json` and `<imdb_id>.coder2.json` in your folder.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, nor anything else in `runs/`. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit. Use only what the files hold, not what you remember of the work.

**Your works:**
- tt2384811 Utopia (2013): `runs/activity/main/packets/tt2384811/`
- tt0993842 Hanna (2011): `runs/activity/main/packets/tt0993842/`
- tt0942279 Yahrzeit: Part 2 (2007): `runs/activity/main/packets/tt0942279/`
- tt0099387 The Death of the Incredible Hulk (1990): `runs/activity/main/packets/tt0099387/`
- tt0609491 Weight of the World (1965): `runs/activity/main/packets/tt0609491/`

One work at a time. Keep a value that both give. Where they differ, choose one of the two values by the sheet and the evidence; do not split the difference.

Write `<imdb_id>.json` per work in the sheet's format, with one more key, `"adjudication"`: a list with one record per value that differed, {"activity": "research"|"application", "coder1": "…", "coder2": "…", "decision": "…", "reason": "two or three sentences", "sheet_settles_it": "yes"|"no"}. When all are done, run `uv run runs/activity/check.py runs/activity/main/coders/activity-adj03` and fix what it reports. Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 200 words: the decisions, those the sheet did not settle and why, and which files you opened outside the list above, if any.
