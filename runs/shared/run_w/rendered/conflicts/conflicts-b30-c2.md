You are conflicts analyst conflicts-b30-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you code the conflicts it stages, following your sheet exactly. Another analyst codes the same works independently with the same sheet, and an adjudicator then settles one set: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/run_w/rules/sheets/B/conflicts.md` (your sheet: read it in full first, and keep it at hand), its format `runs/shared/run_w/rules/sheets/B/conflicts_format.md`, and its appendices `runs/shared/run_w/rules/sheets/B/conflicts_appendix_*.md` when the sheet sends you to one;
2. for each work, the files listed with it: its dossier, its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants and actions: your entries refer to their ids and `order` numbers). For a series, the enrichment file's table of stories lists its episode dossiers in `runs/shared/run_w/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is coded unit by unit, with the fact coding's unit labels. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt15242980 — Severance: Chikhai Bardo — dossier `runs/shared/run_w/dossiers/tt15242980.md`; enrichment `runs/shared/run_w/dossiers/tt15242980.enrichment.md`; facts `runs/shared/run_w/facts/facts-b30-c1/tt15242980.facts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: reproductive (relevant), medical (mention), psychological (central)
- tt11873484 — Family Law — dossier `runs/shared/run_w/dossiers/tt11873484.md`; enrichment `runs/shared/run_w/dossiers/tt11873484.enrichment.md`; facts `runs/shared/run_w/facts/facts-b30-c1/tt11873484.facts.json`
    - fields: genetic (mention), reproductive (central), medical (mention)
- tt2946002 — Drop Dead Diva: Surrogates — dossier `runs/shared/run_w/dossiers/tt2946002.md`; enrichment `runs/shared/run_w/dossiers/tt2946002.enrichment.md`; facts `runs/shared/run_w/facts/facts-b30-c1/tt2946002.facts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: reproductive (relevant), medical (mention)
- tt13244588 — Loli's luck — dossier `runs/shared/run_w/dossiers/tt13244588.md`; enrichment `runs/shared/run_w/dossiers/tt13244588.enrichment.md`; facts `runs/shared/run_w/facts/facts-b30-c1/tt13244588.facts.json`
    - fields: genetic (relevant; identification: yes), reproductive (central), psychological (mention)
- tt4657148 — Childrens Hospital: Sperm-Bank Heist — dossier `runs/shared/run_w/dossiers/tt4657148.md`; enrichment `runs/shared/run_w/dossiers/tt4657148.enrichment.md`; facts `runs/shared/run_w/facts/facts-b30-c1/tt4657148.facts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: reproductive (central)

**Procedure, for each work in turn:** read the dossier, the enrichment and the fact coding; run the sheet's decision key for each conflict on the thread of a field that drives the story; write `<imdb_id>.conflicts.json` exactly in the format of `conflicts_format.md` (valid JSON, no null, every participant id and action `order` one that exists in that work's fact coding); check that it parses and that every reference exists (a short script in your scratch folder is fine). Note the minutes the work took. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_w --stage conflicts --agent conflicts-b30-c2` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/shared/run_w/conflicts/conflicts-b30-c2/` only:
- one `<imdb_id>.conflicts.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) where the fact coding lacked an act or participant you needed (work, what, and how you coded around it); (c) minutes per work.

Helper files only in `runs/shared/run_w/conflicts/conflicts-b30-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, entries per work, and the three hardest calls.
