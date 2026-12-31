You are conflicts analyst conflicts-b13-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you code the conflicts it stages, following your sheet exactly. Another analyst codes the same works independently with the same sheet, and an adjudicator then settles one set: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/conflicts.md` (your sheet: read it in full first, and keep it at hand), its format `docs/agent_docs/sheets/B/conflicts_format.md`, and its appendices `docs/agent_docs/sheets/B/conflicts_appendix_*.md` when the sheet sends you to one;
2. for each work, the files listed with it: its dossier, its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants and actions: your entries refer to their ids and `order` numbers). For a series, the enrichment file's table "The genetic stories" lists its episode dossiers in `works/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is coded unit by unit, with the fact coding's unit labels. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the fact codings listed below. Do not search the web or download anything.

**Your works (5):**
- tt3743126 — Sharktopus vs. Pteracuda — dossier `works/dossiers/tt3743126.md`; enrichment `works/dossiers/tt3743126.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt3743126.facts.json`
- tt3823912 — Team Hot Wheels: The Origin of Awesome! — dossier `works/dossiers/tt3823912.md`; enrichment `works/dossiers/tt3823912.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt3823912.facts.json`
- tt3949660 — Teenage Mutant Ninja Turtles: Out of the Shadows — dossier `works/dossiers/tt3949660.md`; enrichment `works/dossiers/tt3949660.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt3949660.facts.json`
- tt13696224 — Episode #2.10 — dossier `works/dossiers/tt13696224.md`; enrichment `works/dossiers/tt13696224.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt13696224.facts.json`
- tt3450958 — War for the Planet of the Apes — dossier `works/dossiers/tt3450958.md`; enrichment `works/dossiers/tt3450958.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt3450958.facts.json`

**Procedure, for each work in turn:** read the dossier, the enrichment and the fact coding; run the sheet's decision key for each conflict on the genetic thread; write `<imdb_id>.conflicts.json` exactly in the format of `conflicts_format.md` (valid JSON, no null, every participant id and action `order` one that exists in that work's fact coding); check that it parses and that every reference exists (a short script in your scratch folder is fine). Note the minutes the work took. Then run `uv run code/codify.py check --run runs/codification/batch5/main --stage conflicts --agent conflicts-b13-c1` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/codification/batch5/main/conflicts/conflicts-b13-c1/` only:
- one `<imdb_id>.conflicts.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) where the fact coding lacked an act or participant you needed (work, what, and how you coded around it); (c) minutes per work.

Helper files only in `runs/codification/batch5/main/conflicts/conflicts-b13-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, entries per work, and the three hardest calls.
