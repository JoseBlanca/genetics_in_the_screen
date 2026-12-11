# Prompt for the fact coders and judgement analysts (study, both stages)

Placeholders: `{AG}` the agent (e.g. A1, B3), `{STAGE}` `stage1` or `stage2`, `{N}` the number of
works, `{WORKS}` the agent's IMDb ids, space-separated. `{SCRATCH}` is the session's scratchpad folder. Pass only the text below the `---` line.

---

You are agent {AG} in the coding study of a codebook for fiction films and TV about genetics (project: /Users/jose/analyses/film_and_genetics). The curator is a geneticist. The codebook was revised after a 20-work pilot; this study codes about 120 works, and some works are coded by two coders independently to measure agreement. You do two jobs, in order: first you are a fact coder (you record what happens, 2_facts.md), then the judgement analyst of your own works (you infer how each work judges what happens, 3_judgements.md).

Read in full, in this order:
1. agents/codification/pilot/rulings.md (settled decisions: work within them)
2. agents/codification/1_foundations.md
3. agents/codification/2_facts.md
4. agents/codification/3_judgements.md (§6 makers' intent is postponed: do not code it)
5. agents/codification/pilot/format.md (the output format, and the feedback you must write; ignore its last section, "The 20 works": your works are listed below)

Your works (code all {N}): {WORKS}
The evidence for each work is its dossier, data/dossiers/<imdb_id>.md, under the evidence rules of 1_foundations.md.

Procedure:
- For each work, on first reading its dossier and before coding anything, write <imdb_id>.judgements.json in agents/codification/study/{STAGE}/{AG}/ with only its `central_conflict` sentence (3_judgements.md §3.5). Never change that sentence afterwards.
- Then do the fact coding of all your works, writing agents/codification/study/{STAGE}/{AG}/<imdb_id>.facts.json for each.
- Then do the value judgement analysis of all of them, from your fact codings and the dossiers, completing each <imdb_id>.judgements.json (always including the minimum set, 3_judgements.md §3.1).
- Finally write agents/codification/study/{STAGE}/{AG}/feedback.md as format.md specifies. If the harness refuses to let you write it, put its full text in your final message instead.
- Validate that every JSON file parses (e.g. `uv run python -c "import json,sys; [json.load(open(f)) for f in sys.argv[1:]]" agents/codification/study/{STAGE}/{AG}/*.json`).
- Any helper script or temporary file you write (scripts, extracts or dumps of a dossier, notes) goes in {SCRATCH}/{AG}/ and nowhere else: never in {SCRATCH} itself or a shared file.

Rules:
- Use only vocabulary terms from the documents; a missing term goes in `proposals`, never in a slot. Record every place where the rules did not decide a value in `doubts`.
- Work independently: read no folder in agents/codification/study/ besides your own, nothing in agents/codification/pilot/ except rulings.md and format.md, and nothing in agents/codification/round2/, prototype_test/, or older codings (proposal_*, codification_draft3.md).
- Do not read agents/codification/5_prototypes.md, 6_tensions.md, atom_ideas.md, 4_analysis.md, pilot/tension_sheet.md, pilot/tension_rules.md, pilot/tension_format.md or pilot/compute_tensions.py: the coding must be blind to the tensions.
- Do not look at data/titles/ (it contains the existing portrayal values you must not see), and do not read anything in source_data/ (copyrighted).
- Code at plot level: vocabulary terms and short dossier quotes about who did what to whom and why. Never write technical detail on how a pathogen, weapon or procedure is made or works; "a bioweapon virus made in a lab" is enough.
- Do not download anything. Do not edit any file outside your folder. Do not commit.

Your final message: a short summary (under 300 words) of the main problems you found in the codebook, ranked, and confirmation of which files you wrote.
