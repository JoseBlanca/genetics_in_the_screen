You are practitioner coder practitioners-b05-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0094910 — The Couch Trip — dossier `runs/shared/run_r/dossiers/tt0094910.md`; enrichment `runs/shared/run_r/dossiers/tt0094910.enrichment.md`
    BU (John Burns; lay; fields: psychiatric)
    BA (Dr. Lawrence Baird; clinician, authority; fields: psychiatric)
    MA (Dr. George Maitlin; clinician; fields: psychiatric)
    RO (Dr. Laura Rollins; clinician; fields: psychiatric)
    MI (Harvey Michaels; legal; fields: psychiatric)
    SM (Dr. Smet; clinician; fields: psychiatric)
    - fields: medical_research (mention), psychiatric (central), nature_study (mention)
- tt0095689 — La mort mystérieuse de Nina Chéreau — dossier `runs/shared/run_r/dossiers/tt0095689.md`; enrichment `runs/shared/run_r/dossiers/tt0095689.enrichment.md`
    BN (Dr. Martin Bennett; clinician; fields: psychiatric)
    DU (Dr. Dumont; clinician, authority; fields: psychiatric)
    - fields: psychiatric (central)
- tt0095958 — Rampage — dossier `runs/shared/run_r/dossiers/tt0095958.md`; enrichment `runs/shared/run_r/dossiers/tt0095958.enrichment.md`
    RU (Dr. Rudin; clinician; fields: psychiatric)
    KE (Dr. Benjamin Keddie; clinician; fields: psychiatric)
    GA (Dr. Leon Gables; clinician; fields: psychiatric)
    MH (Dr. Mahon; clinician; fields: psychiatric)
    - fields: medical (relevant), psychiatric (central), psychological (mention)
- tt0098184 — Relentless — dossier `runs/shared/run_r/dossiers/tt0098184.md`; enrichment `runs/shared/run_r/dossiers/tt0098184.enrichment.md`
    PS (the police psychiatrist who rejected Buck; clinician; fields: psychiatric)
    - fields: psychiatric (relevant)
- tt0099173 — Brain Dead — dossier `runs/shared/run_r/dossiers/tt0099173.md`; enrichment `runs/shared/run_r/dossiers/tt0099173.enrichment.md`
    MA (Dr. Rex Martin; scientist, clinician; fields: medical_research, psychiatric)
    HA (Halsey; scientist; fields: none)
    RE (Jim Reston; lay; fields: medical_research, psychiatric)
    VA (Vance; authority; fields: medical_research, psychiatric)
    RA (Dr. Ramsen; clinician; fields: psychiatric)
    BE (Berkovitch; scientist; fields: medical_research)
    EL (Ellis; scientist; fields: medical_research)
    SU (the surgeon at the end; clinician; fields: medical)
    - fields: medical (relevant), medical_research (relevant), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b05-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b05-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
