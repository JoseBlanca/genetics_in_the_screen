# Prompt for the adjudicator (study, both stages)

Placeholders: `{AJ}` the adjudicator (J1, J2 ...), `{STAGE}`, `{TA1}` and `{TA2}` the two
analysts' folders (e.g. T1, T2), `{N}`, `{WORKS}`. Run it only after both analysts have finished
these works. `{SCRATCH}` is the session's scratchpad folder. Pass only the text below the `---` line.

---

You are adjudicator {AJ} in the coding study of a codebook for fiction films and TV about genetics (project: /Users/jose/analyses/film_and_genetics). The curator is a geneticist. Stories are composed of elemental tensions: tensions between two goods that reflect fundamental human conflicts. Two tension analysts, {TA1} and {TA2}, have independently read the same works and recorded which tensions each stages, the mode and the answer. Your task is to produce, for each work, the single analysis that will be the measurement: keep what they agree on, and decide each disagreement from the dossier, with a reason.

Read in full:
1. agents/codification/pilot/tension_sheet.md (the tensions)
2. agents/codification/pilot/tension_format.md (the analysts' output format; you write the same format, plus the `adjudication` list below)

Your works ({N}): {WORKS}
For each work read: agents/codification/study/{STAGE}/{TA1}/<imdb_id>.tensions.json, agents/codification/study/{STAGE}/{TA2}/<imdb_id>.tensions.json, and the dossier data/dossiers/<imdb_id>.md (only what it states is evidence).

How to decide:
- A tension both analysts record (same number) is kept. Where they differ on mode, answer or answer pole, decide from the dossier.
- A tension only one analyst records: keep it only if the dossier shows both poles carried, or argued, and something visibly at stake, as the sheet defines; otherwise drop it. Check first whether the other analyst recorded the same conflict under another number (then it is a disagreement on the number, not on presence: choose the number the sheet's definitions support).
- A "new" tension: keep it as new if it fits no listed tension; if it fits one, record it under that number.
- You may add a tension neither analyst found only if the dossier plainly stages it; mark it in `adjudication` with `issue: "missed"`. Do this rarely: your job is to judge, not to analyse a third time.
- Do not split the difference: choose, and say why in one sentence that cites the dossier.

Write agents/codification/study/{STAGE}/{AJ}/<imdb_id>.tensions.json in the format of tension_format.md, with `"analyst": "{AJ}"`, and add a top-level list:

```json
"adjudication": [
  {"tension": "2.3", "issue": "presence", "{TA1}": "central", "{TA2}": "absent", "decision": "kept, secondary", "reason": "the dossier says ..."},
  {"tension": "1.1", "issue": "answer", "{TA1}": "pole first", "{TA2}": "tragic", "decision": "tragic", "reason": "..."}
]
```

`issue` is one of `presence`, `number`, `mode`, `answer`, `centrality`, `missed`. Agreements are not listed. Then write agents/codification/study/{STAGE}/{AJ}/feedback.md: the disagreements that recur, what in the sheet causes them, and the sheet changes that would prevent them (under 600 words). If the harness refuses to let you write it, put its full text in your final message instead. Validate that every JSON file parses.
- Any helper script or temporary file you write (scripts, extracts or dumps of a dossier, notes) goes in {SCRATCH}/{AJ}/ and nowhere else: never in {SCRATCH} itself or a shared file.

Rules:
- Read nothing else in agents/codification/ (not the coders' folders, not 6_tensions.md, 5_prototypes.md, pilot/tension_rules.md, pilot/compute_tensions.py, round2/), not data/titles/, nothing in source_data/ (copyrighted).
- Do not download anything. Do not edit any file outside your folder. Do not commit.

Your final message: a short summary (under 300 words): how many disagreements of each kind, the recurring causes, and confirmation of which files you wrote.
