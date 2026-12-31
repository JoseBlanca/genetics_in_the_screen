You are coder split-b08-c1 in a study of fiction films and TV (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you sort its psychiatric acts and judge how the work portrays each kind, as your sheet says. Another coder does the same works independently: follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/psychiatry_split/main/coders/split-b08-c1/`.

**Read, and read only:**
1. `runs/psychiatry_split/sheet.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `acts.json` (the acts, coded earlier by others), and for some works `episodes/`. Read long files whole, in parts if needed.

The acts have slots such as `purpose`, `experimental` and `consent`: they are evidence, not a rule for the kind of an act; the sheet decides that. Use only what the files hold, not what you remember of the work or its critics. When a review in the files gives an opinion of the work, it is not the work's own view.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, `.agent_collaboration/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt5580252 The Mad Whale (2017): `runs/psychiatry_split/main/packets/tt5580252/`
- tt0112883 Don Juan DeMarco (1994): `runs/psychiatry_split/main/packets/tt0112883/`
- tt9249086 The Truth Will Set You Free (And Other Lies) (2019): `runs/psychiatry_split/main/packets/tt9249086/`
- tt0067256 The Case Is Closed, Forget It (1971): `runs/psychiatry_split/main/packets/tt0067256/`
- tt0335163 Hunger Point (2003): `runs/psychiatry_split/main/packets/tt0335163/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/psychiatry_split/check.py runs/psychiatry_split/main/coders/split-b08-c1` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 120 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
