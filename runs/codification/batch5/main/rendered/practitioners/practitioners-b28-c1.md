You are practitioner coder practitioners-b28-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt5296406 — Designated Survivor — dossier `works/dossiers/tt5296406.md`; enrichment `works/dossiers/tt5296406.enrichment.md`
    MO (Wouter Momberg; scientist; units: The engineered flu)
    MY (Dr. Eli Mays; scientist; units: The engineered flu)
    FE (Nolan Fein; scientist; units: The engineered flu)
    CR (Crawford; engineer, scientist; units: The engineered flu)
    BR (Phil Brunton; lay; units: The engineered flu)
    DE (Garrett Detwiler; authority; units: The engineered flu)
    DM (Dr. Mouray; clinician; units: The engineered flu)
    MX (Davis Marlowe; scientist; units: The engineered flu)
    RS (the researcher at Oxford, Mississippi; scientist; units: The engineered flu)
    RI (Riya; lay; units: Seth's donor-conceived daughter)
    LZ (Lorraine Zimmer; lay; units: Moss and the Alzheimer's gene)
    - settled storylines (units): The engineered flu (arc: tt8962246, tt8962248, tt8962250, tt8962252, tt8962254, tt8962256, tt8962260, tt8962262, tt8962264); Ep S1E8 "The Results" (episode: tt6136690); Seth's donor-conceived daughter (arc: tt8962246, tt8962248, tt8962250, tt8962252, tt8962262, tt8962264); Moss and the Alzheimer's gene (arc: tt8962248, tt8962264)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b28-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b28-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
