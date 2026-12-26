You are practitioner coder practitioners-b01-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0031909 — The Secret of Dr. Kildare — dossier `runs/shared/run_h/dossiers/tt0031909.md`; enrichment `runs/shared/run_h/dossiers/tt0031909.enrichment.md`
    GI (Dr. Leonard Gillespie; clinician, scientist; fields: medical, medical_research)
    KI (Dr. James Kildare; clinician, scientist; fields: medical, medical_research)
    CA (Dr. Carew; clinician, authority; fields: medical)
    BY (Molly Byrd; clinician; fields: medical)
    AR (John Xerxes Archley; clinician; fields: medical)
    SK (Dr. Stephen Kildare; clinician; fields: none)
    CB (Dr. Jack Carboise; clinician; fields: medical)
    - fields: genetic (mention), medical (central), medical_research (relevant), mind_not_stated (mention)
- tt0049363 — Indestructible Man — dossier `runs/shared/run_h/dossiers/tt0049363.md`; enrichment `runs/shared/run_h/dossiers/tt0049363.enrichment.md`
    BR (Dr. Bradshaw; scientist; fields: medical_research)
    AS (Bradshaw's assistant; scientist; fields: medical_research)
    DW (Professor Dwiggins; scientist; fields: none)
    - fields: medical (mention), medical_research (central)
- tt0057006 — The Ape Woman — dossier `runs/shared/run_h/dossiers/tt0057006.md`; enrichment `runs/shared/run_h/dossiers/tt0057006.enrichment.md`
    AN (Antonio Focaccia; lay; fields: genetic)
    PR (the professor; scientist; fields: genetic, medical_research)
    DP (the doctor in Paris; clinician; fields: genetic, medical)
    DB (the doctor at the birth; clinician; fields: medical, medical_research)
    - fields: genetic (relevant), medical (relevant), medical_research (relevant)
- tt0062193 — Gallery of Horror — dossier `runs/shared/run_h/dossiers/tt0062193.md`; enrichment `runs/shared/run_h/dossiers/tt0062193.enrichment.md`
    SP (Dr. Charles Spalding; scientist; fields: psychological)
    SE (Dr. James Sevard; scientist; fields: psychological)
    - fields: medical_research (mention), psychological (relevant)
- tt0063442 — Planet of the Apes — dossier `runs/shared/run_h/dossiers/tt0063442.md`; enrichment `runs/shared/run_h/dossiers/tt0063442.enrichment.md`
    ZI (Zira; clinician, scientist; fields: psychological, veterinary)
    GA (Galen; clinician; fields: veterinary)
    CO (Cornelius; scientist; fields: none)
    ZA (Dr. Zaius; scientist, authority; fields: medical_research, veterinary)
    - fields: genetic (mention), medical (mention), medical_research (relevant), psychiatric (mention), psychological (relevant), veterinary (relevant)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b01-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
