You are practitioner coder practitioners-b01-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0112682 — The City of Lost Children — dossier `runs/shared/run_l/dossiers/tt0112682.md`; enrichment `runs/shared/run_l/dossiers/tt0112682.enrichment.md`
    IN (the inventor, later the diver; scientist; fields: genetic)
    KR (Krank; scientist; fields: psychological)
    - fields: genetic (central), psychological (central)
- tt0117716 — Virus — dossier `runs/shared/run_l/dossiers/tt0117716.md`; enrichment `runs/shared/run_l/dossiers/tt0117716.enrichment.md`
    BU (Captain Alex Bur; scientist; fields: genetic)
    BL (Eric Black; authority; fields: genetic)
    BK (Captain Birk; clinician; fields: none)
    KE (Larraine Keller; clinician; fields: none)
    - fields: genetic (central), medical (mention), medical_research (mention)
- tt0121974 — Airborne — dossier `runs/shared/run_l/dossiers/tt0121974.md`; enrichment `runs/shared/run_l/dossiers/tt0121974.enrichment.md`
    
    - fields: genetic (relevant)
- tt0164917 — Spriggan — dossier `runs/shared/run_l/dossiers/tt0164917.md`; enrichment `runs/shared/run_l/dossiers/tt0164917.enrichment.md`
    MD (Colonel MacDougall; operative, authority; fields: genetic)
    MZ (Professor Mayzel; scientist; fields: none)
    MG (Margaret, Mayzel's assistant; scientist; fields: none)
    - fields: genetic (relevant), medical (mention), medical_research (relevant)
- tt0192190 — Jonny's Golden Quest — dossier `runs/shared/run_l/dossiers/tt0192190.md`; enrichment `runs/shared/run_l/dossiers/tt0192190.enrichment.md`
    ZI (Dr. Zin; scientist, authority; fields: genetic)
    RQ (Dr. Rachel Quest; scientist; fields: nature_study)
    BQ (Dr. Benton Quest; scientist, investigator; fields: nature_study)
    JO (Jonny Quest; lay; fields: nature_study)
    DV (Dr. Victor Devlon; scientist; fields: none)
    - fields: genetic (central), medical (mention), nature_study (relevant)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b01-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
