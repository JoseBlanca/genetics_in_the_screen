You are practitioner coder practitioners-b05-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_a/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt1720189 — The Lost Episode — dossier `runs/shared/run_a/dossiers/tt1720189.md`; enrichment `runs/shared/run_a/dossiers/tt1720189.enrichment.md`
    DD (Dr. Death; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (relevant)
- tt1726378 — Massage Therapy — dossier `runs/shared/run_a/dossiers/tt1726378.md`; enrichment `runs/shared/run_a/dossiers/tt1726378.enrichment.md`
    HO (Gregory House; clinician; fields: medical, psychiatric)
    CH (Robert Chase; clinician; fields: medical)
    FO (Eric Foreman; clinician; fields: medical)
    TA (Chris Taub; clinician; fields: medical)
    BE (Kelly Benedict; clinician; fields: medical, psychiatric)
    TD (the patient's doctor in Trenton; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central), psychiatric (central)
- tt1743847 — Slow Night, So Long — dossier `runs/shared/run_a/dossiers/tt1743847.md`; enrichment `runs/shared/run_a/dossiers/tt1743847.enrichment.md`
    ME (Meredith Grey; clinician; fields: medical)
    AL (Alex Karev; clinician; fields: medical)
    ST (Robert Stark; clinician; fields: medical)
    LX (Lexie Grey; clinician; fields: medical)
    JA (Jackson Avery; clinician; fields: medical)
    OW (Owen Hunt; clinician; fields: medical)
    AP (April Kepner; clinician; fields: medical)
    WE (Richard Webber, the chief; clinician, authority; fields: medical)
    MO (Lindsay McNeil, Drew's mother; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt1985176 — Perfect Baby — dossier `runs/shared/run_a/dossiers/tt1985176.md`; enrichment `runs/shared/run_a/dossiers/tt1985176.enrichment.md`
    EM (Emma; lay; fields: reproductive)
    - fields: reproductive (central)
- tt27411207 — Queen Elizabeth — dossier `runs/shared/run_a/dossiers/tt27411207.md`; enrichment `runs/shared/run_a/dossiers/tt27411207.enrichment.md`
    SK (Dr. Shanti Krishna; clinician; fields: medical)
    VY (Dr. Vyshakh; clinician; fields: medical)
    - fields: medical (central)

**Write**, in `runs/shared/run_a/practitioners/practitioners-b05-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_a/practitioners/practitioners-b05-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
