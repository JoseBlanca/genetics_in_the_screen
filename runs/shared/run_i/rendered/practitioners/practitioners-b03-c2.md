You are practitioner coder practitioners-b03-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0075763 — Black Oak Conspiracy — dossier `runs/shared/run_i/dossiers/tt0075763.md`; enrichment `runs/shared/run_i/dossiers/tt0075763.enrichment.md`
    RO (Doc Roades; clinician; fields: medical)
    BE (Beulah Barnes; clinician; fields: medical)
    BH (Bryan Hancock; authority; fields: medical)
    - fields: medical (relevant)
- tt0075859 — The Clones of Bruce Lee — dossier `runs/shared/run_i/dossiers/tt0075859.md`; enrichment `runs/shared/run_i/dossiers/tt0075859.enrichment.md`
    LU (Professor Lucas; scientist; fields: genetic, psychological)
    CO (Colonel Colin (Collin); authority; fields: genetic)
    NG (Dr. Ngai (Nye); scientist; fields: medical_research)
    - fields: genetic (central), medical (mention), medical_research (relevant), psychological (relevant)
- tt0079339 — The Incredible Journey of Doctor Meg Laurel — dossier `runs/shared/run_i/dossiers/tt0079339.md`; enrichment `runs/shared/run_i/dossiers/tt0079339.enrichment.md`
    ME (Dr. Meg Laurel; lay; fields: medical)
    GA (Granny Arrowroot; clinician; fields: medical)
    GB (Granny Bacon; clinician; fields: medical)
    TH (Dr. Thom Laurel; clinician; fields: none)
    - fields: medical (central), medical_research (mention)
- tt0081254 — Narcissus and Psyche — dossier `runs/shared/run_i/dossiers/tt0081254.md`; enrichment `runs/shared/run_i/dossiers/tt0081254.enrichment.md`
    TO (László Tóth (Narcissus); lay; fields: medical)
    PR (the Professor who operates on Psyche; clinician; fields: medical)
    BZ (Baron Maximilian Zedlitz; scientist, authority; fields: medical)
    - fields: genetic (mention), medical (relevant), medical_research (mention), mind_not_stated (mention)
- tt0081572 — The Six Thousand Dollar Nigger — dossier `runs/shared/run_i/dossiers/tt0081572.md`; enrichment `runs/shared/run_i/dossiers/tt0081572.enrichment.md`
    DI (Dr. Dippy; scientist; fields: medical_research)
    PE (Peggy; clinician, scientist; fields: medical_research)
    BO (Bob; operative; fields: medical_research)
    JM (Jim; operative; fields: medical_research)
    - fields: medical_research (central)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b03-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b03-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
