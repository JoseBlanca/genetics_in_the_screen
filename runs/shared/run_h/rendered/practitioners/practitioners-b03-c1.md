You are practitioner coder practitioners-b03-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0076361 — Mansion of the Doomed — dossier `runs/shared/run_h/dossiers/tt0076361.md`; enrichment `runs/shared/run_h/dossiers/tt0076361.enrichment.md`
    CH (Dr. Leonard Chaney; clinician, scientist; fields: medical, medical_research)
    KA (Katherine; clinician; fields: medical, medical_research)
    DA (Dr. Dan Bryan; clinician; fields: none)
    AD (the doctor at the accident scene; clinician; fields: none)
    - fields: medical (central), medical_research (central)
- tt0080966 — Joni — dossier `runs/shared/run_h/dossiers/tt0080966.md`; enrichment `runs/shared/run_h/dossiers/tt0080966.enrichment.md`
    SH (Dr. Sherrill; clinician; fields: medical)
    NP (Nurse Pauline Jensen; clinician; fields: medical)
    TH (Dr. Thomson; clinician; fields: medical)
    BA (Barbara; clinician; fields: medical)
    - fields: medical (relevant)
- tt0083863 — Demon Is on the Island — dossier `runs/shared/run_h/dossiers/tt0083863.md`; enrichment `runs/shared/run_h/dossiers/tt0083863.enrichment.md`
    MA (Dr. Gabrielle Martin; clinician; fields: medical)
    MR (Dr. Paul Henry Marshall; clinician, scientist; fields: medical, medical_research)
    GA (Henry Garland; clinician; fields: medical)
    MI (Camille Dubois; clinician; fields: medical)
    - fields: medical (relevant), medical_research (central)
- tt0084673 — Shocktrauma — dossier `runs/shared/run_h/dossiers/tt0084673.md`; enrichment `runs/shared/run_h/dossiers/tt0084673.enrichment.md`
    CW (R Adams Cowley; clinician, scientist, authority; fields: medical, medical_research)
    LZ (Elizabeth "Liz" Scanlan; clinician, scientist; fields: medical, medical_research)
    JI (Jill Jackson; clinician; fields: medical)
    TX (Dr "Tex" Goodnight; clinician; fields: medical)
    MC (Dr McCall; clinician, scientist; fields: medical, medical_research)
    TR (Dr Jordan Tracy; clinician, authority; fields: medical)
    EL (Elton Bates; authority; fields: medical)
    HK (Sam Hooker; authority; fields: medical)
    RD (the passing doctor at the accident; clinician; fields: medical)
    - fields: medical (central), medical_research (relevant)
- tt0086978 — Blind Date — dossier `runs/shared/run_h/dossiers/tt0086978.md`; enrichment `runs/shared/run_h/dossiers/tt0086978.enrichment.md`
    ST (Dr Steiger; clinician, scientist; fields: medical, medical_research)
    - fields: medical (central), medical_research (relevant), psychiatric (mention)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b03-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b03-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
