You are practitioner coder practitioners-b01-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_g/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0033750 — I accuse — dossier `runs/shared/run_g/dossiers/tt0033750.md`; enrichment `runs/shared/run_g/dossiers/tt0033750.enrichment.md`
    TH (Professor Thomas Heyt; scientist, clinician; fields: medical, medical_research)
    LA (Dr. Bernhard Lang; clinician; fields: medical)
    WE (Professor Werther; clinician; fields: medical)
    BU (Dr. Barbara Burckhardt; scientist; fields: medical_research)
    HO (Dr. Helmut Höfer; scientist; fields: medical_research)
    PR (the professor who testifies; clinician; fields: medical)
    - fields: medical (central), medical_research (relevant), veterinary (mention)
- tt0087452 — Iceman — dossier `runs/shared/run_g/dossiers/tt0087452.md`; enrichment `runs/shared/run_g/dossiers/tt0087452.enrichment.md`
    SH (Dr. Stanley Shephard; scientist; fields: none)
    BR (Dr. Diane Brady; scientist, clinician, authority; fields: medical, medical_research)
    SI (Dr. Singe; scientist, clinician; fields: medical, medical_research)
    VE (Dr. Vermeil; scientist, clinician; fields: medical, medical_research)
    WH (Whitman; authority; fields: medical_research)
    - fields: genetic (mention), medical (relevant), medical_research (central)
- tt1127855 — Wide Awake — dossier `runs/shared/run_g/dossiers/tt1127855.md`; enrichment `runs/shared/run_g/dossiers/tt1127855.enrichment.md`
    RF (Ryu Jang-hwan; clinician; fields: medical)
    EX (the examiner who questions the boy; clinician; fields: none)
    KH (Kim Hyeong-seok; clinician; fields: psychiatric)
    JU (Ryu Jae-u; clinician; fields: medical)
    OC (O Chi-hun; clinician; fields: medical, psychiatric)
    JA (Jang Seok-ho; clinician; fields: medical)
    - fields: genetic (mention), medical (central), psychiatric (relevant), psychological (mention)
- tt1280501 — The Necessities of Life — dossier `runs/shared/run_g/dossiers/tt1280501.md`; enrichment `runs/shared/run_g/dossiers/tt1280501.enrichment.md`
    CA (Carole Sirois; clinician; fields: medical)
    MP (Dr. Montpetit; clinician; fields: medical)
    - fields: medical (central)
- tt14229058 — Chuzhal — dossier `runs/shared/run_g/dossiers/tt14229058.md`; enrichment `runs/shared/run_g/dossiers/tt14229058.enrichment.md`
    DO (the doctor at the local hospital; clinician; fields: medical)
    - fields: medical (relevant)

**Write**, in `runs/shared/run_g/practitioners/practitioners-b01-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_g/practitioners/practitioners-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
