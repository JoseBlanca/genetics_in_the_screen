You are practitioner coder practitioners-b01-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_a/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0033750 — I accuse — dossier `runs/shared/run_a/dossiers/tt0033750.md`; enrichment `runs/shared/run_a/dossiers/tt0033750.enrichment.md`
    TH (Thomas Heyt; scientist; fields: medical)
    LA (Bernhard Lang; clinician; fields: medical)
    WE (Professor Werther; clinician; fields: medical)
    BU (Barbara Burckhardt; scientist; fields: medical)
    HO (Helmut Höfer; scientist; fields: medical)
    PR (the professor who testifies; not_stated; fields: medical)
    - fields: genetic (mention), medical (central), veterinary (mention)
- tt0050718 — The Aztec Mummy — dossier `runs/shared/run_a/dossiers/tt0050718.md`; enrichment `runs/shared/run_a/dossiers/tt0050718.enrichment.md`
    AL (Eduardo Almada; scientist, clinician; fields: psychological)
    SE (Dr. Sepúlveda; scientist; fields: psychological)
    - fields: medical (mention), psychological (relevant)
- tt0087452 — Iceman — dossier `runs/shared/run_a/dossiers/tt0087452.md`; enrichment `runs/shared/run_a/dossiers/tt0087452.enrichment.md`
    SH (Stanley Shephard; scientist; fields: none)
    BR (Diane Brady; clinician, scientist; fields: medical)
    SI (Dr. Singe; clinician, scientist; fields: medical)
    VE (Dr. Vermeil; clinician, scientist; fields: medical)
    - fields: genetic (mention), medical (central)
- tt0097458 — Gross Anatomy — dossier `runs/shared/run_a/dossiers/tt0097458.md`; enrichment `runs/shared/run_a/dossiers/tt0097458.enrichment.md`
    JO (Joe Slovak; clinician; fields: medical)
    WO (Rachel Woodruff; clinician, authority; fields: medical)
    - fields: medical (relevant)
- tt0106450 — Body Melt — dossier `runs/shared/run_a/dossiers/tt0106450.md`; enrichment `runs/shared/run_a/dossiers/tt0106450.enrichment.md`
    CA (Dr. Carrera; clinician, scientist; fields: medical)
    SH (Shaan; authority, scientist; fields: medical)
    RY (Ryan; scientist; fields: none)
    PU (Pud; scientist; fields: medical)
    - fields: reproductive (mention), medical (central)

**Write**, in `runs/shared/run_a/practitioners/practitioners-b01-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_a/practitioners/practitioners-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
