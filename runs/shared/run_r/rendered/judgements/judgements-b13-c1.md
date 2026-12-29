You are judgements coder judgements-b13-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record the work's judgements, following your sheet exactly: how the work judges its participants and acts, its directions toward each field that drives its story, the scientists, and its portrayal of each of those fields. Another coder works on the same works independently with the same sheet: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/B/judgements.md` (your sheet: read it in full first, and keep it at hand), its format `runs/shared/sheets/B/judgements_format.md`, and its appendix `runs/shared/sheets/B/judgements_appendix_*.md` when the sheet sends you to it;
2. for each work, the files listed with it: its dossier; its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it; its section on how each person doing the work is presented is the main source for each scientist's `description`); its fact coding; and its settled conflict entries (the conflicts file: your entries refer to them). For a series, the enrichment file's table of stories lists its episode dossiers in `runs/shared/run_r/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is judged unit by unit, with the fact coding's unit labels, and as a whole where the sheet asks. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt11833724 — Episode #1.1 — dossier `runs/shared/run_r/dossiers/tt11833724.md`; enrichment `runs/shared/run_r/dossiers/tt11833724.enrichment.md`; facts `runs/shared/run_r/facts/facts-b13-c1/tt11833724.facts.json`; conflicts `runs/shared/run_r/conflicts/conflicts-b13-adj/tt11833724.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (central)
- tt1186818 — Paper Covers Rock — dossier `runs/shared/run_r/dossiers/tt1186818.md`; enrichment `runs/shared/run_r/dossiers/tt1186818.enrichment.md`; facts `runs/shared/run_r/facts/facts-b13-c1/tt1186818.facts.json`; conflicts `runs/shared/run_r/conflicts/conflicts-b13-adj/tt1186818.conflicts.json`
    - fields: psychiatric (relevant)
- tt12045640 — Episode #1.9 — dossier `runs/shared/run_r/dossiers/tt12045640.md`; enrichment `runs/shared/run_r/dossiers/tt12045640.enrichment.md`; facts `runs/shared/run_r/facts/facts-b13-c1/tt12045640.facts.json`; conflicts `runs/shared/run_r/conflicts/conflicts-b13-adj/tt12045640.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: reproductive (mention), medical (mention), psychiatric (relevant)
- tt1256104 — Memoriam — dossier `runs/shared/run_r/dossiers/tt1256104.md`; enrichment `runs/shared/run_r/dossiers/tt1256104.enrichment.md`; facts `runs/shared/run_r/facts/facts-b13-c1/tt1256104.facts.json`; conflicts `runs/shared/run_r/conflicts/conflicts-b13-adj/tt1256104.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant; identification: yes), medical (mention), psychiatric (relevant), psychological (relevant)
- tt12875782 — Freaks: You're One of Us — dossier `runs/shared/run_r/dossiers/tt12875782.md`; enrichment `runs/shared/run_r/dossiers/tt12875782.enrichment.md`; facts `runs/shared/run_r/facts/facts-b14-c1/tt12875782.facts.json`; conflicts `runs/shared/run_r/conflicts/conflicts-b14-adj/tt12875782.conflicts.json`
    - fields: genetic (mention), medical (mention), psychiatric (central)

**Procedure, for each work in turn:** read the dossier, the enrichment, the fact coding and the conflicts file; follow the sheet's procedure; write `<imdb_id>.judgements.json` exactly in the format of `judgements_format.md` (valid JSON, no null, every participant id, action `order` and conflict entry it cites one that exists in that work's fact coding or conflicts file); check that it parses and that every reference exists (a short script in your scratch folder is fine). Write `portrayal` last. Note the minutes the work took. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_r --stage judgements --agent judgements-b13-c1` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/shared/run_r/judgements/judgements-b13-c1/` only:
- one `<imdb_id>.judgements.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) the scientist descriptions: where the enrichment was too thin to describe someone, and whether three to six sentences fit; (c) where the facts or the conflicts lacked something you needed; (d) minutes per work.

Helper files only in `runs/shared/run_r/judgements/judgements-b13-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, the portrayal of each field, and the three hardest calls.
