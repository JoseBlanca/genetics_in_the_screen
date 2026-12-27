You are practitioner coder practitioners-b01-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0031716 — Never Say Die — dossier `runs/shared/run_i/dossiers/tt0031716.md`; enrichment `runs/shared/run_i/dossiers/tt0031716.enrichment.md`
    SC (Dr. Schmidt; clinician; fields: medical)
    CM (the chemist of Bad Gaswasser; clinician; fields: medical)
    - fields: medical (central), medical_research (mention), veterinary (mention)
- tt0046729 — The Atomic Kid — dossier `runs/shared/run_i/dossiers/tt0046729.md`; enrichment `runs/shared/run_i/dossiers/tt0046729.enrichment.md`
    RO (Dr. Rodell; scientist, clinician; fields: medical, medical_research)
    PA (Dr. Edgar Pangborn; scientist, clinician; fields: medical_research)
    AU (Nurse Audrey Nelson; clinician; fields: medical)
    RE (Mr. Reynolds; operative; fields: medical_research)
    MO (Moseley; operative; fields: medical_research)
    - fields: medical (relevant), medical_research (relevant)
- tt0053775 — Doctor in Love — dossier `runs/shared/run_i/dossiers/tt0053775.md`; enrichment `runs/shared/run_i/dossiers/tt0053775.enrichment.md`
    HR (Dr. Richard Hare; clinician; fields: medical)
    SP (Sir Lancelot Spratt; clinician; fields: medical)
    HX (Dr. Hinxman; clinician; fields: medical)
    BU (Dr. Tony Burke; clinician; fields: medical)
    BA (Dr. Nicola Barrington; clinician; fields: medical)
    MR (Professor MacRitchie; scientist; fields: medical_research)
    FL (Dr. Flower; scientist; fields: medical_research)
    MC (Dr. Mincing; scientist; fields: medical_research)
    - fields: genetic (mention), medical (central), medical_research (relevant), mind_not_stated (mention)
- tt0057829 — Intentions of Murder — dossier `runs/shared/run_i/dossiers/tt0057829.md`; enrichment `runs/shared/run_i/dossiers/tt0057829.enrichment.md`
    HP (Hiraoka's doctor; clinician; fields: medical)
    DC (the doctor of the distant clinic; clinician; fields: medical)
    - fields: genetic (mention), medical (relevant)
- tt0062249 — The Sex of Angels — dossier `runs/shared/run_i/dossiers/tt0062249.md`; enrichment `runs/shared/run_i/dossiers/tt0062249.enrichment.md`
    MA (Marco; clinician; fields: medical)
    DR (the man who supplies the morphine; clinician; fields: medical)
    - fields: medical (central)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b01-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
