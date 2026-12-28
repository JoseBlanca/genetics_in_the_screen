You are practitioner coder practitioners-b22-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt1043813 — Titans — dossier `runs/shared/run_l/dossiers/tt1043813.md`; enrichment `runs/shared/run_l/dossiers/tt1043813.enrichment.md`
    CAU (Dr. Niles Caulder, the Chief; clinician, scientist; fields: genetic, medical, medical_research; units: Caulder)
    GAR (Gar Logan, Beast Boy; lay; fields: genetic; units: S4 Ep 5 "Inside Man")
    MYE (Dr. Myers; scientist; fields: genetic, medical_research; units: Caulder)
    DOC (the asylum doctor; clinician, authority; fields: psychiatric; units: Ep 7 "Asylum")
    TEC (the asylum technician; clinician; fields: medical_research; units: Ep 7 "Asylum")
    ADA (Dr. Adamson, the Messenger; authority; fields: medical_research, psychiatric; units: Ep 7 "Asylum")
    CON (Conner Kent, Subject 13; lay; fields: genetic; units: S4 Ep 3 "Jinx")
    EVE (Dr. Eve Watson; scientist; fields: genetic, medical; units: Conner and Cadmus)
    LEX (Lex Luthor; scientist, authority; fields: genetic, psychiatric; units: Conner and Cadmus)
    MER (Mercy Graves; operative, authority; fields: genetic, psychiatric; units: Conner and Cadmus)
    WAL (Walter Hawn; authority; fields: genetic, psychiatric; units: Conner and Cadmus)
    JAS (Jason Todd, Robin, later Red Hood; operative; fields: medical_research; units: Crane)
    FRA (the Cadmus scientist who plays Rachel; scientist; fields: psychiatric; units: Conner and Cadmus)
    CRA (Dr. Jonathan Crane; scientist; fields: medical_research; units: Crane)
    LES (Dr. Leslie Thompkins; clinician; fields: psychological; units: Crane)
    BER (Bernard Fitzmartin; scientist, authority; fields: genetic, medical; units: S4 Ep 3 "Jinx", S4 Ep 5 "Inside Man")
    - fields: Caulder: genetic (relevant), medical (relevant), medical_research (central); Ep 7 "Asylum": medical_research (relevant), psychiatric (relevant); Conner and Cadmus: genetic (central), medical (relevant), medical_research (mention), psychiatric (central); Slade: genetic (relevant), medical_research (relevant); Crane: genetic (mention), medical (mention), medical_research (central), psychiatric (mention), psychological (relevant), mind_not_stated (mention); S3 Ep 3 "Hank & Dove": medical (relevant); S4 Ep 3 "Jinx": genetic (relevant); S4 Ep 5 "Inside Man": genetic (relevant), medical (central); S4 Ep 12 "Titans Forever": medical (relevant), medical_research (mention)
    - settled storylines (units): Caulder (arc: tt7342436, tt23221718); Ep 7 "Asylum" (episode: tt7342442); Conner and Cadmus (arc: tt9225720, tt9225722, tt9225728, tt9225730, tt9225734, tt10883300, tt15698938); Slade (arc: tt9225724, tt9225730, tt9225734, tt10883300); Crane (arc: tt11265782, tt13851778, tt14135952, tt14094034, tt14135956, tt14795422); S3 Ep 3 "Hank & Dove" (episode: tt13606778); S4 Ep 3 "Jinx" (episode: tt22640478); S4 Ep 5 "Inside Man" (episode: tt22640484); S4 Ep 12 "Titans Forever" (episode: tt23221722)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b22-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b22-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
