You are practitioner coder practitioners-b15-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt16279390 — Dos estaciones — dossier `runs/shared/run_p/dossiers/tt16279390.md`; enrichment `runs/shared/run_p/dossiers/tt16279390.enrichment.md`
    MG (María García; authority, lay; fields: nature_practice)
    PE (Pepe; lay; fields: nature_practice)
    AE (the agricultural engineer; scientist; fields: nature_practice)
    IM (the man who tried the insecticides; lay; fields: nature_practice)
    - fields: nature_study (mention), nature_practice (relevant)
- tt1706680 — Seeds of Destruction — dossier `runs/shared/run_p/dossiers/tt1706680.md`; enrichment `runs/shared/run_p/dossiers/tt1706680.enrichment.md`
    JS (Dr. Jocelyn Stein; scientist; fields: genetic, nature_study, nature_practice)
    JF (Dr. Jeremy Frame; scientist; fields: genetic, nature_study)
    MK (Matthew Kyle; lay; fields: nature_study)
    - fields: genetic (central), medical (mention), nature_study (relevant), nature_practice (relevant)
- tt1734900 — The Prototype — dossier `runs/shared/run_p/dossiers/tt1734900.md`; enrichment `runs/shared/run_p/dossiers/tt1734900.enrichment.md`
    CT (Connor Temple; scientist; fields: none)
    PB (Philip Burton; scientist, authority; fields: none)
    AM (Abby Maitland; operative; fields: nature_practice)
    MA (Matt Anderson; operative; fields: nature_practice)
    BK (Becker; operative; fields: nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), nature_study (mention), nature_practice (relevant)
- tt18075698 — Love in Wolf Creek — dossier `runs/shared/run_p/dossiers/tt18075698.md`; enrichment `runs/shared/run_p/dossiers/tt18075698.enrichment.md`
    SG (Samantha (Sam) Gavin; clinician, authority; fields: veterinary, nature_practice)
    SU (Sunny Gavin; lay; fields: nature_practice)
    AU (Austin Spencer; lay; fields: nature_practice)
    - fields: medical (mention), veterinary (relevant), nature_practice (central)
- tt2108057 — Gorilla My Dreams — dossier `runs/shared/run_p/dossiers/tt2108057.md`; enrichment `runs/shared/run_p/dossiers/tt2108057.enrichment.md`
    NA (Natalie Dupree; clinician, lay; fields: nature_study, nature_practice)
    DR (the doctor treating Annie; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical_research (mention), psychiatric (relevant), nature_study (relevant), nature_practice (relevant)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b15-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b15-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
