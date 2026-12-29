You are conflicts analyst conflicts-b18-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you code the conflicts it stages, following your sheet exactly. Another analyst codes the same works independently with the same sheet, and an adjudicator then settles one set: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/B/conflicts.md` (your sheet: read it in full first, and keep it at hand), its format `runs/shared/sheets/B/conflicts_format.md`, and its appendices `runs/shared/sheets/B/conflicts_appendix_*.md` when the sheet sends you to one;
2. for each work, the files listed with it: its dossier, its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants and actions: your entries refer to their ids and `order` numbers). For a series, the enrichment file's table of stories lists its episode dossiers in `runs/shared/run_r/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is coded unit by unit, with the fact coding's unit labels. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt5989336 — The Manor — dossier `runs/shared/run_r/dossiers/tt5989336.md`; enrichment `runs/shared/run_r/dossiers/tt5989336.enrichment.md`; facts `runs/shared/run_r/facts/facts-b18-c1/tt5989336.facts.json`
    - fields: psychiatric (relevant)
- tt6050396 — What Doesn't Kill Us — dossier `runs/shared/run_r/dossiers/tt6050396.md`; enrichment `runs/shared/run_r/dossiers/tt6050396.enrichment.md`; facts `runs/shared/run_r/facts/facts-b18-c1/tt6050396.facts.json`
    - fields: medical (relevant), psychological (central)
- tt6318608 — Nightwatch: Demons Are Forever — dossier `runs/shared/run_r/dossiers/tt6318608.md`; enrichment `runs/shared/run_r/dossiers/tt6318608.enrichment.md`; facts `runs/shared/run_r/facts/facts-b18-c1/tt6318608.facts.json`
    - fields: genetic (mention), psychiatric (relevant)
- tt7140738 — Falsettos — dossier `runs/shared/run_r/dossiers/tt7140738.md`; enrichment `runs/shared/run_r/dossiers/tt7140738.enrichment.md`; facts `runs/shared/run_r/facts/facts-b18-c1/tt7140738.facts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical (relevant), medical_research (mention), psychiatric (relevant)
- tt7579446 — Tuscaloosa — dossier `runs/shared/run_r/dossiers/tt7579446.md`; enrichment `runs/shared/run_r/dossiers/tt7579446.enrichment.md`; facts `runs/shared/run_r/facts/facts-b18-c1/tt7579446.facts.json`
    - fields: medical (relevant), psychiatric (central)

**Procedure, for each work in turn:** read the dossier, the enrichment and the fact coding; run the sheet's decision key for each conflict on the thread of a field that drives the story; write `<imdb_id>.conflicts.json` exactly in the format of `conflicts_format.md` (valid JSON, no null, every participant id and action `order` one that exists in that work's fact coding); check that it parses and that every reference exists (a short script in your scratch folder is fine). Note the minutes the work took. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_r --stage conflicts --agent conflicts-b18-c2` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/shared/run_r/conflicts/conflicts-b18-c2/` only:
- one `<imdb_id>.conflicts.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) where the fact coding lacked an act or participant you needed (work, what, and how you coded around it); (c) minutes per work.

Helper files only in `runs/shared/run_r/conflicts/conflicts-b18-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, entries per work, and the three hardest calls.
