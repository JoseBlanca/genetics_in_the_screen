You are practitioner coder practitioners-b01-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0027194 — Werewolf of London — dossier `runs/shared/run_k/dossiers/tt0027194.md`; enrichment `runs/shared/run_k/dossiers/tt0027194.enrichment.md`
    GL (Wilfred Glendon; scientist; fields: nature_study)
    YO (Dr. Yogami; scientist; fields: nature_study)
    HK (Hawkins; lay; fields: nature_study)
    - fields: medical (relevant), medical_research (mention), nature_study (central)
- tt0045546 — The Beast from 20,000 Fathoms — dossier `runs/shared/run_k/dossiers/tt0045546.md`; enrichment `runs/shared/run_k/dossiers/tt0045546.enrichment.md`
    NE (Tom Nesbitt; scientist; fields: nature_study)
    RI (George Ritchie; scientist; fields: none)
    EL (Thurgood Elson; scientist; fields: nature_study)
    LE (Lee Hunter; scientist; fields: nature_study)
    IN (Dr. Ingersoll; clinician; fields: none)
    - fields: medical (mention), medical_research (relevant), psychiatric (mention), nature_study (relevant)
- tt0050084 — 20 Million Miles to Earth — dossier `runs/shared/run_k/dossiers/tt0050084.md`; enrichment `runs/shared/run_k/dossiers/tt0050084.enrichment.md`
    CA (Colonel Robert Calder; operative, authority; fields: nature_study)
    SH (Dr. Sharman; scientist; fields: nature_study)
    LN (Dr. Leonardo; scientist; fields: nature_study)
    MR (Marisa Leonardo; clinician; fields: nature_study)
    MC (General McIntosh; authority; fields: nature_study)
    UH (Dr. Uhl; scientist; fields: nature_study)
    BL (Dr. Blankfort; scientist, clinician; fields: nature_study)
    KO (Dr. Koroku; scientist; fields: nature_study)
    - fields: genetic (mention), medical (mention), nature_study (central)
- tt0055058 — Konga — dossier `runs/shared/run_k/dossiers/tt0055058.md`; enrichment `runs/shared/run_k/dossiers/tt0055058.enrichment.md`
    DE (Dr. Charles Decker; scientist; fields: genetic, nature_study)
    MG (Margaret; lay; fields: genetic)
    SA (Sandra Banks; lay; fields: nature_study)
    BO (Bob Kenton; lay; fields: nature_study)
    TA (Professor Tagore; scientist; fields: genetic)
    WD (the witch doctor in Uganda; clinician; fields: none)
    - fields: genetic (central), medical (mention), nature_study (relevant)
- tt0061334 — Africa: Texas Style — dossier `runs/shared/run_k/dossiers/tt0061334.md`; enrichment `runs/shared/run_k/dossiers/tt0061334.enrichment.md`
    FA (Fay Carter; clinician, scientist; fields: veterinary)
    CP (Dr. Hugo Copp; scientist; fields: none)
    OY (Mr. Oyondi; authority; fields: veterinary)
    VT (the vet of the game department; clinician; fields: veterinary)
    - fields: mind_not_stated (mention), veterinary (relevant), nature_study (mention)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b01-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
