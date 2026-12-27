You are judgements coder judgements-b17-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record the work's judgements, following your sheet exactly: how the work judges its participants and acts, its directions toward each field that drives its story, the scientists, and its portrayal of each of those fields. Another coder works on the same works independently with the same sheet: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/B/judgements.md` (your sheet: read it in full first, and keep it at hand), its format `runs/shared/sheets/B/judgements_format.md`, and its appendix `runs/shared/sheets/B/judgements_appendix_*.md` when the sheet sends you to it;
2. for each work, the files listed with it: its dossier; its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it; its section on how each person doing the work is presented is the main source for each scientist's `description`); its fact coding; and its settled conflict entries (the conflicts file: your entries refer to them). For a series, the enrichment file's table of stories lists its episode dossiers in `runs/shared/run_i/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is judged unit by unit, with the fact coding's unit labels, and as a whole where the sheet asks. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt23905068 — Predestination — dossier `runs/shared/run_i/dossiers/tt23905068.md`; enrichment `runs/shared/run_i/dossiers/tt23905068.enrichment.md`; facts `runs/shared/run_i/facts/facts-b17-c1/tt23905068.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b17-adj/tt23905068.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)
- tt28526239 — Spark: L.I.F.E. — dossier `runs/shared/run_i/dossiers/tt28526239.md`; enrichment `runs/shared/run_i/dossiers/tt28526239.enrichment.md`; facts `runs/shared/run_i/facts/facts-b17-c1/tt28526239.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b17-adj/tt28526239.conflicts.json`
    - fields: genetic (mention), medical (mention), medical_research (central), psychiatric (central)
- tt29535757 — Episode #1.2 — dossier `runs/shared/run_i/dossiers/tt29535757.md`; enrichment `runs/shared/run_i/dossiers/tt29535757.enrichment.md`; facts `runs/shared/run_i/facts/facts-b17-c1/tt29535757.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b17-adj/tt29535757.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)
- tt2964360 — Finding Normal — dossier `runs/shared/run_i/dossiers/tt2964360.md`; enrichment `runs/shared/run_i/dossiers/tt2964360.enrichment.md`; facts `runs/shared/run_i/facts/facts-b17-c1/tt2964360.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b17-adj/tt2964360.conflicts.json`
    - fields: medical (relevant), medical_research (mention), veterinary (mention)
- tt3105254 — Return of the Sinister Six — dossier `runs/shared/run_i/dossiers/tt3105254.md`; enrichment `runs/shared/run_i/dossiers/tt3105254.enrichment.md`; facts `runs/shared/run_i/facts/facts-b17-c1/tt3105254.facts.json`; conflicts `runs/shared/run_i/conflicts/conflicts-b17-adj/tt3105254.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (relevant)

**Procedure, for each work in turn:** read the dossier, the enrichment, the fact coding and the conflicts file; follow the sheet's procedure; write `<imdb_id>.judgements.json` exactly in the format of `judgements_format.md` (valid JSON, no null, every participant id, action `order` and conflict entry it cites one that exists in that work's fact coding or conflicts file); check that it parses and that every reference exists (a short script in your scratch folder is fine). Write `portrayal` last. Note the minutes the work took. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_i --stage judgements --agent judgements-b17-c2` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/shared/run_i/judgements/judgements-b17-c2/` only:
- one `<imdb_id>.judgements.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) the scientist descriptions: where the enrichment was too thin to describe someone, and whether three to six sentences fit; (c) where the facts or the conflicts lacked something you needed; (d) minutes per work.

Helper files only in `runs/shared/run_i/judgements/judgements-b17-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, the portrayal of each field, and the three hardest calls.
