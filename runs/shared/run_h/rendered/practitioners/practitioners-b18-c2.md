You are practitioner coder practitioners-b18-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt5807050 — Lockdown — dossier `runs/shared/run_h/dossiers/tt5807050.md`; enrichment `runs/shared/run_h/dossiers/tt5807050.enrichment.md`
    SAM (Samantha; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt5931390 — I Am Hope — dossier `runs/shared/run_h/dossiers/tt5931390.md`; enrichment `runs/shared/run_h/dossiers/tt5931390.enrichment.md`
    DOC (the doctor; clinician; fields: medical)
    - fields: medical (central)
- tt6155546 — Callisto — dossier `runs/shared/run_h/dossiers/tt6155546.md`; enrichment `runs/shared/run_h/dossiers/tt6155546.enrichment.md`
    KER (Kerry Ketchum; scientist; fields: medical, medical_research)
    WIN (Errol Windemere; scientist, authority; fields: medical, medical_research)
    BUL (Dr. Jason Bull; clinician, legal; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), medical_research (central)
- tt6245644 — Before All Others — dossier `runs/shared/run_h/dossiers/tt6245644.md`; enrichment `runs/shared/run_h/dossiers/tt6245644.enrichment.md`
    RAC (Rachel Whitman; clinician; fields: medical)
    DOC (Dr. Brennan; clinician; fields: medical)
    - fields: medical (relevant)
- tt6385768 — 3 Days with Dad — dossier `runs/shared/run_h/dossiers/tt6385768.md`; enrichment `runs/shared/run_h/dossiers/tt6385768.enrichment.md`
    CHO (Dr. Cho; clinician; fields: medical)
    RAB (Dr. Rabinowitz; clinician; fields: medical)
    GRA (Dr. Clarence Gray; clinician; fields: medical)
    SUS (Susan Deever; clinician; fields: medical)
    DAN (Dr. Daniel Wojowulitz, Susan's husband; clinician; fields: none)
    - fields: medical (central), veterinary (mention)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b18-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b18-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
