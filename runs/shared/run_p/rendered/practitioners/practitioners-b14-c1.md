You are practitioner coder practitioners-b14-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt15137876 — Beckenrand Sheriff — dossier `runs/shared/run_p/dossiers/tt15137876.md`; enrichment `runs/shared/run_p/dossiers/tt15137876.enrichment.md`
    KA (Karl Kruse; lay; fields: nature_practice)
    RI (Dr. Raimund Rieger; scientist, authority; fields: nature_study, nature_practice)
    - fields: medical (mention), nature_study (relevant), nature_practice (relevant)
- tt15423134 — And Then Come the Nightjars — dossier `runs/shared/run_p/dossiers/tt15423134.md`; enrichment `runs/shared/run_p/dossiers/tt15423134.enrichment.md`
    MI (Michael; lay; fields: nature_practice)
    JE (Jeffrey Crawford; clinician; fields: veterinary, nature_practice)
    - fields: medical (mention), veterinary (central), nature_practice (central)
- tt15702184 — Episode #1.12 — dossier `runs/shared/run_p/dossiers/tt15702184.md`; enrichment `runs/shared/run_p/dossiers/tt15702184.enrichment.md`
    FC (Chang Fu-chi; authority; fields: nature_practice)
    SM (Shan-mei; lay; fields: nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_practice (relevant)
- tt15909030 — Andromeda — dossier `runs/shared/run_p/dossiers/tt15909030.md`; enrichment `runs/shared/run_p/dossiers/tt15909030.enrichment.md`
    AI (Aiden Crawford; lay; fields: nature_study)
    WC (Will Crawford; scientist, operative; fields: medical_research, nature_study, nature_practice)
    SR (Susan Ramirez; scientist, operative; fields: nature_study, nature_practice)
    JS (Joseph Sharp; operative, scientist; fields: medical_research, nature_study)
    RM (Robert McGrady; operative, scientist; fields: medical_research)
    DR (the Director; authority; fields: medical_research)
    RB (Rebecca; clinician; fields: psychiatric)
    - fields: genetic (mention), medical (mention), medical_research (central), psychiatric (relevant), nature_study (relevant), nature_practice (relevant)
- tt1623013 — Vacation with Derek — dossier `runs/shared/run_p/dossiers/tt1623013.md`; enrichment `runs/shared/run_p/dossiers/tt1623013.enrichment.md`
    LI (Lizzie McDonald; lay; fields: nature_study, nature_practice)
    MV (Marti Venturi; lay; fields: nature_study)
    OS (Oscar; lay; fields: nature_study)
    GE (George Venturi; legal; fields: nature_practice)
    AD (Arthur Dunbarton; lay; fields: nature_study)
    - fields: medical (mention), nature_study (relevant), nature_practice (relevant)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b14-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b14-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
