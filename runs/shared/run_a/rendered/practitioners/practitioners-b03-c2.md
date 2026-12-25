You are practitioner coder practitioners-b03-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_a/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0720983 — The Relay — dossier `runs/shared/run_a/dossiers/tt0720983.md`; enrichment `runs/shared/run_a/dossiers/tt0720983.enrichment.md`
    KZ (Kim Zambrano; clinician; fields: medical)
    DO (Doc (Monte Parker); clinician, authority; fields: medical)
    CN (Carlos Nieto; clinician; fields: medical)
    JD (Jimmy Doherty; operative; fields: medical)
    TH (Dr. Thomas; clinician; fields: medical)
    GO (Grace Owens, transplant coordinator; clinician; fields: medical)
    HB (Dr. Henry Bolton; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt0742351 — Werewolf — dossier `runs/shared/run_a/dossiers/tt0742351.md`; enrichment `runs/shared/run_a/dossiers/tt0742351.enrichment.md`
    HO (Dr. Hollis; scientist; fields: none)
    DR (the ship's doctor; clinician; fields: medical)
    NE (Admiral Nelson; authority, engineer; fields: medical)
    CC (Captain Crane; authority, operative; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical (relevant)
- tt1127855 — Wide Awake — dossier `runs/shared/run_a/dossiers/tt1127855.md`; enrichment `runs/shared/run_a/dossiers/tt1127855.enrichment.md`
    SA (Na Sang-u; lay; fields: medical, psychiatric)
    RF (Ryu Jang-hwan, Jae-u's father; clinician; fields: medical)
    EX (the examiner of the boy; clinician; fields: none)
    JU (Ryu Jae-u; clinician; fields: medical)
    OC (O Chi-hun; clinician; fields: psychiatric)
    JS (Jang Seok-ho; clinician; fields: medical)
    - fields: genetic (mention), medical (central), psychiatric (central), mind_not_stated (mention)
- tt1212436 — The Back-up Plan — dossier `runs/shared/run_a/dossiers/tt1212436.md`; enrichment `runs/shared/run_a/dossiers/tt1212436.enrichment.md`
    ZO (Zoe; lay; fields: reproductive)
    DH (Dr. Scott / Dr. Harris; clinician; fields: reproductive)
    - fields: genetic (mention), reproductive (central), medical (mention)
- tt1280501 — The Necessities of Life — dossier `runs/shared/run_a/dossiers/tt1280501.md`; enrichment `runs/shared/run_a/dossiers/tt1280501.enrichment.md`
    TI (Tiivii; lay; fields: medical)
    CA (Carole Sirois; clinician; fields: medical)
    DR (Dr. Montpetit; clinician; fields: medical)
    - fields: medical (central)

**Write**, in `runs/shared/run_a/practitioners/practitioners-b03-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_a/practitioners/practitioners-b03-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
