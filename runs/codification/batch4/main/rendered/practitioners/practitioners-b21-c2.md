You are practitioner coder practitioners-b21-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0213327 — Andromeda — dossier `works/dossiers/tt0213327.md`; enrichment `works/dossiers/tt0213327.enrichment.md`
    DH (Dylan Hunt; authority, operative; units: Ep 4.14 "The Others")
    TY (Tyr Anasazi; operative; units: The reincarnated Progenitor)
    HR (Seamus Harper; engineer; units: Ep 3.14 "The Right Horse", Ep 5.3 "Phear Phactor Phenom")
    RB (Rev Bem; scientist; units: Ep 1.5 "Double Helix", Ep 1.18 "The Devil Take the Hindmost", Ep 2.8 "Home Fires", Genetic purity: Genites and Templars)
    TG (Trance Gemini; clinician; units: Ep 1.15 "Forced Perspective", Ep 3.14 "The Right Horse", Ep 4.14 "The Others", The mother of the Nietzscheans)
    DR (Drago Museveni / Peter; scientist, authority; units: Ep 1.5 "Double Helix", The mother of the Nietzscheans)
    OL (Olma; authority; units: Ep 1.5 "Double Helix", The reincarnated Progenitor)
    WA (the Warden; authority; units: Ep 1.9 "A Rose in the Ashes")
    PD (the Perseid doctor; clinician; units: The reincarnated Progenitor)
    VE (Venetri, the Great Compass; authority, engineer; units: Ep 1.15 "Forced Perspective")
    TI (Tiama; operative; units: Ep 1.18 "The Devil Take the Hindmost")
    GO (Armsmaster Desmond Gorice; authority, operative; units: Genetic purity: Genites and Templars)
    PT (the Patriarch / Constanza Stark; authority, operative; units: Genetic purity: Genites and Templars)
    AL (Able Ladrone; lay; units: Ep 3.14 "The Right Horse")
    RS (the disgruntled Technocore researcher; scientist; units: Ep 3.14 "The Right Horse")
    MK (Marika; scientist, authority; units: Ep 5.3 "Phear Phactor Phenom")
    - settled storylines (units): Ep 1.5 "Double Helix" (episode: tt0512235); Ep 1.9 "A Rose in the Ashes" (episode: tt0512215); The reincarnated Progenitor (arc: tt0512256, tt0512310, tt0512246, tt0512312, tt0512233, tt0512231, tt0512265, tt0512302); Ep 1.15 "Forced Perspective" (episode: tt0512242); Ep 1.18 "The Devil Take the Hindmost" (episode: tt0512271); Ep 2.8 "Home Fires" (episode: tt0512245); Genetic purity: Genites and Templars (arc: tt0512246, tt0512309, tt0512217); Ep 3.14 "The Right Horse" (episode: tt0512288); Ep 4.14 "The Others" (episode: tt0512285); Ep 5.3 "Phear Phactor Phenom" (episode: tt0512260); The mother of the Nietzscheans (arc: tt0512264, tt0512255, tt0512259, tt0512257, tt0512277)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b21-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b21-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
