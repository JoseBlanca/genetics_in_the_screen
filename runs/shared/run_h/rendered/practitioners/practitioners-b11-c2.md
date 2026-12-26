You are practitioner coder practitioners-b11-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt10935378 — Chapter Six: Hieracium Snowdoniense — dossier `runs/shared/run_h/dossiers/tt10935378.md`; enrichment `runs/shared/run_h/dossiers/tt10935378.enrichment.md`
    ED (Edith Dubois; scientist, clinician; fields: medical)
    SA (Samuel (Sammy) Dubois; clinician; fields: none)
    WA (John Watson; clinician, investigator; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt11580602 — Crispr Sistr — dossier `runs/shared/run_h/dossiers/tt11580602.md`; enrichment `runs/shared/run_h/dossiers/tt11580602.enrichment.md`
    SU (Dr. Sue Pham; scientist, clinician; fields: genetic, medical, medical_research)
    AM (Dr. Ambrosia Pham; scientist, clinician; fields: genetic, medical, medical_research)
    BR (Brad Morton; scientist; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant), medical_research (central), psychiatric (mention)
- tt1174954 — Resident Evil: Degeneration — dossier `runs/shared/run_h/dossiers/tt1174954.md`; enrichment `runs/shared/run_h/dossiers/tt1174954.enrichment.md`
    DO (Frederic Downing; scientist; fields: genetic, medical_research)
    CU (Curtis Miller; clinician; fields: genetic)
    DA (Senator Ron Davis; authority; fields: medical_research)
    GG (General Grande; authority; fields: genetic)
    - fields: genetic (central), medical (mention), medical_research (relevant)
- tt1185952 — The Business of Miracles — dossier `runs/shared/run_h/dossiers/tt1185952.md`; enrichment `runs/shared/run_h/dossiers/tt1185952.enrichment.md`
    AU (Dr. Dan Auerbach; scientist; fields: medical_research)
    JI (Jill Abraham; scientist; fields: medical_research)
    DE (Betsy Bournes (Debra Lee); scientist; fields: none)
    BF (James Brenford; authority; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), medical_research (central)
- tt1189076 — Ricky — dossier `runs/shared/run_h/dossiers/tt1189076.md`; enrichment `runs/shared/run_h/dossiers/tt1189076.enrichment.md`
    DC (the doctor; clinician; fields: medical)
    - fields: medical (relevant), medical_research (mention)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b11-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b11-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
