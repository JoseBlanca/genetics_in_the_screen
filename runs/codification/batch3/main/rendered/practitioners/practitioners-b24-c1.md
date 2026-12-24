You are practitioner coder practitioners-b24-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0965394 — Sanctuary — dossier `works/dossiers/tt0965394.md`; enrichment `works/dossiers/tt0965394.enrichment.md`
    MAG (Dr. Helen Magnus; scientist, clinician, authority; units: Alexei, Ep S1E4 "Folding Man", Tesla's vampires, Ep S1E8 "Edward", Cabal, Lycans, Ep S3E14 "Metamorphosis", Hollow Earth insurgents)
    TES (Nikola Tesla; scientist, engineer; units: Tesla's vampires, Cabal, Hollow Earth insurgents)
    DRU (John Druitt; lay; units: Tesla's vampires)
    WAT (Dr. James Watson; scientist, investigator, authority; units: Tesla's vampires, Cabal)
    GRI (Nigel Griffin; lay; units: Tesla's vampires)
    WIL (Dr. Will Zimmerman; clinician, investigator; units: Alexei, Ep S1E4 "Folding Man", Ep S1E8 "Edward", Cabal, Lycans, Ep S3E14 "Metamorphosis", Hollow Earth insurgents)
    DEC (Declan MacRae; authority, clinician; units: Lycans, Hollow Earth insurgents)
    CHA (Chad Spencer; lay; units: Tesla's vampires)
    DAR (Darrin Wilson; lay; units: Tesla's vampires)
    AFI (Queen Afina; authority; units: Tesla's vampires)
    WHI (Dana Whitcomb; authority; units: Cabal)
    CDO (the Cabal Doctor; clinician, scientist; units: Cabal)
    CSC (the Cabal Scientist; scientist; units: Cabal)
    PER (Peralta; operative; units: Cabal)
    GRE (Dr. Gregory Magnus; scientist, clinician; units: Cabal)
    LIL (Dr. Lillian Myers; clinician, authority; units: Lycans)
    ERI (Erika Myers; clinician; units: Lycans)
    GOO (Gooban; scientist; units: Ep S3E14 "Metamorphosis")
    CAL (Caleb; authority; units: Hollow Earth insurgents)
    - settled storylines (units): Alexei (arc: tt1179688, tt1179693); Ep S1E4 "Folding Man" (episode: tt1179695); Tesla's vampires (arc: tt1179698, tt1456772, tt1721660, tt1751629); Ep S1E8 "Edward" (episode: tt1179699); Cabal (arc: tt1179689, tt1179691, tt1179692, tt1413448, tt1428553, tt1428744); Lycans (arc: tt1721662, tt2005937); Ep S3E14 "Metamorphosis" (episode: tt1751627); Hollow Earth insurgents (arc: tt2089351, tt2141301)

**Write**, in `runs/codification/batch3/main/practitioners/practitioners-b24-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch3/main/practitioners/practitioners-b24-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
