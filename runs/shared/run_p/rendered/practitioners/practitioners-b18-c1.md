You are practitioner coder practitioners-b18-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt4881806 — Jurassic World: Fallen Kingdom — dossier `runs/shared/run_p/dossiers/tt4881806.md`; enrichment `runs/shared/run_p/dossiers/tt4881806.enrichment.md`
    HA (John Hammond; authority; fields: genetic)
    LO (Sir Benjamin Lockwood; authority; fields: genetic, nature_practice)
    WU (Dr. Henry Wu; scientist; fields: genetic)
    MI (Eli Mills; authority; fields: genetic, nature_practice)
    MA (Dr. Ian Malcolm; scientist; fields: none)
    CL (Claire Dearing; authority; fields: nature_practice)
    OW (Owen Grady; scientist; fields: nature_study, nature_practice)
    ZI (Zia Rodriguez; clinician; fields: veterinary, nature_practice)
    FR (Franklin Webb; engineer; fields: nature_practice)
    - fields: genetic (central), medical (mention), veterinary (relevant), nature_study (relevant), nature_practice (relevant)
- tt5158522 — The Levelling — dossier `runs/shared/run_p/dossiers/tt5158522.md`; enrichment `runs/shared/run_p/dossiers/tt5158522.enrichment.md`
    CL (Clover Catto; clinician; fields: veterinary, nature_practice)
    AB (Aubrey Catto; lay; fields: nature_practice)
    HA (Harry Catto; lay; fields: nature_practice)
    JA (James; lay; fields: nature_practice)
    - fields: veterinary (relevant), nature_practice (relevant)
- tt5774054 — Dolphin Kick — dossier `runs/shared/run_p/dossiers/tt5774054.md`; enrichment `runs/shared/run_p/dossiers/tt5774054.enrichment.md`
    SK (Skylar; lay; fields: nature_practice)
    LU (Luke; lay; fields: nature_practice)
    CT (Clint; lay; fields: nature_practice)
    NO (Nova; scientist; fields: nature_study, nature_practice)
    JL (Jalen; scientist; fields: nature_study, nature_practice)
    HS (Hansen; scientist; fields: nature_study, nature_practice)
    SD (Sydney; scientist; fields: nature_study, nature_practice)
    SI (Simmons; scientist; fields: nature_study)
    - fields: nature_study (relevant), nature_practice (central)
- tt6107914 — Cut & Dried — dossier `runs/shared/run_p/dossiers/tt6107914.md`; enrichment `runs/shared/run_p/dossiers/tt6107914.enrichment.md`
    GE (Geoff; lay; fields: nature_practice)
    PH (Phil; lay; fields: nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), nature_practice (relevant)
- tt7473084 — All About Eve — dossier `runs/shared/run_p/dossiers/tt7473084.md`; enrichment `runs/shared/run_p/dossiers/tt7473084.enrichment.md`
    EV (Eve Chambers (Evelyn Wright, 'Gemini'); operative; fields: genetic, nature_practice)
    AL (Alice Wright; clinician; fields: none)
    SI (Maximillion Silver; authority; fields: genetic, medical, medical_research)
    DR (Alice's doctor; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant), medical_research (relevant), nature_practice (central)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b18-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b18-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
