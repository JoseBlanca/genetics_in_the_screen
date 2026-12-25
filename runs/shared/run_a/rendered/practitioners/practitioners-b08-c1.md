You are practitioner coder practitioners-b08-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_a/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt0330251 — The L Word — dossier `runs/shared/run_a/dossiers/tt0330251.md`; enrichment `runs/shared/run_a/dossiers/tt0330251.enrichment.md`
    BE (Bette Porter; lay; fields: reproductive; units: First pregnancy)
    TI (Tina Kennard; lay; fields: reproductive; units: First pregnancy, Second pregnancy)
    DR (the doctor of the insemination; clinician; fields: reproductive; units: First pregnancy)
    DW (Dr. Wilson, Tina's gynaecologist; clinician; fields: medical; units: First pregnancy)
    DF (Dan Foxworthy; clinician; fields: psychological; units: Couples and group therapy)
    DV (Davina; clinician; fields: medical; units: Second pregnancy)
    - of this series, only the episodes that have a dossier are coded
    - fields: First pregnancy: genetic (mention), reproductive (central), medical (relevant); Couples and group therapy: psychological (central); Second pregnancy: reproductive (central), medical (relevant)
    - settled storylines (units): First pregnancy (arc: tt0623889, tt0623867, tt0623869, tt0623864, tt0623881, tt0623875, tt0623886); Couples and group therapy (arc: tt0623889, tt0623875); Second pregnancy (arc: tt0623870, tt0623861, tt0623878, tt0623857, tt0623859, tt0623887, tt0623858)

**Write**, in `runs/shared/run_a/practitioners/practitioners-b08-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_a/practitioners/practitioners-b08-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
