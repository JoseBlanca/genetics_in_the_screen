You are sheet writer B in a study that codes fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics). Another writer, working apart from you, writes an alternative sheet from the same documents; the two sheets will be tested against each other with coders, and improved in rounds. Your task is to write the **judgements sheet** (pass 3): the instructions a coder agent follows to record the judgements of a work, and its output format.

**Read:**
1. `agents/codification/pipeline_spec.md`, in full: §3 says how a sheet is written (decision key first, closed lists with sentinels, tables over prose, contrastive near-miss pairs, the creators' view in about 20 lines, appendices read on demand, traceability `[3 §9.2]` on every rule, core sheet ≤ 250 lines).
2. `agents/codification/3_judgements.md`, in full: Part II is what the sheet compiles; Part I gives the reasons, which stay out of the sheet. Leave out §6 (`central_conflict` moves to the facts pass) and §18 (postponed).
3. `agents/codification/1_foundations.md`: "The creators' view" (cues and five rules), Evidence, Units.
4. `agents/codification/pilot/rulings.md`: the recent sections override older text ("The tension review", "Trial round 1", "Trial round 2", and every ruling on judgements and the derivations, 2026-12-15).
5. The coder's inputs: the dossier, the fact coding (`agents/codification/2_facts.md` describes it; skim the format), and one adjudicated set of conflict entries per work, in the format `agents/codification/trials/judgements/conflicts_input_format.md`. The coder will **not** read the conflicts sheets or `6_tensions_and_violations.md`, so the judgements sheet must carry what the coder needs to read the conflict entries (a compact table of the codes and fields that matter for carry-over), compiled from `agents/codification/tension_review/joint/6_tensions_and_violations.md`.
6. For the shape of a finished sheet, you may look at `agents/codification/sheets/B/conflicts.md` and its format (do not copy its content).

Do not open `data/titles/`, `source_data/`, any trial coding under `agents/codification/trials/`, or anything in the other sheet's folder (`agents/codification/sheets/A/`). Do not search the web.

**Mechanical derivations.** Where `3_judgements.md` defines a value as a fixed derivation from other recorded values (the tiers and threshold of §14.5, `science_valence` and `overall_portrayal` §14.6, the mappings of §15 and §15.4), a script computes it: the sheet asks the coder only for the inputs, and the format must hold everything the script needs. Say in `judgements_format.md` which fields are coder-recorded and which are script-derived, and give the derivation rules there in a compact table (with sources) so the script can be written from it. Values that need the coder's judgement stay with the coder.

**Write**, in `agents/codification/sheets/B/` only:
- `judgements.md`: the core sheet (≤ 250 lines);
- `judgements_appendix_*.md`: appendices read on demand, if needed;
- `judgements_format.md`: the output schema (JSON, no null, sentinels for every slot) with one short example from a work **outside** the corpus, or *Jurassic Park* / *The Bad Seed* as in the design document;
- add a section on the judgements sheet to `agents/codification/sheets/B/notes.md`: rules you found unclear, in conflict, or that you had to interpret, with the sections cited.

Examples in the sheet may only use works the design documents already cite. No rule may be added, changed or lost silently: every rule carries its source; anything without a source goes to `notes.md` as a proposal, not into the sheet. Keep helper files in `agents/codification/trials/judgements/round0/writer_B/scratch/` only. Never commit. When done, report in a few lines: line counts, the structure of the key, and what you found unclear.
