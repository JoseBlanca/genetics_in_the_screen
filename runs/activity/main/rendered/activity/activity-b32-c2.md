You are coder activity-b32-c2 in a study of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you make two separate judgements, as your sheet says. Another coder does the same works independently: follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/activity/main/coders/activity-b32-c2/`.

**Read, and read only:**
1. `runs/activity/sheet.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `facts.json` (the coded acts), and for some series `episodes/`. Read long files whole, in parts if needed.

The facts have slots such as `experimental` and `purpose`: they are evidence of what was done and why, not a rule for which activity an act belongs to; the sheet decides that. Use only what the files hold, not what you remember of the work or its critics.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt0140751 Mr. Murder (1998): `runs/activity/main/packets/tt0140751/`
- tt14169960 All of Us Are Dead (2022): `runs/activity/main/packets/tt14169960/`
- tt11839578 8 (2020): `runs/activity/main/packets/tt11839578/`
- tt4343108 Blood (2015): `runs/activity/main/packets/tt4343108/`
- tt0948470 The Amazing Spider-Man (2012): `runs/activity/main/packets/tt0948470/`
- tt0260320 Repli-Kate (2002): `runs/activity/main/packets/tt0260320/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/activity/check.py runs/activity/main/coders/activity-b32-c2` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 150 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
