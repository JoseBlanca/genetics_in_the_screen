You are practitioner coder practitioners-b17-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt23905068 — Predestination — dossier `runs/shared/run_i/dossiers/tt23905068.md`; enrichment `runs/shared/run_i/dossiers/tt23905068.enrichment.md`
    
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)
- tt28526239 — Spark: L.I.F.E. — dossier `runs/shared/run_i/dossiers/tt28526239.md`; enrichment `runs/shared/run_i/dossiers/tt28526239.enrichment.md`
    RU (Dr. Rudra; scientist, clinician; fields: medical_research)
    IN (Dr. Indira (Indra); clinician, authority; fields: medical_research, psychiatric)
    DV (David; operative; fields: medical_research, psychiatric)
    MN (the minister; authority; fields: medical_research)
    AN (Ananya; clinician; fields: none)
    KA (Kavitha; clinician; fields: none)
    BV (Dr. Bhavani; clinician; fields: none)
    - fields: genetic (mention), medical (mention), medical_research (central), psychiatric (central)
- tt29535757 — Episode #1.2 — dossier `runs/shared/run_i/dossiers/tt29535757.md`; enrichment `runs/shared/run_i/dossiers/tt29535757.enrichment.md`
    DP (the doctor who examines Dayane; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)
- tt2964360 — Finding Normal — dossier `runs/shared/run_i/dossiers/tt2964360.md`; enrichment `runs/shared/run_i/dossiers/tt2964360.enrichment.md`
    LI (Dr. Lisa Leland; clinician; fields: medical)
    DS (Doc Shelby; clinician, authority, legal; fields: medical)
    ON (the chief of oncology at Duke; clinician, authority; fields: medical)
    ST (Dr. Steve; clinician; fields: medical)
    - fields: medical (relevant), medical_research (mention), veterinary (mention)
- tt3105254 — Return of the Sinister Six — dossier `runs/shared/run_i/dossiers/tt3105254.md`; enrichment `runs/shared/run_i/dossiers/tt3105254.enrichment.md`
    SM (Spider-Man; operative, scientist; fields: genetic, medical)
    CO (Doc Connors, the Lizard; scientist; fields: genetic)
    OC (Doctor Octopus; engineer; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (relevant)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b17-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b17-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
