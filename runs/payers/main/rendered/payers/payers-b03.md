You are coder payers-b03 in a study of fiction films and TV (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you answer the questions of your sheet about its treatments. Follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/payers/main/coders/payers-b03/`.

**Read, and read only:**
1. `runs/payers/sheet.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `facts.json` (the story's participants and acts, coded earlier by others), `treatment_acts.json` (the orders, in `facts.json`, of the acts to ask about), and for some works `episodes/`. Read long files whole, in parts if needed.

Use only what the files hold, not what you remember of the work or its critics. When a review in the files gives an opinion of the work, it is not the work's own view.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, `.agent_collaboration/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt5981944 The Invisible Boy: Second Generation (2018): `runs/payers/main/packets/tt5981944/`
- tt0120611 Blade (1998): `runs/payers/main/packets/tt0120611/`
- tt1307824 V (2009): `runs/payers/main/packets/tt1307824/`
- tt11125620 The Addams Family 2 (2021): `runs/payers/main/packets/tt11125620/`
- tt2000353 Attack of Mark's Clone (2011): `runs/payers/main/packets/tt2000353/`
- tt0723375 The Tick vs. Dot and Neil's Wedding (1996): `runs/payers/main/packets/tt0723375/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/payers/check.py runs/payers/main/coders/payers-b03` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 120 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
