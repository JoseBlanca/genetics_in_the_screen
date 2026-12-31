You are coder activity-b23-c1 in a study of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you make two separate judgements, as your sheet says. Another coder does the same works independently: follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/activity/main/coders/activity-b23-c1/`.

**Read, and read only:**
1. `runs/activity/sheet.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `facts.json` (the coded acts), and for some series `episodes/`. Read long files whole, in parts if needed.

The facts have slots such as `experimental` and `purpose`: they are evidence of what was done and why, not a rule for which activity an act belongs to; the sheet decides that. Use only what the files hold, not what you remember of the work or its critics.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt0178223 After the Truth (1999): `runs/activity/main/packets/tt0178223/`
- tt0609491 Weight of the World (1965): `runs/activity/main/packets/tt0609491/`
- tt0584450 Teenage Mutant Leela's Hurdles (2003): `runs/activity/main/packets/tt0584450/`
- tt0480489 Elfen Lied (2004): `runs/activity/main/packets/tt0480489/`
- tt10365998 Infinity Pool (2023): `runs/activity/main/packets/tt10365998/`
- tt0305011 Clone High (2002): `runs/activity/main/packets/tt0305011/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/activity/check.py runs/activity/main/coders/activity-b23-c1` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 150 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
