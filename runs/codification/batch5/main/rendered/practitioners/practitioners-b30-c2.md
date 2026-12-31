You are practitioner coder practitioners-b30-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt7588054 — Roswell, New Mexico — dossier `works/dossiers/tt7588054.md`; enrichment `works/dossiers/tt7588054.enrichment.md`
    LIZ (Liz Ortecho; scientist; units: Ep 1.1 "Pilot", The serum and the antidote, The weapon that targets DNA, Liz's medicine from alien DNA, Max, the Dictator's clone, Shivani, the cure and the mist, Jones's followers and the way to Oasis, Maria's descent and the Caulfield trial)
    MAX (Max Evans; authority, investigator; units: The serum and the antidote)
    ISO (Isobel Evans; lay; units: The serum and the antidote, Jones's followers and the way to Oasis)
    MIC (Michael Guerin; engineer, scientist; units: The weapon that targets DNA, Shivani, the cure and the mist, Ep 1.1 "Pilot", The serum and the antidote, Liz's medicine from alien DNA, Maria's descent and the Caulfield trial, Max, the Dictator's clone, Jones's followers and the way to Oasis)
    KYL (Kyle Valenti; clinician, scientist; units: The serum and the antidote, Jones's followers and the way to Oasis, Ep 1.1 "Pilot", Liz's medicine from alien DNA, Maria's descent and the Caulfield trial, Max, the Dictator's clone, Shivani, the cure and the mist)
    JES (Jesse Manes; authority, operative; units: The weapon that targets DNA)
    FLI (Flint Manes; operative, engineer; units: The weapon that targets DNA)
    CHA (Charlie Cameron; scientist; units: The weapon that targets DNA)
    HEL (Helena Ortecho; lay; units: The weapon that targets DNA)
    NOR (Nora, Michael's mother; engineer, scientist; units: Max, the Dictator's clone, Jones's followers and the way to Oasis, The weapon that targets DNA)
    DIE (Diego; scientist; units: Liz's medicine from alien DNA)
    MAG (Margot Meyerson; scientist, authority; units: Liz's medicine from alien DNA)
    LOU (Louise, Isobel's mother; scientist; units: Max, the Dictator's clone, Maria's descent and the Caulfield trial)
    PAT (Patricia Harris DeLuca; clinician; units: Maria's descent and the Caulfield trial)
    LOC (Dr Lockhart; scientist, clinician; units: Maria's descent and the Caulfield trial)
    JON (Jones, the Dictator; authority; units: Max, the Dictator's clone, Jones's followers and the way to Oasis)
    THE (Theo; scientist; units: Max, the Dictator's clone, Jones's followers and the way to Oasis)
    HEA (Heath Tuchman; scientist; units: Max, the Dictator's clone, Shivani, the cure and the mist)
    TEC (a Deep Sky technician; scientist; units: Max, the Dictator's clone)
    SHV (Shivani Sen; authority; units: Shivani, the cure and the mist, Jones's followers and the way to Oasis)
    ALL (Allie Meyers; scientist; units: Jones's followers and the way to Oasis, Shivani, the cure and the mist)
    CLY (Clyde; operative; units: Shivani, the cure and the mist, Jones's followers and the way to Oasis)
    - settled storylines (units): Ep 1.1 "Pilot" (episode: tt8473540); The serum and the antidote (arc: tt9059974, tt9149020, tt9309880, tt9308344, tt9364380, tt9387230); The weapon that targets DNA (arc: tt9364380, tt9387230, tt10887608, tt11560998, tt11561004, tt11595656); Liz's medicine from alien DNA (arc: tt10887608, tt11251988, tt11560998, tt11561004, tt11595656); Maria's descent and the Caulfield trial (arc: tt11185536, tt11332942, tt11561004, tt11595656); Max, the Dictator's clone (arc: tt11568554, tt13428534, tt13890734, tt13890744, tt13890754, tt13949590, tt13971236, tt13996592, tt14140606, tt14303008, tt14303016, tt14303028); Shivani, the cure and the mist (arc: tt13977658, tt19406000, tt19406088, tt15806690, tt19406132, tt21027880, tt21636148, tt21819180); Jones's followers and the way to Oasis (arc: tt13977658, tt19406000, tt19406030, tt19406088, tt15806690, tt21027880, tt21636148, tt21819180)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b30-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b30-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
