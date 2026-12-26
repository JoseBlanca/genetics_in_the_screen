You are judgements coder judgements-b02-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record the work's judgements, following your sheet exactly: how the work judges its participants and acts, its directions toward each field that drives its story, the scientists, and its portrayal of each of those fields. Another coder works on the same works independently with the same sheet: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/B/judgements.md` (your sheet: read it in full first, and keep it at hand), its format `runs/shared/sheets/B/judgements_format.md`, and its appendix `runs/shared/sheets/B/judgements_appendix_*.md` when the sheet sends you to it;
2. for each work, the files listed with it: its dossier; its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it; its section on how each person doing the work is presented is the main source for each scientist's `description`); its fact coding; and its settled conflict entries (the conflicts file: your entries refer to them). For a series, the enrichment file's table of stories lists its episode dossiers in `runs/shared/run_b/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is judged unit by unit, with the fact coding's unit labels, and as a whole where the sheet asks. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt0460745 — Chaos Theory — dossier `runs/shared/run_b/dossiers/tt0460745.md`; enrichment `runs/shared/run_b/dossiers/tt0460745.enrichment.md`; facts `runs/shared/run_b/facts/facts-b02-c1/tt0460745.facts.json`; conflicts `runs/shared/run_b/conflicts/conflicts-b02-adj/tt0460745.conflicts.json`
    - fields: genetic (relevant), medical (relevant)
- tt0487928 — Dante 01 — dossier `runs/shared/run_b/dossiers/tt0487928.md`; enrichment `runs/shared/run_b/dossiers/tt0487928.enrichment.md`; facts `runs/shared/run_b/facts/facts-b02-c1/tt0487928.facts.json`; conflicts `runs/shared/run_b/conflicts/conflicts-b02-adj/tt0487928.conflicts.json`
    - fields: genetic (central), medical (mention), psychiatric (central)
- tt0497532 — Bagi, the Monster of Mighty Nature — dossier `runs/shared/run_b/dossiers/tt0497532.md`; enrichment `runs/shared/run_b/dossiers/tt0497532.enrichment.md`; facts `runs/shared/run_b/facts/facts-b02-c1/tt0497532.facts.json`; conflicts `runs/shared/run_b/conflicts/conflicts-b02-adj/tt0497532.conflicts.json`
    - fields: genetic (central), reproductive (mention), medical (mention), veterinary (mention)
- tt0827559 — Place of Angels — dossier `runs/shared/run_b/dossiers/tt0827559.md`; enrichment `runs/shared/run_b/dossiers/tt0827559.enrichment.md`; facts `runs/shared/run_b/facts/facts-b02-c1/tt0827559.facts.json`; conflicts `runs/shared/run_b/conflicts/conflicts-b02-adj/tt0827559.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (mention)
- tt0844894 — Species: The Awakening — dossier `runs/shared/run_b/dossiers/tt0844894.md`; enrichment `runs/shared/run_b/dossiers/tt0844894.enrichment.md`; facts `runs/shared/run_b/facts/facts-b02-c1/tt0844894.facts.json`; conflicts `runs/shared/run_b/conflicts/conflicts-b02-adj/tt0844894.conflicts.json`
    - fields: genetic (central), reproductive (mention), medical (relevant)

**Procedure, for each work in turn:** read the dossier, the enrichment, the fact coding and the conflicts file; follow the sheet's procedure; write `<imdb_id>.judgements.json` exactly in the format of `judgements_format.md` (valid JSON, no null, every participant id, action `order` and conflict entry it cites one that exists in that work's fact coding or conflicts file); check that it parses and that every reference exists (a short script in your scratch folder is fine). Write `portrayal` last. Note the minutes the work took. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_b --stage judgements --agent judgements-b02-c1` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/shared/run_b/judgements/judgements-b02-c1/` only:
- one `<imdb_id>.judgements.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) the scientist descriptions: where the enrichment was too thin to describe someone, and whether three to six sentences fit; (c) where the facts or the conflicts lacked something you needed; (d) minutes per work.

Helper files only in `runs/shared/run_b/judgements/judgements-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, the portrayal of each field, and the three hardest calls.
