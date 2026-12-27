You are practitioner coder practitioners-b16-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt1724809 — Bird Boy/Flower Power — dossier `runs/shared/run_k/dossiers/tt1724809.md`; enrichment `runs/shared/run_k/dossiers/tt1724809.enrichment.md`
    RO (Robin; lay; fields: nature_study)
    MO (Mona; lay; fields: nature_study)
    LI (Lily; lay; fields: nature_study)
    EX (the bird expert; scientist; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (relevant)
- tt1907779 — The Dinosaur Project — dossier `runs/shared/run_k/dossiers/tt1907779.md`; enrichment `runs/shared/run_k/dossiers/tt1907779.enrichment.md`
    JO (Jonathan Marchant; scientist; fields: nature_study)
    CH (Charlie Rutherford; lay; fields: nature_study)
    LU (Luke Marchant; lay; fields: nature_study)
    LZ (Liz Draper; clinician; fields: none)
    - fields: genetic (mention), nature_study (central)
- tt2070471 — Instinct — dossier `runs/shared/run_k/dossiers/tt2070471.md`; enrichment `runs/shared/run_k/dossiers/tt2070471.enrichment.md`
    MA (Malcolm Wallace; scientist; fields: nature_study)
    EL (Elisabeth Shannon; clinician, scientist; fields: nature_study)
    TA (Commander Taylor; authority; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical (mention), medical_research (mention), nature_study (central)
- tt21065316 — Jurassic Domination — dossier `runs/shared/run_k/dossiers/tt21065316.md`; enrichment `runs/shared/run_k/dossiers/tt21065316.enrichment.md`
    AZ (Dr. Carrie Azzi; scientist; fields: nature_study)
    RA (Colonel Ramirez; authority, operative; fields: genetic)
    GG (General Greer; authority; fields: genetic)
    - fields: genetic (central), reproductive (mention), nature_study (relevant)
- tt21351740 — Ranman — dossier `runs/shared/run_k/dossiers/tt21351740.md`; enrichment `runs/shared/run_k/dossiers/tt21351740.enrichment.md`
    MM (Mantaro Makino; lay; fields: nature_study)
    TA (Professor Akihisa Tanabe; scientist, authority; fields: nature_study)
    TK (Professor Seiichi Tokunaga; scientist, authority; fields: nature_study)
    OB (Shozaburo Okubo; scientist; fields: nature_study)
    RV (the rival who names Tanabe's plant; scientist; fields: nature_study)
    KT (Kotetsu Yamamoto; lay; fields: nature_study)
    HA (Yasuhisa Hatano; scientist; fields: nature_study)
    NO (Sakutaro Nomiya; scientist; fields: nature_study)
    FJ (Jiro Fujimaru; scientist; fields: nature_study)
    NF (Noriko Fujihira; lay; fields: nature_study)
    CZ (Chizuru; lay; fields: nature_study)
    - fields: medical (mention), nature_study (central)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b16-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b16-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
