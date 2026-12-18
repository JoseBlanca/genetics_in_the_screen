You are conflicts analyst heroes-conf-C-c2 in a trial of the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you code the conflicts it stages, following your sheet exactly. Another analyst codes the same works independently with the same sheet, and an adjudicator then settles one set: code what the sheet says, as carefully as you can, and never go beyond the evidence.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/conflicts.md` (your sheet: read it in full first, and keep it at hand), its format `docs/agent_docs/sheets/B/conflicts_format.md`, and its appendices `docs/agent_docs/sheets/B/conflicts_appendix_*.md` when the sheet sends you to one;
2. for each work, the files listed with it: its dossier, its enrichment file (how the scientists are presented, what characters say about genetics, corrections to the dossier: evidence like the dossier, with the same source labels; where it corrects the dossier, follow it), and its fact coding (participants and actions: your entries refer to their ids and `order` numbers). For a series, the enrichment file's table "The genetic stories" lists its episode dossiers in `works/dossiers/episodes/`: read those of the episodes the fact coding's units cover. A series coded in units is coded unit by unit, with the fact coding's unit labels.

Do not open any other file: not `works/entries/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not the other sheet folder or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the fact codings listed below. Do not search the web or download anything.

**Your works (1):**
- tt0813715 — Heroes — dossier `works/dossiers/tt0813715.md`; enrichment `works/dossiers/tt0813715.enrichment.md`; facts `runs/codification/trial100/heroes_split/facts/heroes-facts-join/tt0813715.facts.json`

**Your part of the series.** *Heroes* is long, so it is split by storyline and each storyline group has its own team. You code only the units "Coyote Sands", "Fugitives", "Redemption": every entry you write carries one of these unit labels; the other storylines are coded by other teams (you may read the rest of the fact coding for context, but write nothing for its other units). Read **every one** of these episode dossiers in `works/dossiers/episodes/` (`<id>.md`, and `<id>.enrichment.md` where it exists), in full: S3E22 `tt1054844`, S3E23 `tt1054845`, S4E9 `tt1510002`, S3E14 `tt1054835`, S3E15 `tt1054836`, S3E16 `tt1054837`, S3E17 `tt1054838`, S3E18 `tt1054839`, S3E19 `tt1054840`, S3E20 `tt1054842`, S3E21 `tt1054843`, S3E24 `tt1385195`, S3E25 `tt1394706`, S4E1 `tt1486301`, S4E2 `tt1508490`, S4E3 `tt1510011`, S4E4 `tt1510012`, S4E5 `tt1510013`, S4E6 `tt1510014`, S4E7 `tt1510015`, S4E8 `tt1510016`, S4E10 `tt1510003`, S4E11 `tt1510004`, S4E12 `tt1510005`, S4E13 `tt1510006`, S4E14 `tt1510007`, S4E15 `tt1510008`, S4E16 `tt1510009`, S4E17 `tt1510010`, S4E18 `tt1582860`.

**Procedure, for each work in turn:** read the dossier, the enrichment and the fact coding; run the sheet's decision key for each conflict on the genetic thread; write `<imdb_id>.conflicts.json` exactly in the format of `conflicts_format.md` (valid JSON, no null, every participant id and action `order` one that exists in that work's fact coding); check that it parses and that every reference exists (a short script in your scratch folder is fine). Note the minutes the work took.

**Write**, in `runs/codification/trial100/heroes_split/conflicts/heroes-conf-C-c2/` only:
- one `<imdb_id>.conflicts.json` per work;
- `feedback.md`: (a) where the sheet was unclear, missing something, or forced a choice you were unsure of (cite the sheet's rule numbers and the works); (b) where the fact coding lacked an act or participant you needed (work, what, and how you coded around it); (c) minutes per work.

Helper files only in `runs/codification/trial100/heroes_split/conflicts/heroes-conf-C-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 200 words: works coded, entries per work, and the three hardest calls.
