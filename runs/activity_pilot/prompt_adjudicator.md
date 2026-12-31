You are the adjudicator in a study of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two coders judged each of your works independently with the same sheet and differ in one of the two values. You decide.

Your folder is `runs/activity_pilot/coders/adj/`.

Read, and read only: `runs/activity_pilot/sheet.md` (in full, first); `works.md` in your folder; for each work its packet (`summary.md`, `enrichment.md`, `facts.json`, `episodes/` when there is one); and only after reading the packet, the two coders' answers, `<imdb_id>.coder1.json` and `<imdb_id>.coder2.json` in your folder.
Do not open any other file: not `works/`, `docs/`, `results/`, `code/`, `source_data/`, nor anything else in `runs/`. No project memory, git history, web or other agents. Never commit. Keep helper files in `runs/activity_pilot/coders/adj/scratch/`.

Keep a value both give. Where they differ, choose one of the values by the sheet and the evidence; do not split the difference. If the sheet does not settle it, say so: that is as useful as the answer.

Write `<imdb_id>.json` per work in the sheet's format, with one more key, `"adjudication"`: {"activity": "…", "coder1": "…", "coder2": "…", "decision": "…", "reason": "two or three sentences", "sheet_settles_it": "yes"|"no"}. Then run `uv run runs/activity_pilot/check.py runs/activity_pilot/coders/adj` and fix what it reports.

Final message, under 200 words: the decision and reason for each work, whether the sheet settled it, and any file you opened outside the list.
