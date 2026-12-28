You are practitioner coder practitioners-b13-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt4171032 — World of Tomorrow — dossier `runs/shared/run_l/dossiers/tt4171032.md`; enrichment `runs/shared/run_l/dossiers/tt4171032.enrichment.md`
    EP (Emily Prime; lay; fields: genetic)
    - fields: genetic (central)
- tt4511566 — Navy Seals vs. Zombies — dossier `runs/shared/run_l/dossiers/tt4511566.md`; enrichment `runs/shared/run_l/dossiers/tt4511566.enrichment.md`
    RB (Rebecca, the scientist Thomas calls her asset; scientist; fields: medical_research)
    TH (Stacy Thomas; operative, authority; fields: medical_research)
    - fields: genetic (relevant), medical (mention), medical_research (relevant)
- tt4881806 — Jurassic World: Fallen Kingdom — dossier `runs/shared/run_l/dossiers/tt4881806.md`; enrichment `runs/shared/run_l/dossiers/tt4881806.enrichment.md`
    HM (John Hammond; authority; fields: genetic)
    LW (Sir Benjamin Lockwood; authority; fields: genetic)
    MI (Eli Mills; authority; fields: genetic)
    WU (Henry Wu; scientist; fields: genetic)
    OW (Owen Grady; scientist; fields: nature_study)
    ZI (Zia Rodriguez; clinician; fields: veterinary)
    MC (Ian Malcolm; scientist; fields: none)
    - fields: genetic (central), veterinary (relevant), nature_study (relevant)
- tt4913936 — Red Ash: Magicicada — dossier `runs/shared/run_l/dossiers/tt4913936.md`; enrichment `runs/shared/run_l/dossiers/tt4913936.enrichment.md`
    
    - fields: genetic (relevant), medical (mention)
- tt4981404 — Inspector Gadget "Double O'Penny/We Heart Gadget" — dossier `runs/shared/run_l/dossiers/tt4981404.md`; enrichment `runs/shared/run_l/dossiers/tt4981404.enrichment.md`
    TA (Talon; operative; fields: genetic)
    DC (Dr. Claw; authority; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b13-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b13-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
