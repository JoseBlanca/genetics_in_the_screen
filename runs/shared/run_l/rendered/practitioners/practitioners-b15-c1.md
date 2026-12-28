You are practitioner coder practitioners-b15-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt6462750 — Glass Garden — dossier `runs/shared/run_l/dossiers/tt6462750.md`; enrichment `runs/shared/run_l/dossiers/tt6462750.enrichment.md`
    JY (Lee Jae-yeon; scientist; fields: genetic, medical_research)
    JU (Professor Jung; scientist, authority; fields: genetic, medical_research)
    SH (Choi Soo-hee; scientist; fields: medical_research)
    DR (Ji-hun's doctor; clinician; fields: none)
    - fields: genetic (central), medical (mention), medical_research (central), nature_study (mention)
- tt6522668 — Diamantino — dossier `runs/shared/run_l/dossiers/tt6522668.md`; enrichment `runs/shared/run_l/dossiers/tt6522668.enrichment.md`
    LA (Dr. Matilde Lamborghini; scientist, clinician; fields: genetic, medical_research)
    MF (Minister Ferro, director of the ministry of propaganda; authority; fields: genetic, medical_research)
    HG (Helena Guerra; authority; fields: genetic, medical_research)
    - fields: genetic (central), medical (mention), medical_research (relevant)
- tt6855372 — Unit 42 "Connectée" — dossier `runs/shared/run_l/dossiers/tt6855372.md`; enrichment `runs/shared/run_l/dossiers/tt6855372.enrichment.md`
    FA (Fabienne Magnot; scientist; fields: genetic, medical_research)
    BO (Corentin Bonami; scientist, clinician; fields: medical, medical_research)
    DN (the NanoTec director; authority; fields: genetic, medical_research)
    RV (Henry Ravet; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (relevant), medical_research (central), veterinary (mention)
- tt7400998 — LX 2048 — dossier `runs/shared/run_l/dossiers/tt7400998.md`; enrichment `runs/shared/run_l/dossiers/tt7400998.enrichment.md`
    RE (Reena Bird; lay; fields: genetic)
    RR (the replica of Reena; lay; fields: genetic)
    ST (Donald Stein; scientist; fields: genetic)
    RH (Dr. Rhys; clinician; fields: genetic, medical)
    DM (Dr. Maple; clinician; fields: none)
    - fields: genetic (central), medical (relevant), medical_research (mention), psychiatric (relevant), psychological (mention)
- tt7638994 — Corporate Prey — dossier `runs/shared/run_l/dossiers/tt7638994.md`; enrichment `runs/shared/run_l/dossiers/tt7638994.enrichment.md`
    
    - fields: genetic (relevant)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b15-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b15-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
