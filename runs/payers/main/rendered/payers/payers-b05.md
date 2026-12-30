You are coder payers-b05 in a study of fiction films and TV (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you answer the questions of your sheet about its treatments. Follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/payers/main/coders/payers-b05/`.

**Read, and read only:**
1. `runs/payers/sheet.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `facts.json` (the story's participants and acts, coded earlier by others), `treatment_acts.json` (the orders, in `facts.json`, of the acts to ask about), and for some works `episodes/`. Read long files whole, in parts if needed.

Use only what the files hold, not what you remember of the work or its critics. When a review in the files gives an opinion of the work, it is not the work's own view.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, `.agent_collaboration/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt0812083 The Spider-Woman and the Fly (1979): `runs/payers/main/packets/tt0812083/`
- tt0097368 The Fly II (1989): `runs/payers/main/packets/tt0097368/`
- tt0189973 Lupin the 3rd: Crisis in Tokyo (1998): `runs/payers/main/packets/tt0189973/`
- tt21308888 Paradise (2023): `runs/payers/main/packets/tt21308888/`
- tt18413900 Mutant Ghost Wargirl (2022): `runs/payers/main/packets/tt18413900/`
- tt1185876 Chuck Versus the Ex (2008): `runs/payers/main/packets/tt1185876/`
- tt0427392 The Invasion (2007): `runs/payers/main/packets/tt0427392/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/payers/check.py runs/payers/main/coders/payers-b05` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 120 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
