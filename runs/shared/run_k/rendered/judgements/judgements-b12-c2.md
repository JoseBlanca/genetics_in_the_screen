You are judgements coder judgements-b12-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record the work's judgements, following your sheet exactly: how the work judges its participants and acts, its directions toward each field that drives its story, the scientists, and its portrayal of each of those fields. Another coder works on the same works independently with the same sheet: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/B/judgements.md` (your sheet: read it in full first, and keep it at hand), its format `runs/shared/sheets/B/judgements_format.md`, and its appendix `runs/shared/sheets/B/judgements_appendix_*.md` when the sheet sends you to it;
2. for each work, the files listed with it: its dossier; its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it; its section on how each person doing the work is presented is the main source for each scientist's `description`); its fact coding; and its settled conflict entries (the conflicts file: your entries refer to them). For a series, the enrichment file's table of stories lists its episode dossiers in `runs/shared/run_k/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is judged unit by unit, with the fact coding's unit labels, and as a whole where the sheet asks. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt0795585 — The Bone Losers — dossier `runs/shared/run_k/dossiers/tt0795585.md`; enrichment `runs/shared/run_k/dossiers/tt0795585.enrichment.md`; facts `runs/shared/run_k/facts/facts-b12-c1/tt0795585.facts.json`; conflicts `runs/shared/run_k/conflicts/conflicts-b12-adj/tt0795585.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), nature_study (central)
- tt0840304 — Ice Spiders — dossier `runs/shared/run_k/dossiers/tt0840304.md`; enrichment `runs/shared/run_k/dossiers/tt0840304.enrichment.md`; facts `runs/shared/run_k/facts/facts-b12-c1/tt0840304.facts.json`; conflicts `runs/shared/run_k/conflicts/conflicts-b12-adj/tt0840304.conflicts.json`
    - fields: genetic (central), medical (mention), nature_study (mention)
- tt0887596 — Episode #1.1 — dossier `runs/shared/run_k/dossiers/tt0887596.md`; enrichment `runs/shared/run_k/dossiers/tt0887596.enrichment.md`; facts `runs/shared/run_k/facts/facts-b12-c1/tt0887596.facts.json`; conflicts `runs/shared/run_k/conflicts/conflicts-b12-adj/tt0887596.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (relevant)
- tt0969706 — Forest of Death — dossier `runs/shared/run_k/dossiers/tt0969706.md`; enrichment `runs/shared/run_k/dossiers/tt0969706.enrichment.md`; facts `runs/shared/run_k/facts/facts-b12-c1/tt0969706.facts.json`; conflicts `runs/shared/run_k/conflicts/conflicts-b12-adj/tt0969706.conflicts.json`
    - fields: medical (mention), psychological (mention), nature_study (relevant)
- tt11116912 — Troll — dossier `runs/shared/run_k/dossiers/tt11116912.md`; enrichment `runs/shared/run_k/dossiers/tt11116912.enrichment.md`; facts `runs/shared/run_k/facts/facts-b12-c1/tt11116912.facts.json`; conflicts `runs/shared/run_k/conflicts/conflicts-b12-adj/tt11116912.conflicts.json`
    - fields: genetic (mention), psychiatric (mention), nature_study (relevant)

**Procedure, for each work in turn:** read the dossier, the enrichment, the fact coding and the conflicts file; follow the sheet's procedure; write `<imdb_id>.judgements.json` exactly in the format of `judgements_format.md` (valid JSON, no null, every participant id, action `order` and conflict entry it cites one that exists in that work's fact coding or conflicts file); check that it parses and that every reference exists (a short script in your scratch folder is fine). Write `portrayal` last. Note the minutes the work took. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_k --stage judgements --agent judgements-b12-c2` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/shared/run_k/judgements/judgements-b12-c2/` only:
- one `<imdb_id>.judgements.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) the scientist descriptions: where the enrichment was too thin to describe someone, and whether three to six sentences fit; (c) where the facts or the conflicts lacked something you needed; (d) minutes per work.

Helper files only in `runs/shared/run_k/judgements/judgements-b12-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, the portrayal of each field, and the three hardest calls.
