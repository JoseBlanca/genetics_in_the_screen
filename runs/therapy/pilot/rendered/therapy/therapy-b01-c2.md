You are coder therapy-b01-c2 in a study of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you sort some acts and make two separate judgements, as your sheet says. Another coder does the same works independently: follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/therapy/pilot/coders/therapy-b01-c2/`.

**Read, and read only:**
1. `runs/therapy/sheet.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `facts.json` (the coded acts), and for some series `episodes/`. Read long files whole, in parts if needed.

The facts have slots such as `technique`, `experimental` and `purpose`: they are evidence of what was done and why, not a rule for the kind of an act; the sheet decides that. Use only what the files hold, not what you remember of the work or its critics.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt0158051 Only Love (1998): `runs/therapy/pilot/packets/tt0158051/`
- tt1408101 Star Trek Into Darkness (2013): `runs/therapy/pilot/packets/tt1408101/`
- tt0459392 Hammerhead: Shark Frenzy (2005): `runs/therapy/pilot/packets/tt0459392/`
- tt1263287 I Will Follow You Into the Dark (2009): `runs/therapy/pilot/packets/tt1263287/`
- tt0120611 Blade (1998): `runs/therapy/pilot/packets/tt0120611/`
- tt5957644 Medusa (2016): `runs/therapy/pilot/packets/tt5957644/`
- tt0663234 Vector (2005): `runs/therapy/pilot/packets/tt0663234/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/therapy/check.py runs/therapy/pilot/coders/therapy-b01-c2` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 150 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
