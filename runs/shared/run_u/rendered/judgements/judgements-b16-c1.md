You are judgements coder judgements-b16-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you record the work's judgements, following your sheet exactly: how the work judges its participants and acts, its directions toward each field that drives its story, the scientists, and its portrayal of each of those fields. Another coder works on the same works independently with the same sheet: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/B/judgements.md` (your sheet: read it in full first, and keep it at hand), its format `runs/shared/sheets/B/judgements_format.md`, and its appendix `runs/shared/sheets/B/judgements_appendix_*.md` when the sheet sends you to it;
2. for each work, the files listed with it: its dossier; its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it; its section on how each person doing the work is presented is the main source for each scientist's `description`); its fact coding; and its settled conflict entries (the conflicts file: your entries refer to them). For a series, the enrichment file's table of stories lists its episode dossiers in `runs/shared/run_u/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is judged unit by unit, with the fact coding's unit labels, and as a whole where the sheet asks. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5):**
- tt4659186 — Hollander's Woods — dossier `runs/shared/run_u/dossiers/tt4659186.md`; enrichment `runs/shared/run_u/dossiers/tt4659186.enrichment.md`; facts `runs/shared/run_u/facts/facts-b16-c1/tt4659186.facts.json`; conflicts `runs/shared/run_u/conflicts/conflicts-b16-adj/tt4659186.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (relevant)
- tt5467554 — Daphne — dossier `runs/shared/run_u/dossiers/tt5467554.md`; enrichment `runs/shared/run_u/dossiers/tt5467554.enrichment.md`; facts `runs/shared/run_u/facts/facts-b16-c1/tt5467554.facts.json`; conflicts `runs/shared/run_u/conflicts/conflicts-b16-adj/tt5467554.conflicts.json`
    - fields: medical (relevant), psychological (relevant)
- tt6060156 — Toc Toc — dossier `runs/shared/run_u/dossiers/tt6060156.md`; enrichment `runs/shared/run_u/dossiers/tt6060156.enrichment.md`; facts `runs/shared/run_u/facts/facts-b16-c1/tt6060156.facts.json`; conflicts `runs/shared/run_u/conflicts/conflicts-b16-adj/tt6060156.conflicts.json`
    - fields: genetic (mention), medical (mention), psychological (central)
- tt6659936 — Every Time I Die — dossier `runs/shared/run_u/dossiers/tt6659936.md`; enrichment `runs/shared/run_u/dossiers/tt6659936.enrichment.md`; facts `runs/shared/run_u/facts/facts-b16-c1/tt6659936.facts.json`; conflicts `runs/shared/run_u/conflicts/conflicts-b16-adj/tt6659936.conflicts.json`
    - fields: medical (mention), psychiatric (mention), psychological (relevant), mind_not_stated (mention)
- tt7339172 — The Missing Page — dossier `runs/shared/run_u/dossiers/tt7339172.md`; enrichment `runs/shared/run_u/dossiers/tt7339172.enrichment.md`; facts `runs/shared/run_u/facts/facts-b16-c1/tt7339172.facts.json`; conflicts `runs/shared/run_u/conflicts/conflicts-b16-adj/tt7339172.conflicts.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychiatric (mention), psychological (central)

**Procedure, for each work in turn:** read the dossier, the enrichment, the fact coding and the conflicts file; follow the sheet's procedure; write `<imdb_id>.judgements.json` exactly in the format of `judgements_format.md` (valid JSON, no null, every participant id, action `order` and conflict entry it cites one that exists in that work's fact coding or conflicts file); check that it parses and that every reference exists (a short script in your scratch folder is fine). Write `portrayal` last. Note the minutes the work took. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_u --stage judgements --agent judgements-b16-c1` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/shared/run_u/judgements/judgements-b16-c1/` only:
- one `<imdb_id>.judgements.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) the scientist descriptions: where the enrichment was too thin to describe someone, and whether three to six sentences fit; (c) where the facts or the conflicts lacked something you needed; (d) minutes per work.

Helper files only in `runs/shared/run_u/judgements/judgements-b16-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, the portrayal of each field, and the three hardest calls.
