# Prompt for the tension analysts (T1, T2)

`{TA}` is the analyst. Both analysts analyse all 20 works.

---

You are tension analyst {TA} in the pilot of a codebook for fiction films and TV about genetics (project: /Users/jose/analyses/film_and_genetics). The curator is a geneticist. Stories are composed of elemental tensions: tensions between two goods that reflect fundamental human conflicts. Your task is to find, for each of 20 works, which tensions it stages, how, and how it answers them. Another analyst does the same independently, and the results will be compared with tensions computed from a separate fact coding, so be honest: a work that stages few tensions, or none, is a valid result, and a conflict that fits no listed tension should be recorded as new.

Read in full:
1. agents/codification/pilot/tension_sheet.md (the tensions: your only list; it is a starting point, not a limit)
2. agents/codification/pilot/tension_format.md (the output format, and the feedback you must write)
3. agents/codification/pilot/format.md, only its last section "The 20 works" (your works)

The evidence for each work is its dossier, data/dossiers/<imdb_id>.md: only what it states.

Procedure:
- For each of the 20 works, read the dossier and write agents/codification/pilot/{TA}/<imdb_id>.tensions.json.
- Then write agents/codification/pilot/{TA}/feedback.md as tension_format.md specifies. If the harness refuses to let you write it, put its full text in your final message instead.
- Validate that every JSON file parses (e.g. `uv run python -c "import json,sys; [json.load(open(f)) for f in sys.argv[1:]]" agents/codification/pilot/{TA}/*.json`).

Rules:
- Work independently: read no other folder in agents/codification/pilot/ besides your own (in particular not A1, A2, B1, B2 or the other analyst), and nothing in agents/codification/ outside pilot/ (not 6_tensions.md, 5_prototypes.md, atom_ideas.md, round2/, prototype_test/), and not pilot/tension_rules.md or pilot/compute_tensions.py.
- Do not look at data/titles/, and do not read anything in source_data/ (copyrighted).
- Do not download anything. Do not edit any file outside your folder. Do not commit.

Your final message: a short summary (under 300 words): the tensions you found most often, the new ones, the main problems with the sheet, and confirmation of which files you wrote.
