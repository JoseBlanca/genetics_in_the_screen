You are practitioner coder practitioners-b20-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt0318913 — Teenage Mutant Ninja Turtles — dossier `runs/shared/run_l/dossiers/tt0318913.md`; enrichment `runs/shared/run_l/dossiers/tt0318913.enrichment.md`
    DO (Donatello; scientist, engineer, clinician; fields: genetic, medical, medical_research; units: Underground, Ep S1E19 "Tales of Leo", Ep S1E20 "The Monster Hunter", Shredder clones, Bishop's super soldiers, Ep S4E3 "Sons of the Silent Age", Outbreak, Gene seeds of Sh'Okanabo, Dark Turtles)
    LH (Leatherhead; scientist, engineer, clinician; fields: genetic, medical, medical_research; units: Bishop's super soldiers, Outbreak)
    SH (the Shredder (Ch'rell, an Utrom); authority, operative; fields: genetic, medical_research; units: Underground, Film "Turtles Forever")
    QU (Quarry (Sydney); lay; fields: genetic; units: Underground)
    EN (the Entity; clinician, authority; fields: genetic, medical; units: Underground)
    ST (Baxter Stockman; scientist, engineer, clinician; fields: genetic, medical, medical_research; units: Ep S1E19 "Tales of Leo", Outbreak, Clone bodies)
    BI (Agent John Bishop, later President Bishop; scientist, authority, operative; fields: genetic, medical, medical_research; units: Bishop's super soldiers, Outbreak, Clone bodies, Gene seeds of Sh'Okanabo)
    FI (Dr. Abigail Finn; scientist; fields: nature_study; units: Ep S1E20 "The Monster Hunter")
    PA (Parker, Finn's assistant; lay; fields: nature_study; units: Ep S1E20 "The Monster Hunter")
    HE (the master healer of the Battle Nexus; clinician; fields: medical; units: Ep S2E25 "The Big Brawl, Part 3")
    US (Usagi; operative, clinician; fields: medical; units: Ep S2E25 "The Big Brawl, Part 3")
    HC (Professor Honeycutt, the Fugitoid; scientist, engineer; fields: none; units: Bishop's super soldiers)
    KA (Karai; operative, authority; fields: genetic; units: Film "Turtles Forever")
    SO (Sh'Okanabo; scientist, authority; fields: genetic; units: Gene seeds of Sh'Okanabo, Dark Turtles)
    CO (Cody Jones; scientist, engineer, clinician; fields: genetic, medical; units: Gene seeds of Sh'Okanabo, Dark Turtles)
    - fields: Underground: genetic (central), medical (relevant), medical_research (relevant); Ep S1E19 "Tales of Leo": genetic (relevant), medical (relevant); Ep S1E20 "The Monster Hunter": nature_study (central); Shredder clones: genetic (relevant), medical (mention); Ep S2E25 "The Big Brawl, Part 3": medical (relevant); Bishop's super soldiers: genetic (central), medical (mention), medical_research (central); Ep S4E3 "Sons of the Silent Age": medical (relevant); Outbreak: genetic (central), medical (central), medical_research (relevant); Clone bodies: genetic (central), medical (relevant), medical_research (relevant); Gene seeds of Sh'Okanabo: genetic (central), medical (relevant), medical_research (mention); Dark Turtles: genetic (central), medical (relevant); Film "Turtles Forever": genetic (relevant)
    - settled storylines (units): Underground (arc: tt0719094, tt0719095, tt0719096, tt0719102); Ep S1E19 "Tales of Leo" (episode: tt0888981); Ep S1E20 "The Monster Hunter" (episode: tt0888982); Shredder clones (arc: tt0719099, tt0719100); Ep S2E25 "The Big Brawl, Part 3" (episode: tt0719074); Bishop's super soldiers (arc: tt0719135, tt0719136, tt0719087, tt0719076, tt0719079); Ep S4E3 "Sons of the Silent Age" (episode: tt0719112); Outbreak (arc: tt0898044, tt0765997, tt0883288, tt0782628, tt0895626, tt0895627); Clone bodies (arc: tt0765997, tt0883288, tt0782628, tt1117469); Gene seeds of Sh'Okanabo (arc: tt0893252, tt0913895, tt1270235); Dark Turtles (arc: tt0893252, tt0982609, tt1270233); Film "Turtles Forever" (episode: tt38607298)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b20-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b20-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
