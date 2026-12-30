You are practitioner coder practitioners-b06-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0258967 — The Unsaid — dossier `runs/shared/run_u/dossiers/tt0258967.md`; enrichment `runs/shared/run_u/dossiers/tt0258967.enrichment.md`
    MI (Michael Hunter; clinician, scientist; fields: psychological)
    HQ (Harry Quinlan; clinician; fields: psychological)
    BA (Barbara Wagner; authority; fields: psychological)
    - fields: medical (mention), psychiatric (mention), psychological (central)
- tt0259711 — Vanilla Sky — dossier `runs/shared/run_u/dossiers/tt0259711.md`; enrichment `runs/shared/run_u/dossiers/tt0259711.enrichment.md`
    PO (Dr. Pomeranz; clinician; fields: medical)
    MC (Dr. Curtis McCabe; clinician; fields: psychological)
    RT (Raymond Tooley; scientist, authority; fields: medical)
    RD (Rebecca Dearborn; lay; fields: medical)
    VE (Edmund Ventura; engineer; fields: medical)
    - fields: genetic (mention), medical (central), medical_research (mention), psychological (relevant)
- tt0325655 — The Eye — dossier `runs/shared/run_u/dossiers/tt0325655.md`; enrichment `runs/shared/run_u/dossiers/tt0325655.enrichment.md`
    DL (Dr. Lo, the surgeon; clinician; fields: medical)
    LW (Dr. Lo Wah; clinician; fields: psychological)
    EK (Dr. Eak; clinician; fields: medical)
    - fields: medical (central), psychological (relevant)
- tt0330171 — Control Factor — dossier `runs/shared/run_u/dossiers/tt0330171.md`; enrichment `runs/shared/run_u/dossiers/tt0330171.enrichment.md`
    KA (Karen (Medusa); operative; fields: psychological)
    CO (Trevor Constantine; scientist; fields: medical_research, psychological)
    DI (the Director; authority; fields: medical_research, psychological)
    - fields: medical (mention), medical_research (relevant), psychiatric (mention), psychological (central)
- tt0331013 — Stacked Wood Scraps — dossier `runs/shared/run_u/dossiers/tt0331013.md`; enrichment `runs/shared/run_u/dossiers/tt0331013.enrichment.md`
    TA (Takeda; clinician; fields: psychological)
    - fields: medical (mention), psychological (relevant)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b06-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b06-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
