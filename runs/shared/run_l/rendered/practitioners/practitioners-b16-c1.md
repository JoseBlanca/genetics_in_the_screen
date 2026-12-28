You are practitioner coder practitioners-b16-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt7904182 — Jurassic Thunder — dossier `runs/shared/run_l/dossiers/tt7904182.md`; enrichment `runs/shared/run_l/dossiers/tt7904182.enrichment.md`
    
    - fields: genetic (central)
- tt8198494 — Archie's Weird Mysteries "Monster in the Night" — dossier `runs/shared/run_l/dossiers/tt8198494.md`; enrichment `runs/shared/run_l/dossiers/tt8198494.enrichment.md`
    DI (Dilton; scientist; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central)
- tt9034308 — Patient 001 — dossier `runs/shared/run_l/dossiers/tt9034308.md`; enrichment `runs/shared/run_l/dossiers/tt9034308.enrichment.md`
    JO (Josie; lay; fields: genetic)
    JA (Dr. Alec Jameson; scientist, clinician; fields: genetic)
    FD (the fertility doctor; clinician; fields: none)
    - fields: genetic (central), reproductive (mention), medical (relevant)
- tt9256664 — The Rookie "Free Fall" — dossier `runs/shared/run_l/dossiers/tt9256664.md`; enrichment `runs/shared/run_l/dossiers/tt9256664.enrichment.md`
    T1 (the terrorist who surrenders; operative; fields: genetic)
    T2 (the terrorist on the bus; operative; fields: genetic)
    MO (Dr. Morgan of the CDC; clinician, scientist; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (relevant)
- tt9612136 — Madha — dossier `runs/shared/run_l/dossiers/tt9612136.md`; enrichment `runs/shared/run_l/dossiers/tt9612136.enrichment.md`
    VE (Ravi Verma; authority; fields: medical_research, psychiatric)
    BP (Professor Balasubramaniam; clinician; fields: psychiatric)
    SH (Shiksha; scientist; fields: genetic, reproductive)
    - fields: genetic (central), reproductive (relevant), medical (mention), medical_research (central), psychiatric (central)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b16-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b16-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
