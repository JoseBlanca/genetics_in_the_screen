You are practitioner coder practitioners-b08-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0484273 — The Dark Hour — dossier `runs/shared/run_h/dossiers/tt0484273.md`; enrichment `runs/shared/run_h/dossiers/tt0484273.enrichment.md`
    
    - fields: genetic (relevant), medical (mention), medical_research (mention)
- tt0557327 — The Whole Truth — dossier `runs/shared/run_h/dossiers/tt0557327.md`; enrichment `runs/shared/run_h/dossiers/tt0557327.enrichment.md`
    
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), medical_research (central)
- tt0585506 — The Super Scouts: Part II — dossier `runs/shared/run_h/dossiers/tt0585506.md`; enrichment `runs/shared/run_h/dossiers/tt0585506.enrichment.md`
    SP (Dr. Spencer; clinician; fields: medical)
    VA (Nurse Valerie; clinician; fields: medical)
    ZE (Dr. Zee; scientist, engineer; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt0608444 — Code 3 — dossier `runs/shared/run_h/dossiers/tt0608444.md`; enrichment `runs/shared/run_h/dossiers/tt0608444.enrichment.md`
    JB (Dr. Jan Bennett; clinician; fields: medical)
    RB (Dr. Elliott Rabb; clinician; fields: medical)
    LO (Vincent Lockwood; authority; fields: medical)
    JN (Dr. Todd Jones; clinician; fields: medical)
    SN (Dr. Stanton; clinician; fields: medical)
    PD (the paramedic; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt0620034 — Buy Curious — dossier `runs/shared/run_h/dossiers/tt0620034.md`; enrichment `runs/shared/run_h/dossiers/tt0620034.enrichment.md`
    AR (Arthur Spooner; lay; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), medical_research (relevant)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b08-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b08-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
