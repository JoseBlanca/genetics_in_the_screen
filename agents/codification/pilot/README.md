# Pilot (prepared 2026-12-10; not yet launched)

20 works (`format.md`, "The 20 works"), three layers, compared.

| Step | Who | Reads | Writes |
|---|---|---|---|
| 1. `central_conflict`, facts, judgements | A1, A2, B1, B2 (two independent coders per work; 10 works per agent) | `rulings.md`, `1_foundations`, `2_facts`, `3_judgements`, `format.md`; never the tensions or prototypes | `<agent>/<id>.judgements.json` (sentence first), `<agent>/<id>.facts.json`, `<agent>/feedback.md` |
| 2. Tension analysis, direct | T1, T2, tension analysts (each analyses all 20, from the dossiers) | `tension_sheet.md`, `tension_format.md`; never the codings | `<analyst>/<id>.tensions.json`, `<analyst>/feedback.md` |
| 3. Tension analysis, computed | `compute_tensions.py`, rules frozen before launch (`tension_rules.md`) | the codings of step 1 | `computed/<agent>/<id>.computed.json`, `computed/summary.csv` |
| 4. Comparison | main session | all | `results.md`: agreement between coders per slot (Krippendorff's α); analyst against analyst, computed against direct (precision and recall per tension, mode, answer); `central_conflict` sentences mapped to tensions; tensions nobody listed; the coders' and analysts' feedback. Then the curator's review |

Prompts: `prompts/coder.md`, `prompts/tension_analyst.md`. Steps 1 and 2 run in parallel (six agents).

Roles: **coders** record facts from the dossier; **analysts** belong to the analysis pipeline and
interpret: the judgement analysis, the tension analysts, and the rules of `compute_tensions.py`.
There is no gold set (curator, 2026-12-10): the analysts must be free to find what the curator has
not thought of; the curator judges the results.

Blindness: the coders never see the tensions or the analysts' work; the tension analysts never see the
codings; neither sees `data/titles/` or the other agents' folders; nobody reads `source_data/`.
