You are practitioner coder practitioners-b20-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (4), each with the people to code (id, name, expertise, fields, units):**
- tt7967412 — Eye for an Eye — dossier `runs/shared/run_i/dossiers/tt7967412.md`; enrichment `runs/shared/run_i/dossiers/tt7967412.enrichment.md`
    MV (Mario Vilas Piñeiro; clinician; fields: medical)
    AN (Dr. Andrés Lozano; clinician; fields: medical)
    GO (Dr. Ana González; clinician; fields: medical)
    PD (the prison doctor; clinician; fields: medical)
    - fields: medical (central)
- tt7995346 — The New Hands — dossier `runs/shared/run_i/dossiers/tt7995346.md`; enrichment `runs/shared/run_i/dossiers/tt7995346.enrichment.md`
    NO (Dr. Norris; scientist, authority; fields: none)
    HD (the hospital doctor; clinician; fields: medical)
    DP (Dr. Pretorius; clinician; fields: medical)
    MA (Dr. Adam Maitland; clinician; fields: medical)
    - fields: medical (central), medical_research (mention), mind_not_stated (mention)
- tt8461042 — The Marijuana Conspiracy — dossier `runs/shared/run_i/dossiers/tt8461042.md`; enrichment `runs/shared/run_i/dossiers/tt8461042.enrichment.md`
    FI (Dr. Barry Fincher; scientist; fields: medical_research, psychological)
    BW (John Bradow; authority; fields: medical_research, psychological)
    HW (Dr. Harlow; clinician; fields: psychiatric)
    AL (Alice; clinician; fields: medical_research)
    AD (Adam; scientist; fields: psychological)
    - fields: medical (mention), medical_research (central), psychiatric (relevant), psychological (central)
- tt8800384 — The Last Serb in Croatia — dossier `runs/shared/run_i/dossiers/tt8800384.md`; enrichment `runs/shared/run_i/dossiers/tt8800384.enrichment.md`
    VE (Vesna; operative; fields: genetic)
    RS (Dr. Rostock; scientist; fields: genetic, medical_research)
    - fields: genetic (central), medical (relevant), medical_research (relevant), psychological (mention)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b20-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b20-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
