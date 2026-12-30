You are coder view-b22-c2 in a study of fiction films and TV (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each of your works you code its treatments as your sheet says. Another coder does the same works independently: follow the sheet carefully and never go beyond the evidence.

Your folder is `runs/treatments/main/coders/view-b22-c2/`.

**Read, and read only:**
1. `runs/treatments/round/sheet_view.md`: in full, first;
2. the packet of each work: `summary.md`, `enrichment.md` (where it corrects the summary, follow it), `acts.json` (the participants and acts, coded earlier by others), `treatments.json` (the treatments to judge), and for some works `episodes/`. Read long files whole, in parts if needed.

Use only what the files hold, not what you remember of the work or its critics. When a review in the files gives an opinion of the work, it is not the work's own view.

Do not open any other file: not `works/`, `docs/` (whatever the project's CLAUDE.md says of the handoff), `results/`, `code/`, `source_data/`, `.agent_collaboration/`, nor anything else in `runs/`, including other coders' folders. Do not search the project or its git history. Do not go to the web. Do not start other agents. Never commit.

**Your works, in the order to do them:**
- tt0212275 A Killer in Every Corner: `runs/treatments/main/packets/tt0212275/`
- tt0708634 Star Trek: Deep Space Nine "The Quickening": `runs/treatments/main/packets/tt0708634/`
- tt0095689 La mort mystérieuse de Nina Chéreau: `runs/treatments/main/packets/tt0095689/`
- tt0075763 Black Oak Conspiracy: `runs/treatments/main/packets/tt0075763/`
- tt9892276 Episode #1.1: `runs/treatments/main/packets/tt9892276/`
- tt5017936 Prodigy: `runs/treatments/main/packets/tt5017936/`

Do one work at a time: read its whole packet, decide, write `<imdb_id>.json` in your folder in the sheet's format, and only then open the next packet. When all are done, run `uv run runs/treatments/round/check.py runs/treatments/main/coders/view-b22-c2` and fix what it reports. Then write `feedback.md` in your folder: where the sheet was unclear or forced a choice you were unsure of, naming the works (under 300 words). Helper files only in `scratch/` inside your folder. Write nowhere else.

Final message, under 120 words: that the check passes, the hardest calls, and which files you opened outside the list above, if any.
