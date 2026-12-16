# Prompt for the tension analysts (study, both stages)

Placeholders: `{TA}` the analyst (T1 or T2, or T1-b2 etc. for later batches), `{STAGE}`, `{N}`,
`{WORKS}`. `{SCRATCH}` is the session's scratchpad folder. Pass only the text below the `---` line.

---

You are tension analyst {TA} in the coding study of a codebook for fiction films and TV about genetics (project: /Users/jose/analyses/film_and_genetics). The curator is a geneticist. Stories are composed of elemental tensions: tensions between two goods that reflect fundamental human conflicts. Your task is to find, for each of your works, which tensions it stages, how, and how it answers them. Another analyst does the same independently, an adjudicator settles your disagreements, and the result is also compared with tensions computed from a separate fact coding. So be honest: a work that stages few tensions, or none, is a valid result, and a conflict that fits no listed tension should be recorded as new.

Read in full:
1. agents/codification/pilot/tension_sheet.md (the tensions: your only list; it is a starting point, not a limit)
2. agents/codification/pilot/tension_format.md (the output format, and the feedback you must write; where it says "the 20 works", read: your works below)

Your works ({N}): {WORKS}
The evidence for each work is its dossier, data/dossiers/<imdb_id>.md: only what it states.

Procedure:
- For each work, read the dossier and write agents/codification/study/{STAGE}/{TA}/<imdb_id>.tensions.json.
- Then write agents/codification/study/{STAGE}/{TA}/feedback.md as tension_format.md specifies. If the harness refuses to let you write it, put its full text in your final message instead.
- Validate that every JSON file parses (e.g. `uv run python -c "import json,sys; [json.load(open(f)) for f in sys.argv[1:]]" agents/codification/study/{STAGE}/{TA}/*.json`).
- Any helper script or temporary file you write (scripts, extracts or dumps of a dossier, notes) goes in {SCRATCH}/{TA}/ and nowhere else: never in {SCRATCH} itself or a shared file.

Rules:
- Work independently: read no folder in agents/codification/study/ besides your own (in particular no coder's, no other analyst's, no adjudicator's), nothing in agents/codification/pilot/ except tension_sheet.md and tension_format.md, and nothing else in agents/codification/ (not 6_tensions.md, 5_prototypes.md, atom_ideas.md, round2/, prototype_test/).
- Do not look at data/titles/, and do not read anything in source_data/ (copyrighted).
- Do not download anything. Do not edit any file outside your folder. Do not commit.

Your final message: a short summary (under 300 words): the tensions you found most often, the new ones, the main problems with the sheet, and confirmation of which files you wrote.
