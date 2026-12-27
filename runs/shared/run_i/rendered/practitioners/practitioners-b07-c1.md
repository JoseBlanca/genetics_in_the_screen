You are practitioner coder practitioners-b07-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0166593 — The Elephant Man — dossier `runs/shared/run_i/dossiers/tt0166593.md`; enrichment `runs/shared/run_i/dossiers/tt0166593.enrichment.md`
    TR (Frederick Treves; clinician, scientist; fields: medical, medical_research)
    GO (Carr Gomm; authority; fields: medical)
    SA (Miss Sandwich; clinician; fields: medical)
    - fields: medical (central), medical_research (relevant), psychiatric (mention)
- tt0183355 — Killing Moon — dossier `runs/shared/run_i/dossiers/tt0183355.md`; enrichment `runs/shared/run_i/dossiers/tt0183355.enrichment.md`
    MZ (Menzies; scientist; fields: genetic, medical_research)
    YA (Dr. Robert Yamada; clinician; fields: medical, medical_research)
    CH (Dr. Laura Chadwick; scientist; fields: medical_research)
    CO (Frank Conroy; authority; fields: genetic)
    - fields: genetic (central), medical (relevant), medical_research (relevant), psychiatric (mention)
- tt0251075 — Evolution — dossier `runs/shared/run_i/dossiers/tt0251075.md`; enrichment `runs/shared/run_i/dossiers/tt0251075.enrichment.md`
    IK (Dr Ira Kane; scientist; fields: genetic, medical_research)
    HB (Harry Block; scientist; fields: genetic)
    AR (Dr Allison Reed; scientist; fields: none)
    WO (General Russell Woodman; authority, operative; fields: genetic)
    - fields: genetic (relevant), medical (mention), medical_research (relevant)
- tt0265198 — Gangland — dossier `runs/shared/run_i/dossiers/tt0265198.md`; enrichment `runs/shared/run_i/dossiers/tt0265198.enrichment.md`
    AD (Dr. Adams; scientist; fields: medical_research)
    LU (Lucifer; authority; fields: genetic, medical_research)
    AL (Alexis; lay, operative; fields: genetic)
    JA (Jared; operative; fields: genetic)
    DE (Derek; operative; fields: genetic)
    - fields: genetic (relevant), medical (mention), medical_research (central)
- tt0275501 — The Mark of Satan — dossier `runs/shared/run_i/dossiers/tt0275501.md`; enrichment `runs/shared/run_i/dossiers/tt0275501.enrichment.md`
    SU (the surgeon; clinician; fields: medical)
    DM (Dr Manders; clinician; fields: psychiatric)
    DD (the doctor who discharges Edwyn; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical (relevant), medical_research (mention), psychiatric (relevant)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b07-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b07-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
