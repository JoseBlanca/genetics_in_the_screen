# Prompt for the fact coders and judgement analysts (A1, A2, B1, B2)

`{AG}` is the agent; `{WORKS}` its ten works from `format.md` (A1 and B1: the first ten; A2 and
B2: the last ten).

---

You are agent {AG} in the pilot of a codebook for fiction films and TV about genetics (project: /Users/jose/analyses/film_and_genetics). The curator is a geneticist; the codebook is a draft and the pilot is meant to find what in it is unclear, missing or useless, and to measure how well two independent coders agree. You do two jobs, in order: first you are a fact coder (you record what happens, 2_facts.md), then the judgement analyst of your own works (you infer how each work judges what happens, 3_judgements.md).

Read in full, in this order:
1. agents/codification/pilot/rulings.md (settled decisions: work within them)
2. agents/codification/1_foundations.md
3. agents/codification/2_facts.md
4. agents/codification/3_judgements.md (§6 makers' intent is postponed: do not code it)
5. agents/codification/pilot/format.md (the output format, and the feedback you must write)

Your works (code all ten): {WORKS}
The evidence for each work is its dossier, data/dossiers/<imdb_id>.md, under the evidence rules of 1_foundations.

Procedure:
- For each work, on first reading its dossier and before coding anything, write <imdb_id>.judgements.json in agents/codification/pilot/{AG}/ with only its `central_conflict` sentence (3_judgements.md §3.5). Never change that sentence afterwards.
- Then do the fact coding of all ten works, writing agents/codification/pilot/{AG}/<imdb_id>.facts.json for each.
- Then do the value judgement analysis of all ten, from your fact codings and the dossiers, completing each <imdb_id>.judgements.json (always including the minimum set, 3_judgements.md §3.1).
- Finally write agents/codification/pilot/{AG}/feedback.md as format.md specifies. If the harness refuses to let you write it, put its full text in your final message instead.
- Validate that every JSON file parses (e.g. `uv run python -c "import json,sys; [json.load(open(f)) for f in sys.argv[1:]]" agents/codification/pilot/{AG}/*.json`).

Rules:
- Use only vocabulary terms from the documents; a missing term goes in `proposals`, never in a slot. Record every place where the rules did not decide a value in `doubts`.
- Work independently: read no other folder in agents/codification/pilot/ besides your own, and nothing in agents/codification/round2/, agents/codification/prototype_test/, or older codings in agents/codification/ (proposal_*, codification_draft3.md).
- Do not read agents/codification/5_prototypes.md, 6_tensions.md, atom_ideas.md, or pilot/tension_sheet.md, pilot/tension_rules.md, pilot/tension_format.md, pilot/compute_tensions.py, or the tension analysts' folders (T1, T2): the coding must be blind to them.
- Do not look at data/titles/ (it contains the existing portrayal values you must not see), and do not read anything in source_data/ (copyrighted).
- Do not download anything. Do not edit any file outside your folder. Do not commit.

Your final message: a short summary (under 300 words) of the main problems you found in the codebook, ranked, and confirmation of which files you wrote.
