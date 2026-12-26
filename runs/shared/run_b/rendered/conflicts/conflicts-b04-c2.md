You are conflicts analyst conflicts-b04-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you code the conflicts it stages, following your sheet exactly. Another analyst codes the same works independently with the same sheet, and an adjudicator then settles one set: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `runs/shared/sheets/B/conflicts.md` (your sheet: read it in full first, and keep it at hand), its format `runs/shared/sheets/B/conflicts_format.md`, and its appendices `runs/shared/sheets/B/conflicts_appendix_*.md` when the sheet sends you to one;
2. for each work, the files listed with it: its dossier, its enrichment file (how those who do the work are presented, what characters say about it, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants and actions: your entries refer to their ids and `order` numbers). For a series, the enrichment file's table of stories lists its episode dossiers in `runs/shared/run_b/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is coded unit by unit, with the fact coding's unit labels. The settled storylines listed with a series are the fact coding's units.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1):**
- tt0112173 — Space: Above and Beyond — dossier `runs/shared/run_b/dossiers/tt0112173.md`; enrichment `runs/shared/run_b/dossiers/tt0112173.enrichment.md`; facts `runs/shared/run_b/facts/facts-b04-c1/tt0112173.facts.json`
    - fields: In Vitroes: genetic (central), reproductive (central); Ep 6 "Eyes": mind_not_stated (relevant); Ep 10 "Stay with the Dead": medical (mention), psychiatric (central); Ep 13 "Level of Necessity": medical (mention), psychological (central); Ep 15 "The Angriest Angel": genetic (mention), reproductive (mention), medical (relevant); Ep 19 "R & R": genetic (mention), medical (relevant)
    - settled storylines (units): In Vitroes (arc: tt0706368, tt0706365, tt0706362, tt0706380, tt0706361); Ep 6 "Eyes" (episode: tt0706362); Ep 10 "Stay with the Dead" (episode: tt0706372); Ep 13 "Level of Necessity" (episode: tt0706364); Ep 15 "The Angriest Angel" (episode: tt0706374); Ep 19 "R & R" (episode: tt0706369)

**Procedure, for each work in turn:** read the dossier, the enrichment and the fact coding; run the sheet's decision key for each conflict on the thread of a field that drives the story; write `<imdb_id>.conflicts.json` exactly in the format of `conflicts_format.md` (valid JSON, no null, every participant id and action `order` one that exists in that work's fact coding); check that it parses and that every reference exists (a short script in your scratch folder is fine). Note the minutes the work took. Then run `uv run runs/shared/code/codify.py check --run runs/shared/run_b --stage conflicts --agent conflicts-b04-c2` and fix every error it reports, until it reports none (do not open its source).

**Write**, in `runs/shared/run_b/conflicts/conflicts-b04-c2/` only:
- one `<imdb_id>.conflicts.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) where the fact coding lacked an act or participant you needed (work, what, and how you coded around it); (c) minutes per work.

Helper files only in `runs/shared/run_b/conflicts/conflicts-b04-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, entries per work, and the three hardest calls.
