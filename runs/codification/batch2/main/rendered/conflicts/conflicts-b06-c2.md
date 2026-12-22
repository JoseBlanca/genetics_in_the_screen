You are conflicts analyst conflicts-b06-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you code the conflicts it stages, following your sheet exactly. Another analyst codes the same works independently with the same sheet, and an adjudicator then settles one set: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/conflicts.md` (your sheet: read it in full first, and keep it at hand), its format `docs/agent_docs/sheets/B/conflicts_format.md`, and its appendices `docs/agent_docs/sheets/B/conflicts_appendix_*.md` when the sheet sends you to one;
2. for each work, the files listed with it: its dossier, its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants and actions: your entries refer to their ids and `order` numbers). For a series, the enrichment file's table "The genetic stories" lists its episode dossiers in `works/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is coded unit by unit, with the fact coding's unit labels. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the fact codings listed below. Do not search the web or download anything.

**Your works (5):**
- tt0744056 — War of the Worlds "The Pied Piper" — dossier `works/dossiers/tt0744056.md`; enrichment `works/dossiers/tt0744056.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0744056.facts.json`
- tt0109791 — Felidae — dossier `works/dossiers/tt0109791.md`; enrichment `works/dossiers/tt0109791.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0109791.facts.json`
- tt0112685 — Class of Nuke 'Em High Part 3: The Good, the Bad and the Subhumanoid — dossier `works/dossiers/tt0112685.md`; enrichment `works/dossiers/tt0112685.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0112685.facts.json`
- tt0114196 — Proteus — dossier `works/dossiers/tt0114196.md`; enrichment `works/dossiers/tt0114196.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0114196.facts.json`
- tt0635180 — Lois & Clark: The New Adventures of Superman "Seconds" — dossier `works/dossiers/tt0635180.md`; enrichment `works/dossiers/tt0635180.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b06-c1/tt0635180.facts.json`

**Procedure, for each work in turn:** read the dossier, the enrichment and the fact coding; run the sheet's decision key for each conflict on the genetic thread; write `<imdb_id>.conflicts.json` exactly in the format of `conflicts_format.md` (valid JSON, no null, every participant id and action `order` one that exists in that work's fact coding); check that it parses and that every reference exists (a short script in your scratch folder is fine). Note the minutes the work took. Then run `uv run code/codify.py check --run runs/codification/batch2/main --stage conflicts --agent conflicts-b06-c2` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/codification/batch2/main/conflicts/conflicts-b06-c2/` only:
- one `<imdb_id>.conflicts.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) where the fact coding lacked an act or participant you needed (work, what, and how you coded around it); (c) minutes per work.

Helper files only in `runs/codification/batch2/main/conflicts/conflicts-b06-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, entries per work, and the three hardest calls.
