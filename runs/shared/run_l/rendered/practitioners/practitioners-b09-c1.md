You are practitioner coder practitioners-b09-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt1772984 — My Best Bodyguard — dossier `runs/shared/run_l/dossiers/tt1772984.md`; enrichment `runs/shared/run_l/dossiers/tt1772984.enrichment.md`
    SL (Sean Lee; authority; fields: genetic, medical_research)
    DC (Dr. Chan; clinician; fields: none)
    - fields: genetic (central), medical (mention), medical_research (central)
- tt1805236 — Gav-n — dossier `runs/shared/run_l/dossiers/tt1805236.md`; enrichment `runs/shared/run_l/dossiers/tt1805236.enrichment.md`
    
    - fields: genetic (relevant)
- tt1856101 — Blade Runner 2049 — dossier `runs/shared/run_l/dossiers/tt1856101.md`; enrichment `runs/shared/run_l/dossiers/tt1856101.enrichment.md`
    WA (Niander Wallace; authority; fields: genetic)
    TY (Eldon Tyrell; scientist, authority; fields: genetic)
    JO (Lt. Joshi; authority, investigator; fields: mind_not_stated)
    SM (Sapper Morton; clinician, lay; fields: none)
    DA (the Wallace DNA archivist; scientist; fields: none)
    BE (the baseline examiner; clinician; fields: mind_not_stated)
    - fields: genetic (central), medical (mention), mind_not_stated (relevant)
- tt19359352 — Guilty Minds "Plan Your Baby" — dossier `runs/shared/run_l/dossiers/tt19359352.md`; enrichment `runs/shared/run_l/dossiers/tt19359352.enrichment.md`
    KH (Dr. Khatri; clinician; fields: genetic, reproductive)
    ME (Mr. Mehra; authority; fields: genetic, reproductive)
    SA (Mr. Sawhney, the clinic's lawyer; legal; fields: genetic, reproductive)
    GV (Gita Verma; lay; fields: genetic, reproductive)
    KV (Kapil Verma; lay; fields: genetic, reproductive)
    DO (the doctor who diagnosed Amit; clinician; fields: none)
    LA (Lata, a fertility practitioner; clinician; fields: reproductive)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), reproductive (central), medical (mention)
- tt19798116 — Maybe Baby — dossier `runs/shared/run_l/dossiers/tt19798116.md`; enrichment `runs/shared/run_l/dossiers/tt19798116.enrichment.md`
    CE (Cecilie; legal; fields: reproductive)
    AN (Andreas; lay; fields: reproductive)
    LI (Liv; clinician; fields: reproductive)
    MA (Malte; lay; fields: reproductive)
    TS (Thorbjørn Sørensen; clinician, authority; fields: reproductive)
    MO (Mogens; authority; fields: reproductive)
    SC (the clinician at the scan; clinician; fields: medical)
    - fields: genetic (mention), reproductive (central), medical (relevant), psychological (mention)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b09-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b09-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
