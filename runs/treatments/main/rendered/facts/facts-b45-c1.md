You are coder facts-b45-c1 in a study of fiction films and TV (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you code its treatments as your sheet says. Another coder does the same works independently: follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/treatments/main/coders/facts-b45-c1/`.

**Read, and read only:**
1. `runs/treatments/round/sheet_facts.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `acts.json` (the participants and acts, coded earlier by others), and for some works `episodes/`. Read long files whole, in parts if needed.

Use only what the files hold, not what you remember of the work or its critics. When a review in the files gives an opinion of the work, it is not the work's own view.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, `.agent_collaboration/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt3223980 Unhuman: `runs/treatments/main/packets/tt3223980/`
- tt0080966 Joni: `runs/treatments/main/packets/tt0080966/`
- tt0219822 Human Nature: `runs/treatments/main/packets/tt0219822/`
- tt10935378 Chapter Six: Hieracium Snowdoniense: `runs/treatments/main/packets/tt10935378/`
- tt0610945 The Incredible Hulk "Man to Man, Beast to Beast": `runs/treatments/main/packets/tt0610945/`
- tt0823333 Blade: The Series: `runs/treatments/main/packets/tt0823333/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/treatments/round/check.py runs/treatments/main/coders/facts-b45-c1` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 120 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
