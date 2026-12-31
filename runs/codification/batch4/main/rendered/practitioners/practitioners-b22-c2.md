You are practitioner coder practitioners-b22-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0285331 — 24 — dossier `works/dossiers/tt0285331.md`; enrichment `works/dossiers/tt0285331.enrichment.md`
    TA (Tony Almeida; operative, authority; units: Prion variant)
    MC (Dr. Sunny Macer; scientist, clinician, authority; units: Cordilla virus, Prion variant)
    AL (Marcus Alvers; scientist; units: Cordilla virus)
    SA (Stephen Saunders; operative; units: Cordilla virus)
    RB (Arthur Rabens; operative; units: Cordilla virus)
    HO (Jonas Hodges; authority; units: Prion variant)
    CH (Tom Chapman; scientist; units: Prion variant)
    WI (Alan Wilson; authority; units: Prion variant)
    CB (Cara Bowden; operative; units: Prion variant)
    JU (General Juma; authority, operative; units: Prion variant)
    LA (Ben Landry; scientist, authority; units: Prion variant)
    LV (the conspirators' biochemist (Dr. Levinson); scientist; units: Prion variant)
    - settled storylines (units): Cordilla virus (arc: tt0502216, tt0502218, tt0502221, tt0502223, tt0502214); Prion variant (arc: tt1091242, tt1091243, tt1091244, tt1091250, tt1091251)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b22-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b22-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
