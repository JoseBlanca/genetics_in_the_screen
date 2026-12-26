You are practitioner coder practitioners-b07-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0280593 — Blue Demon: El Demonio Azul — dossier `runs/shared/run_h/dossiers/tt0280593.md`; enrichment `runs/shared/run_h/dossiers/tt0280593.enrichment.md`
    SA (Fernando Salgarol; scientist; fields: medical_research)
    AS (Salgarol's assistant; scientist; fields: none)
    CA (Professor Lauro Carral; scientist; fields: medical_research)
    GR (Dr. Gruber; scientist, investigator; fields: none)
    RA (the doctor, Rafael; clinician; fields: none)
    - fields: genetic (mention), medical_research (central)
- tt0345177 — Ek Doctor Ki Maut — dossier `runs/shared/run_h/dossiers/tt0345177.md`; enrichment `runs/shared/run_h/dossiers/tt0345177.enrichment.md`
    DR (Dr. Dipankar Roy; clinician, scientist; fields: medical_research)
    AL (Altman; scientist; fields: medical_research)
    KU (Dr. Kundu; scientist; fields: medical_research)
    RC (Dr. Ramanand Chatterjee; clinician, authority; fields: none)
    EB (Dr. Emily Bernard; scientist; fields: medical_research)
    - fields: genetic (mention), medical (mention), medical_research (central)
- tt0407696 — Creature of the Walking Dead — dossier `runs/shared/run_h/dossiers/tt0407696.md`; enrichment `runs/shared/run_h/dossiers/tt0407696.enrichment.md`
    MA (Dr. John Malthus; clinician, scientist; fields: medical_research)
    GS (the grandson (Martin); clinician, scientist; fields: medical_research)
    CB (Dr. Clinton Bernard; clinician; fields: none)
    - fields: medical (mention), medical_research (central)
- tt0442896 — Absolut — dossier `runs/shared/run_h/dossiers/tt0442896.md`; enrichment `runs/shared/run_h/dossiers/tt0442896.enrichment.md`
    KO (Dr. König; clinician, scientist, authority; fields: medical, medical_research)
    TA (Dr. Sacha Tarkova; clinician, scientist; fields: medical, medical_research, psychiatric)
    DI (the intensive-care doctor; clinician; fields: medical)
    - fields: medical (relevant), medical_research (central), psychiatric (relevant)
- tt0480249 — I Am Legend — dossier `runs/shared/run_h/dossiers/tt0480249.md`; enrichment `runs/shared/run_h/dossiers/tt0480249.enrichment.md`
    KR (Dr. Alice Krippin; scientist, clinician; fields: genetic, medical, medical_research)
    NV (Dr. Robert Neville; scientist, clinician, authority; fields: medical, medical_research, veterinary)
    - fields: genetic (central), medical (relevant), medical_research (central), veterinary (relevant)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b07-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b07-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
