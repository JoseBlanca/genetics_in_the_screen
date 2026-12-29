You are practitioner coder practitioners-b07-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0119152 — Free Willy 3: The Rescue — dossier `runs/shared/run_p/dossiers/tt0119152.md`; enrichment `runs/shared/run_p/dossiers/tt0119152.enrichment.md`
    JE (Jesse Greenwood; scientist; fields: nature_study, nature_practice)
    RA (Randolph Johnson; scientist; fields: nature_study, nature_practice)
    DR (Drew Halbert; scientist; fields: nature_study, nature_practice)
    DK (Drake; authority; fields: nature_study, nature_practice)
    - fields: medical (mention), veterinary (mention), nature_study (central), nature_practice (relevant)
- tt0119544 — Little Bigfoot — dossier `runs/shared/run_p/dossiers/tt0119544.md`; enrichment `runs/shared/run_p/dossiers/tt0119544.enrichment.md`
    PY (Payton Shoemaker; lay; fields: nature_study)
    MG (Maggie Shoemaker; lay; fields: nature_study)
    LN (Lanya Sheffer; clinician; fields: nature_study)
    - fields: medical (mention), veterinary (mention), nature_study (relevant)
- tt0119567 — The Lost World: Jurassic Park — dossier `runs/shared/run_p/dossiers/tt0119567.md`; enrichment `runs/shared/run_p/dossiers/tt0119567.enrichment.md`
    HM (John Hammond; authority; fields: genetic, nature_study, nature_practice)
    LU (Peter Ludlow; authority; fields: genetic, nature_study)
    MA (Ian Malcolm; scientist; fields: nature_study, nature_practice)
    SA (Sarah Harding; scientist, clinician; fields: veterinary, nature_study, nature_practice)
    NV (Nick Van Owen; operative; fields: nature_study)
    BU (Robert Burke; scientist; fields: nature_study)
    - fields: genetic (relevant), veterinary (relevant), nature_study (central), nature_practice (relevant)
- tt0120381 — True Heart — dossier `runs/shared/run_p/dossiers/tt0120381.md`; enrichment `runs/shared/run_p/dossiers/tt0120381.enrichment.md`
    KH (Khonanesta; lay; fields: nature_practice)
    BO (Bonnie; lay; fields: nature_practice)
    SM (Sam; lay; fields: nature_practice)
    - fields: nature_study (mention), nature_practice (central)
- tt0120751 — Mighty Joe Young — dossier `runs/shared/run_p/dossiers/tt0120751.md`; enrichment `runs/shared/run_p/dossiers/tt0120751.enrichment.md`
    RY (Ruth Young; scientist; fields: nature_study, nature_practice)
    JI (Jill Young; lay; fields: nature_practice)
    GO (Gregg O'Hara; scientist; fields: nature_study, nature_practice)
    HR (Harry Ruben; scientist, authority; fields: nature_study, nature_practice)
    CE (Cecily Banks; scientist; fields: nature_practice)
    EB (Elliot Baker; authority; fields: nature_practice)
    - fields: genetic (mention), medical (mention), veterinary (mention), nature_study (relevant), nature_practice (central)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b07-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b07-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
