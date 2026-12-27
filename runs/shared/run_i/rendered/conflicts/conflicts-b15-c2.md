You are conflicts analyst conflicts-b15-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you code the conflicts it stages, following your sheet exactly. Another analyst codes the same works independently with the same sheet, and an adjudicator then settles one set: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/B/conflicts.md` (your sheet: read it in full first, and keep it at hand), its format `runs/shared/sheets/B/conflicts_format.md`, and its appendices `runs/shared/sheets/B/conflicts_appendix_*.md` when the sheet sends you to one;
2. for each work, the files listed with it: its dossier, its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants and actions: your entries refer to their ids and `order` numbers). For a series, the enrichment file's table of stories lists its episode dossiers in `runs/shared/run_i/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is coded unit by unit, with the fact coding's unit labels. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt1593295 — Vital Signs — dossier `runs/shared/run_i/dossiers/tt1593295.md`; enrichment `runs/shared/run_i/dossiers/tt1593295.enrichment.md`; facts `runs/shared/run_i/facts/facts-b15-c1/tt1593295.facts.json`
    - fields: medical (central), psychological (mention)
- tt1698097 — There's Only One Way to Try a Case — dossier `runs/shared/run_i/dossiers/tt1698097.md`; enrichment `runs/shared/run_i/dossiers/tt1698097.enrichment.md`; facts `runs/shared/run_i/facts/facts-b15-c1/tt1698097.facts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical_research (relevant), psychiatric (relevant), psychological (mention)
- tt1704300 — Episode #1.2 — dossier `runs/shared/run_i/dossiers/tt1704300.md`; enrichment `runs/shared/run_i/dossiers/tt1704300.enrichment.md`; facts `runs/shared/run_i/facts/facts-b15-c1/tt1704300.facts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant), medical_research (central)
- tt1710900 — Stripperland — dossier `runs/shared/run_i/dossiers/tt1710900.md`; enrichment `runs/shared/run_i/dossiers/tt1710900.enrichment.md`; facts `runs/shared/run_i/facts/facts-b15-c1/tt1710900.facts.json`
    - fields: genetic (relevant), medical_research (relevant)
- tt17219484 — Clock — dossier `runs/shared/run_i/dossiers/tt17219484.md`; enrichment `runs/shared/run_i/dossiers/tt17219484.enrichment.md`; facts `runs/shared/run_i/facts/facts-b15-c1/tt17219484.facts.json`
    - fields: reproductive (mention), medical (relevant), medical_research (central), psychological (relevant)

**Procedure, for each work in turn:** read the dossier, the enrichment and the fact coding; run the sheet's decision key for each conflict on the thread of a field that drives the story; write `<imdb_id>.conflicts.json` exactly in the format of `conflicts_format.md` (valid JSON, no null, every participant id and action `order` one that exists in that work's fact coding); check that it parses and that every reference exists (a short script in your scratch folder is fine). Note the minutes the work took. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_i --stage conflicts --agent conflicts-b15-c2` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/shared/run_i/conflicts/conflicts-b15-c2/` only:
- one `<imdb_id>.conflicts.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) where the fact coding lacked an act or participant you needed (work, what, and how you coded around it); (c) minutes per work.

Helper files only in `runs/shared/run_i/conflicts/conflicts-b15-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, entries per work, and the three hardest calls.
