You are judgements coder judg-p1-b02-chosen-c1 in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record the work's judgements, following your sheet exactly: how the work judges its participants and acts, its directions toward genetics, the scientists, and its portrayal of genetics. Another coder works on the same works independently with the same sheet: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/judgements.md` (your sheet: read it in full first, and keep it at hand), its format `docs/agent_docs/sheets/B/judgements_format.md`, and its appendix `docs/agent_docs/sheets/B/judgements_appendix_*.md` when the sheet sends you to it;
2. for each work, the files listed with it: its dossier; its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it; its section "How each person doing genetic or scientific work is presented" is the main source for each scientist's `description`); its fact coding; and its settled conflict entries (the conflicts file: your entries refer to them). For a series, the enrichment file's table "The genetic stories" lists its episode dossiers in `works/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is judged unit by unit, with the fact coding's unit labels, and as a whole where the sheet asks.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the other sheet folder or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (5):**
- tt0104981 — Neon City — dossier `works/dossiers/tt0104981.md`; enrichment `works/dossiers/tt0104981.enrichment.md`; facts `runs/codification/trial100/facts/fact-p1-b02-c1/tt0104981.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p1-b02-chosen-adj/tt0104981.conflicts.json`
- tt0143746 — Molly — dossier `works/dossiers/tt0143746.md`; enrichment `works/dossiers/tt0143746.enrichment.md`; facts `runs/codification/trial100/facts/fact-p1-b02-c1/tt0143746.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p1-b02-chosen-adj/tt0143746.conflicts.json`
- tt0271946 — The Accidental Spy — dossier `works/dossiers/tt0271946.md`; enrichment `works/dossiers/tt0271946.enrichment.md`; facts `runs/codification/trial100/facts/fact-p1-b02-c1/tt0271946.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p1-b02-chosen-adj/tt0271946.conflicts.json`
- tt0557346 — Degrassi: The Next Generation "Fight for Your Right" — dossier `works/dossiers/tt0557346.md`; enrichment `works/dossiers/tt0557346.enrichment.md`; facts `runs/codification/trial100/facts/fact-p1-b02-c1/tt0557346.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p1-b02-chosen-adj/tt0557346.conflicts.json`
- tt0934706 — Superman: Doomsday — dossier `works/dossiers/tt0934706.md`; enrichment `works/dossiers/tt0934706.enrichment.md`; facts `runs/codification/trial100/facts/fact-p1-b02-c1/tt0934706.facts.json`; conflicts `runs/codification/trial100/conflicts/B/conf-p1-b02-chosen-adj/tt0934706.conflicts.json`

**Procedure, for each work in turn:** read the dossier, the enrichment, the fact coding and the conflicts file; follow the sheet's procedure; write `<imdb_id>.judgements.json` exactly in the format of `judgements_format.md` (valid JSON, no null, every participant id, action `order` and conflict entry it cites one that exists in that work's fact coding or conflicts file); check that it parses and that every reference exists (a short script in your scratch folder is fine). Write `portrayal` last. Note the minutes the work took.

**Write**, in `runs/codification/trial100/judgements/B/judg-p1-b02-chosen-c1/` only:
- one `<imdb_id>.judgements.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) the scientist descriptions: where the enrichment was too thin to describe someone, and whether three to six sentences fit; (c) where the facts or the conflicts lacked something you needed; (d) minutes per work.

Helper files only in `runs/codification/trial100/judgements/B/judg-p1-b02-chosen-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, the portrayal of each, and the three hardest calls.
