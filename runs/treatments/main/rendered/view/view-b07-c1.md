You are coder view-b07-c1 in a study of fiction films and TV (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you code its treatments as your sheet says. Another coder does the same works independently: follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/treatments/main/coders/view-b07-c1/`.

**Read, and read only:**
1. `runs/treatments/round/sheet_view.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `acts.json` (the participants and acts, coded earlier by others), `treatments.json` (the treatments to judge), and for some works `episodes/`. Read long files whole, in parts if needed.

Use only what the files hold, not what you remember of the work or its critics. When a review in the files gives an opinion of the work, it is not the work's own view.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, `.agent_collaboration/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt0105811 Whispers in the Dark: `runs/treatments/main/packets/tt0105811/`
- tt13863358 Intervention: `runs/treatments/main/packets/tt13863358/`
- tt7323718 Nawab: `runs/treatments/main/packets/tt7323718/`
- tt10935378 Chapter Six: Hieracium Snowdoniense: `runs/treatments/main/packets/tt10935378/`
- tt9108686 Fire Pink: `runs/treatments/main/packets/tt9108686/`
- tt12837488 World of Tomorrow Episode Three: The Absent Destinations of David Prime: `runs/treatments/main/packets/tt12837488/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/treatments/round/check.py runs/treatments/main/coders/view-b07-c1` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 120 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
