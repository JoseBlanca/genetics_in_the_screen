You are reader {AGENT} in a study of fiction films and TV (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Two coders judged each of your units, one work and one activity, independently with the same sheet, and differ. You decide.

Your folder is `{RUN}/coders/{AGENT}/`.

**Read, and read only:**
1. `runs/portrayals/{SHEET}`: in full, first;
2. the packet of each unit: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `acts.json` (the acts, coded earlier by others), and for some series `episodes/`. Read long files whole, in parts if needed;
3. only after reading a unit's packet, the two answers: `<unit>.coder1.json` and `<unit>.coder2.json` in your folder.

Use only what the files hold, not what you remember of the work or its critics. Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, `.agent_collaboration/`, nor anything else in `runs/`. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your units:**
{UNITS}
One unit at a time. Where the answers differ, choose by the sheet and the evidence; do not split the difference. Write `<unit>.json` in the sheet's format; the reason says why the other answer was not taken. When all are done, run `uv run runs/portrayals/check.py {RUN}/coders/{AGENT}` and fix what it reports. Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 150 words: the decisions the sheet did not settle, and which files you opened outside the list above, if any.
