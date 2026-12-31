You are practitioner coder practitioners-b27-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt3843168 — Z Nation — dossier `works/dossiers/tt3843168.md`; enrichment `works/dossiers/tt3843168.enrichment.md`
    MU (Alvin Murphy; lay; units: Murphy's blood)
    ME (Dr. Marilyn Merch; scientist, clinician; units: Murphy's blood)
    KU (Dr. Walter Kurian; scientist; units: Murphy's blood)
    SM (Sun Mei; scientist, clinician; units: Murphy's blood, Lucy)
    DO (Doc; clinician; units: Lucy)
    DY (Brendon Doyle; scientist; units: Murphy's blood)
    CO (Dean Madeline, the Collector; lay; units: Murphy's blood)
    RD (Red; operative; units: Murphy's blood)
    FO (the Founder of Zona; authority, scientist; units: Zona and the Reset, S3E1 "No Mercy")
    HT (Dr. Harold Teller; scientist, clinician, authority; units: Zona and the Reset, S3E1 "No Mercy")
    ST (Dr. Sarah Teller; scientist; units: S3E1 "No Mercy")
    CR (President Jane Carlson; authority; units: Zona and the Reset)
    CL (Dr. Caligari; scientist; units: S4E6 "Back From the Undead": Dr. Caligari's grafts)
    CB (Charles "Charlie" Bleaker; scientist; units: S4E6 "Back From the Undead": Dr. Caligari's grafts)
    - settled storylines (units): Murphy's blood (arc: tt3998408, tt4018366, tt4116866, tt4714792, tt4777216, tt4851412, tt4971230, tt5836836, tt5810494, tt5891620, tt5920046, tt5950480, tt6006894, tt8865730, tt8865734, tt8902704); Lucy (arc: tt4807786, tt4777216, tt5891620, tt5920046, tt5950480, tt6006894, tt6286768, tt6581568); Zona and the Reset (arc: tt6286768, tt7440588, tt7440606); S3E1 "No Mercy" (episode: tt5182374); S4E6 "Back From the Undead": Dr. Caligari's grafts (episode: tt6581568)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b27-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b27-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
