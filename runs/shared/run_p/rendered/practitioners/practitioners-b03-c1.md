You are practitioner coder practitioners-b03-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0068866 — Living Free — dossier `runs/shared/run_p/dossiers/tt0068866.md`; enrichment `runs/shared/run_p/dossiers/tt0068866.enrichment.md`
    JO (Joy Adamson; lay; fields: nature_practice)
    GE (George Adamson; authority; fields: nature_practice)
    KE (John Kendall; authority; fields: nature_practice)
    MK (Makedde; operative; fields: nature_practice)
    NU (Nuru; lay; fields: nature_practice)
    WE (Weaver; authority; fields: nature_practice)
    - fields: medical (mention), veterinary (mention), nature_study (mention), nature_practice (central)
- tt0074657 — Hugo the Hippo — dossier `runs/shared/run_p/dossiers/tt0074657.md`; enrichment `runs/shared/run_p/dossiers/tt0074657.enrichment.md`
    SU (Sultan Mahdjin; authority; fields: nature_practice)
    AK (Aban Khan; authority; fields: nature_practice)
    JM (Jorma; lay; fields: nature_practice)
    JU (the judge; legal; fields: nature_practice)
    - fields: nature_practice (relevant)
- tt0075620 — The Bees — dossier `runs/shared/run_p/dossiers/tt0075620.md`; enrichment `runs/shared/run_p/dossiers/tt0075620.enrichment.md`
    FM (Dr. Franklin Miller; scientist, authority; fields: genetic)
    SA (Sandra Miller; lay; fields: nature_study, nature_practice)
    NO (Dr. John Norman; scientist; fields: genetic, nature_study, nature_practice)
    HM (Dr. Sigmund Hummel; scientist; fields: nature_study, nature_practice)
    BR (Brennan, Undersecretary of Agriculture; authority; fields: nature_practice)
    DM (Dr. Morris; not_stated; fields: genetic)
    - fields: genetic (central), medical (mention), nature_study (relevant), nature_practice (relevant)
- tt0076214 — Ants! — dossier `runs/shared/run_p/dossiers/tt0076214.md`; enrichment `runs/shared/run_p/dossiers/tt0076214.enrichment.md`
    MC (Mike Carr; lay; fields: nature_study, nature_practice)
    DO (the hospital doctor; clinician; fields: medical, medical_research)
    PK (Peggy Kenter; authority, investigator; fields: medical)
    LW (Lionel White; authority; fields: medical, medical_research)
    TF (Tom Franklin; scientist; fields: nature_study, nature_practice)
    - fields: medical (relevant), medical_research (relevant), nature_study (relevant), nature_practice (relevant)
- tt0076937 — Yeti: Giant of the 20th Century — dossier `runs/shared/run_p/dossiers/tt0076937.md`; enrichment `runs/shared/run_p/dossiers/tt0076937.enrichment.md`
    WA (Professor Henry Waterman (Wassermann); scientist; fields: veterinary, nature_study, nature_practice)
    MH (Morgan Hunnicut; authority; fields: veterinary, nature_study, nature_practice)
    JA (Jane Hunnicut; lay; fields: nature_practice)
    CC (Cliff Chandler; operative; fields: nature_study, nature_practice)
    - fields: medical (mention), veterinary (relevant), nature_study (relevant), nature_practice (relevant)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b03-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b03-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
