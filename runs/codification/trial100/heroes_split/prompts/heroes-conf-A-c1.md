You are conflicts analyst heroes-conf-A-c1 in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you code the conflicts it stages, following your sheet exactly. Another analyst codes the same works independently with the same sheet, and an adjudicator then settles one set: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/conflicts.md` (your sheet: read it in full first, and keep it at hand), its format `docs/agent_docs/sheets/B/conflicts_format.md`, and its appendices `docs/agent_docs/sheets/B/conflicts_appendix_*.md` when the sheet sends you to one;
2. for each work, the files listed with it: its dossier, its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants and actions: your entries refer to their ids and `order` numbers). For a series, the enrichment file's table "The genetic stories" lists its episode dossiers in `works/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is coded unit by unit, with the fact coding's unit labels.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the other sheet folder or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the fact codings listed below. Do not search the web or download anything.

**Your works (1):**
- tt0813715 — Heroes — dossier `works/dossiers/tt0813715.md`; enrichment `works/dossiers/tt0813715.enrichment.md`; facts `runs/codification/trial100/heroes_split/facts/heroes-facts-join/tt0813715.facts.json`

**Your part of the series.** *Heroes* is long, so it is split by storyline and each storyline group has its own team. You code only the units "Chandra's list": every entry you write carries one of these unit labels; the other storylines are coded by other teams (you may read the rest of the fact coding for context, but write nothing for its other units). Read **every one** of these episode dossiers in `works/dossiers/episodes/` (`<id>.md`, and `<id>.enrichment.md` where it exists), in full: S1E1 `tt0759572`, S1E2 `tt0849980`, S1E3 `tt0840551`, S1E4 `tt0853635`, S1E5 `tt0853636`, S1E6 `tt0861136`, S1E7 `tt0860036`, S1E8 `tt0879074`, S1E9 `tt0875355`, S1E10 `tt0879577`, S1E11 `tt0902012`, S1E12 `tt0893453`, S1E13 `tt0901193`, S1E14 `tt0917146`, S1E15 `tt0928267`, S1E16 `tt0942525`, S1E17 `tt0950189`, S1E18 `tt0966897`, S1E19 `tt0969430`, S1E20 `tt0988309`, S1E22 `tt0988308`, S1E23 `tt0988307`.

**Procedure, for each work in turn:** read the dossier, the enrichment and the fact coding; run the sheet's decision key for each conflict on the genetic thread; write `<imdb_id>.conflicts.json` exactly in the format of `conflicts_format.md` (valid JSON, no null, every participant id and action `order` one that exists in that work's fact coding); check that it parses and that every reference exists (a short script in your scratch folder is fine). Note the minutes the work took.

**Write**, in `runs/codification/trial100/heroes_split/conflicts/heroes-conf-A-c1/` only:
- one `<imdb_id>.conflicts.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) where the fact coding lacked an act or participant you needed (work, what, and how you coded around it); (c) minutes per work.

Helper files only in `runs/codification/trial100/heroes_split/conflicts/heroes-conf-A-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, entries per work, and the three hardest calls.
