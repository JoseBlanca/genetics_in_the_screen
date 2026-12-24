You are judgements coder judgements-b23-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record the work's judgements, following your sheet exactly: how the work judges its participants and acts, its directions toward genetics, the scientists, and its portrayal of genetics. Another coder works on the same works independently with the same sheet: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/judgements.md` (your sheet: read it in full first, and keep it at hand), its format `docs/agent_docs/sheets/B/judgements_format.md`, and its appendix `docs/agent_docs/sheets/B/judgements_appendix_*.md` when the sheet sends you to it;
2. for each work, the files listed with it: its dossier; its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it; its section "How each person doing genetic or scientific work is presented" is the main source for each scientist's `description`); its fact coding; and its settled conflict entries (the conflicts file: your entries refer to them). For a series, the enrichment file's table "The genetic stories" lists its episode dossiers in `works/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is judged unit by unit, with the fact coding's unit labels, and as a whole where the sheet asks. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (1):**
- tt0482856 — Carl² — dossier `works/dossiers/tt0482856.md`; enrichment `works/dossiers/tt0482856.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b23-c1/tt0482856.facts.json`; conflicts `runs/codification/batch6/main/conflicts/conflicts-b23-adj/tt0482856.conflicts.json`
    - settled storylines (units): Ep S1E26 "Clone Come Home" (episode: tt4385596); Ep S3E2 "Where's the Meat?" (episode: tt1743412); Ep S3E3 "Totally Recalled" (episode: tt1743407); Ep S3E6 "Mouldy Oldie" (episode: tt1743402); Ep S3E12 "Doggone Flu" (episode: tt1743395); Ep S4E5 "Rex2Rex" (episode: tt1742697); Ep S4E13 "Salem Clone Hunt" (episode: tt1743406)

**Procedure, for each work in turn:** read the dossier, the enrichment, the fact coding and the conflicts file; follow the sheet's procedure; write `<imdb_id>.judgements.json` exactly in the format of `judgements_format.md` (valid JSON, no null, every participant id, action `order` and conflict entry it cites one that exists in that work's fact coding or conflicts file); check that it parses and that every reference exists (a short script in your scratch folder is fine). Write `portrayal` last. Note the minutes the work took. Then run `uv run code/codify.py check --run runs/codification/batch6/main --stage judgements --agent judgements-b23-c1` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/codification/batch6/main/judgements/judgements-b23-c1/` only:
- one `<imdb_id>.judgements.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) the scientist descriptions: where the enrichment was too thin to describe someone, and whether three to six sentences fit; (c) where the facts or the conflicts lacked something you needed; (d) minutes per work.

Helper files only in `runs/codification/batch6/main/judgements/judgements-b23-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, the portrayal of each, and the three hardest calls.
