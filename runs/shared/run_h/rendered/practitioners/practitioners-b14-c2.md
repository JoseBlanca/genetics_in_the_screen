You are practitioner coder practitioners-b14-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt15528002 — Vinodhaya Sitham — dossier `runs/shared/run_h/dossiers/tt15528002.md`; enrichment `runs/shared/run_h/dossiers/tt15528002.enrichment.md`
    D1 (the doctor at the accident hospital; clinician; fields: medical)
    D2 (Easwari's doctor; clinician; fields: medical)
    - fields: medical (relevant)
- tt16252620 — Out of the mouths of babes oft times come gems. — dossier `runs/shared/run_h/dossiers/tt16252620.md`; enrichment `runs/shared/run_h/dossiers/tt16252620.enrichment.md`
    MT (Mattia; scientist; fields: medical_research)
    DI (the lab director; authority; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical_research (relevant)
- tt1650399 — Denizden Gelen — dossier `runs/shared/run_h/dossiers/tt1650399.md`; enrichment `runs/shared/run_h/dossiers/tt1650399.enrichment.md`
    DO (the hospital doctor (Doctor Ahmet); clinician; fields: medical)
    YA (Yaren; clinician; fields: medical)
    UM (Ümran; clinician; fields: medical)
    DD (the doctor who checks the detainees; clinician; fields: medical)
    - fields: medical (relevant)
- tt19766558 — Zombae — dossier `runs/shared/run_h/dossiers/tt19766558.md`; enrichment `runs/shared/run_h/dossiers/tt19766558.enrichment.md`
    MR (Agent Morse; operative, authority; fields: genetic, medical_research)
    BX (Agent Baxter; operative; fields: genetic, medical_research)
    - fields: genetic (central), medical (mention), medical_research (relevant)
- tt2524674 — Wetlands — dossier `runs/shared/run_h/dossiers/tt2524674.md`; enrichment `runs/shared/run_h/dossiers/tt2524674.enrichment.md`
    NZ (Professor Dr Notz; clinician, authority; fields: medical)
    RO (Robin; clinician; fields: medical)
    VA (Valerie; clinician; fields: medical)
    - fields: genetic (mention), medical (central), medical_research (mention)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b14-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b14-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
