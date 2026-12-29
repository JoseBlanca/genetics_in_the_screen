You are practitioner coder practitioners-b04-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0083001 — Roar — dossier `runs/shared/run_p/dossiers/tt0083001.md`; enrichment `runs/shared/run_p/dossiers/tt0083001.enrichment.md`
    HK (Hank; scientist; fields: nature_study, nature_practice)
    MV (Mativo; scientist; fields: none)
    PR (Prentiss; authority; fields: nature_practice)
    - fields: medical (mention), veterinary (mention), nature_study (central), nature_practice (relevant)
- tt0083801 — Deadly Eyes — dossier `runs/shared/run_p/dossiers/tt0083801.md`; enrichment `runs/shared/run_p/dossiers/tt0083801.enrichment.md`
    KL (Kelly Leonard; investigator, authority; fields: nature_practice)
    SP (Dr. Louis Spencer; scientist; fields: nature_study)
    GF (George Foskins; operative; fields: nature_practice)
    DR (the doctor (Bill); clinician; fields: none)
    - fields: genetic (mention), medical (mention), nature_study (relevant), nature_practice (relevant)
- tt0086036 — Of Unknown Origin — dossier `runs/shared/run_p/dossiers/tt0086036.md`; enrichment `runs/shared/run_p/dossiers/tt0086036.enrichment.md`
    BH (Bart Hughes; lay; fields: nature_practice)
    CL (Clete; lay; fields: nature_practice)
    EX (the exterminator; operative; fields: nature_practice)
    - fields: nature_study (mention), nature_practice (central)
- tt0087775 — Nairobi Affair — dossier `runs/shared/run_p/dossiers/tt0087775.md`; enrichment `runs/shared/run_p/dossiers/tt0087775.enrichment.md`
    RI (Rick Cahill; operative; fields: nature_practice)
    LE (Lee Cahill; lay; fields: nature_practice)
    SU (Rick's superior; authority; fields: nature_practice)
    - fields: medical (mention), nature_practice (relevant)
- tt0091419 — Little Shop of Horrors — dossier `runs/shared/run_p/dossiers/tt0091419.md`; enrichment `runs/shared/run_p/dossiers/tt0091419.enrichment.md`
    SE (Seymour Krelborn; lay; fields: nature_practice)
    MU (Mr. Mushnik; lay; fields: nature_practice)
    OS (Orin Scrivello; clinician; fields: medical)
    PM (Patrick Martin; lay; fields: nature_practice)
    - fields: medical (relevant), nature_study (mention), nature_practice (central)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b04-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b04-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
