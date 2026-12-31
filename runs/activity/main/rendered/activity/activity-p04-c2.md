You are coder activity-p04-c2 in a study of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you make two separate judgements, as your sheet says. Another coder does the same works independently: follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/activity/main/coders/activity-p04-c2/`.

**Read, and read only:**
1. `runs/activity/sheet.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `facts.json` (the coded acts), and for some series `episodes/`. Read long files whole, in parts if needed.

The facts have slots such as `experimental` and `purpose`: they are evidence of what was done and why, not a rule for which activity an act belongs to; the sheet decides that. Use only what the files hold, not what you remember of the work or its critics.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt0519112 The DNA Story (1979): `runs/activity/main/packets/tt0519112/`
- tt22881862 Survival of the Fittest (2022): `runs/activity/main/packets/tt22881862/`
- tt0095525 Light Years (1987): `runs/activity/main/packets/tt0095525/`
- tt18413900 Mutant Ghost Wargirl (2022): `runs/activity/main/packets/tt18413900/`
- tt3314228 The Lottery (2014): `runs/activity/main/packets/tt3314228/`
- tt12637626 Konga TNT (2020): `runs/activity/main/packets/tt12637626/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/activity/check.py runs/activity/main/coders/activity-p04-c2` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 150 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
