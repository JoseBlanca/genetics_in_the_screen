You are practitioner coder practitioners-b04-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0090835 — Choices — dossier `runs/shared/run_h/dossiers/tt0090835.md`; enrichment `runs/shared/run_h/dossiers/tt0090835.enrichment.md`
    DR (the doctor who tests Terry; clinician; fields: medical)
    - fields: medical (central)
- tt0094962 — The Dead Next Door — dossier `runs/shared/run_h/dossiers/tt0094962.md`; enrichment `runs/shared/run_h/dossiers/tt0094962.enrichment.md`
    BO (Dr. Bow; scientist; fields: genetic, medical_research)
    MO (Dr. Moulsson; scientist, clinician; fields: genetic, medical, medical_research)
    FR (Dr. Franklin; scientist; fields: genetic, medical_research)
    SA (Dr. Savini; scientist, clinician; fields: genetic, medical, medical_research)
    - fields: genetic (central), medical (relevant), medical_research (central)
- tt0098193 — The Return of Swamp Thing — dossier `runs/shared/run_h/dossiers/tt0098193.md`; enrichment `runs/shared/run_h/dossiers/tt0098193.enrichment.md`
    AR (Dr. Anton Arcane; scientist, authority; fields: genetic, medical_research)
    ZU (Dr. Lana Zurrell; scientist, clinician; fields: genetic, medical, medical_research)
    RO (Dr. Rochelle; scientist; fields: genetic, medical_research)
    HO (Alec Holland / Swamp Thing; scientist; fields: genetic)
    HS (Holland's sister; scientist; fields: genetic)
    - fields: genetic (central), medical (relevant), medical_research (central), mind_not_stated (mention)
- tt0105215 — Rain Without Thunder — dossier `runs/shared/run_h/dossiers/tt0105215.md`; enrichment `runs/shared/run_h/dossiers/tt0105215.enrichment.md`
    SD (the doctor of the Swedish clinic; clinician; fields: medical)
    GY (the American gynecologist; clinician; fields: medical)
    - fields: reproductive (mention), medical (central), psychiatric (mention), psychological (mention)
- tt0113672 — Doctor Mack — dossier `runs/shared/run_h/dossiers/tt0113672.md`; enrichment `runs/shared/run_h/dossiers/tt0113672.enrichment.md`
    MK (Dr. Mack Lau; clinician, scientist; fields: medical, medical_research)
    JW (Dr. Roger Jaw; clinician; fields: medical)
    SS (Dr. Sam So; clinician; fields: medical)
    BA (Professor Bao; scientist; fields: medical_research)
    - fields: medical (central), medical_research (relevant)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b04-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b04-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
