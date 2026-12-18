You are conflicts analyst conf-p2-b05-chosen-c2 in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you code the conflicts it stages, following your sheet exactly. Another analyst codes the same works independently with the same sheet, and an adjudicator then settles one set: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/conflicts.md` (your sheet: read it in full first, and keep it at hand), its format `docs/agent_docs/sheets/B/conflicts_format.md`, and its appendices `docs/agent_docs/sheets/B/conflicts_appendix_*.md` when the sheet sends you to one;
2. for each work, the files listed with it: its dossier, its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants and actions: your entries refer to their ids and `order` numbers). For a series, the enrichment file's table "The genetic stories" lists its episode dossiers in `works/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is coded unit by unit, with the fact coding's unit labels.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the other sheet folder or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the fact codings listed below. Do not search the web or download anything.

**Your works (5):**
- tt1147511 — Doraemon: Nobita and the Birth of Japan — dossier `works/dossiers/tt1147511.md`; enrichment `works/dossiers/tt1147511.enrichment.md`; facts `runs/codification/trial100/facts/fact-p2-b05-c1/tt1147511.facts.json`
- tt0101962 — Godzilla vs. King Ghidorah — dossier `works/dossiers/tt0101962.md`; enrichment `works/dossiers/tt0101962.enrichment.md`; facts `runs/codification/trial100/facts/fact-p2-b05-c1/tt0101962.facts.json`
- tt0110093 — I Love Trouble — dossier `works/dossiers/tt0110093.md`; enrichment `works/dossiers/tt0110093.enrichment.md`; facts `runs/codification/trial100/facts/fact-p2-b05-c1/tt0110093.facts.json`
- tt0610945 — The Incredible Hulk "Man to Man, Beast to Beast" — dossier `works/dossiers/tt0610945.md`; enrichment `works/dossiers/tt0610945.enrichment.md`; facts `runs/codification/trial100/facts/fact-p2-b05-c1/tt0610945.facts.json`
- tt0118912 — DNA — dossier `works/dossiers/tt0118912.md`; enrichment `works/dossiers/tt0118912.enrichment.md`; facts `runs/codification/trial100/facts/fact-p2-b05-c1/tt0118912.facts.json`

**Procedure, for each work in turn:** read the dossier, the enrichment and the fact coding; run the sheet's decision key for each conflict on the genetic thread; write `<imdb_id>.conflicts.json` exactly in the format of `conflicts_format.md` (valid JSON, no null, every participant id and action `order` one that exists in that work's fact coding); check that it parses and that every reference exists (a short script in your scratch folder is fine). Note the minutes the work took.

**Write**, in `runs/codification/trial100/conflicts/B/conf-p2-b05-chosen-c2/` only:
- one `<imdb_id>.conflicts.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) where the fact coding lacked an act or participant you needed (work, what, and how you coded around it); (c) minutes per work.

Helper files only in `runs/codification/trial100/conflicts/B/conf-p2-b05-chosen-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, entries per work, and the three hardest calls.
