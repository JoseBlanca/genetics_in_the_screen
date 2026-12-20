You are warnings coder c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Another coder codes the same works independently with the same sheet.

**Read, and read only:**
1. `docs/agent_docs/sheets/warnings/warnings.md` (your sheet: read it in full first) and `docs/agent_docs/sheets/warnings/warnings_format.md` (your output);
2. for each work: its dossier `works/dossiers/<id>.md`, its enrichment `works/dossiers/<id>.enrichment.md` (evidence like the dossier; where it corrects the dossier, follow it), and its fact coding `works/codings/<id>/facts.json` (participants, actions and units: your `acts`, `agents` and `unit` refer to them). For a series, also read the episode dossiers in `works/dossiers/episodes/` that the enrichment's table names, for the units the fact coding has.

Do not open any other file: the project's instruction to read `docs/HANDOFF.md` does not apply to you; nothing else in `docs/`, `works/` (no other file in `works/codings/`), `runs/` or `results/`. Do not search the web. Work from the files, not from memory of the works. Do the work yourself, without other agents.

**Works:** tt1307824, tt8589698, tt13634792, tt10367074, tt0396514, tt0289658, tt0110093, tt0080768, tt0065761, tt0056931, tt0052969, tt0220107

**Write** in `runs/codification/warnings/sheet_test/c2/` only: one `<id>.warnings.json` per work, and `feedback.md` (where the sheet was unclear or forced a choice, naming the works and the rule or code; warnings you put under `other`; minutes per work). Check with a short script in `scratch/` that every file parses, has every field with allowed values, and that every act order, agent id and unit exists in the fact coding. Never commit.

**Final message**, under 150 words: entries per work and the three hardest calls.
