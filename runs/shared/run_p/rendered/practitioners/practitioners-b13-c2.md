You are practitioner coder practitioners-b13-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0888245 — Men of Little Faith — dossier `runs/shared/run_p/dossiers/tt0888245.md`; enrichment `runs/shared/run_p/dossiers/tt0888245.enrichment.md`
    PA (Louis Pasteur; scientist, authority; fields: medical_research, nature_practice)
    RO (Emile Roux; scientist, clinician; fields: medical_research, nature_practice)
    CH (Chamberland; scientist; fields: medical_research, nature_practice)
    TH (Louis Thuillier; scientist; fields: medical_research)
    KO (Robert Koch; scientist, clinician; fields: medical_research)
    LO (Loeffler; scientist; fields: medical_research)
    VI (Rudolf Virchow; authority, scientist; fields: none)
    CO (Professor Colin; scientist; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical (mention), medical_research (central), nature_practice (relevant)
- tt10675724 — The Swarm — dossier `runs/shared/run_p/dossiers/tt10675724.md`; enrichment `runs/shared/run_p/dossiers/tt10675724.enrichment.md`
    VG (Virginie Hébrard; lay; fields: nature_practice)
    - fields: nature_practice (central)
- tt10893170 — Bhoomi — dossier `runs/shared/run_p/dossiers/tt10893170.md`; enrichment `runs/shared/run_p/dossiers/tt10893170.enrichment.md`
    BH (Bhoominathan; scientist; fields: nature_practice)
    VE (Velusamy; lay; fields: nature_practice)
    RC (Richard Child; authority; fields: genetic, nature_practice)
    - fields: genetic (relevant), medical (mention), medical_research (mention), nature_study (mention), nature_practice (central)
- tt13846352 — The Crusade — dossier `runs/shared/run_p/dossiers/tt13846352.md`; enrichment `runs/shared/run_p/dossiers/tt13846352.enrichment.md`
    JO (Joseph; lay; fields: nature_practice)
    CL (Clotilde; lay; fields: nature_practice)
    LU (Lucile (Lucie); lay; fields: nature_practice)
    MA (Marianne; lay; fields: nature_practice)
    - fields: nature_practice (central)
- tt15006372 — Journey of My Heart — dossier `runs/shared/run_p/dossiers/tt15006372.md`; enrichment `runs/shared/run_p/dossiers/tt15006372.enrichment.md`
    AB (Abby Morgan; scientist; fields: nature_study)
    AL (Alice Hughes; lay; fields: nature_study, nature_practice)
    DA (Davis; authority; fields: nature_study)
    ER (Eric Hughes; lay; fields: nature_practice)
    ME (Meaghan; scientist; fields: none)
    HA (Harry; scientist; fields: nature_study)
    - fields: veterinary (mention), nature_study (central), nature_practice (relevant)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b13-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b13-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
