You are practitioner coder practitioners-b01-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/run_v/rules/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/run_v/rules/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_v/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0053200 — A Question of Infidelity — dossier `runs/shared/run_v/dossiers/tt0053200.md`; enrichment `runs/shared/run_v/dossiers/tt0053200.enrichment.md`
    MY (Mary Loring; lay; fields: reproductive)
    CA (Dr. Cameron; clinician, authority; fields: reproductive)
    DS (the doctor in Spain; clinician; fields: medical)
    - fields: genetic (mention), reproductive (central), medical (relevant)
- tt0074475 — Embryo — dossier `runs/shared/run_v/dossiers/tt0074475.md`; enrichment `runs/shared/run_v/dossiers/tt0074475.enrichment.md`
    HO (Dr. Paul Holliston; scientist, clinician; fields: reproductive, medical, medical_research, veterinary)
    NI (Dr. Nicole Holliston; scientist; fields: medical_research)
    MD (Martha Douglas; clinician; fields: veterinary)
    JW (Dr. Jim Winston; clinician, authority; fields: reproductive, medical_research)
    - fields: genetic (mention), reproductive (central), medical (relevant), medical_research (central), veterinary (relevant)
- tt5536610 — Private Life — dossier `runs/shared/run_v/dossiers/tt5536610.md`; enrichment `runs/shared/run_v/dossiers/tt5536610.enrichment.md`
    RA (Rachel Biegler; lay; fields: reproductive)
    RI (Richard Grimes; lay; fields: reproductive)
    SA (Sadie Barrett; lay; fields: reproductive)
    CH (Charlie Grimes; clinician; fields: none)
    DD (Dr. Dordick; clinician; fields: reproductive)
    DB (the doctor who explains Richard's blockage; clinician; fields: reproductive)
    RU (the second clinic doctor, "Dr. Russell"; clinician; fields: reproductive)
    EV (Sadie's evaluator; clinician; fields: none)
    - fields: genetic (mention), reproductive (central), medical (mention), mind_not_stated (mention)
- tt1621426 — Natural Selection — dossier `runs/shared/run_v/dossiers/tt1621426.md`; enrichment `runs/shared/run_v/dossiers/tt1621426.enrichment.md`
    
    - fields: reproductive (relevant), medical (relevant)
- tt2209159 — Modern Family: Aunt Mommy — dossier `runs/shared/run_v/dossiers/tt2209159.md`; enrichment `runs/shared/run_v/dossiers/tt2209159.enrichment.md`
    CL (Claire Dunphy; lay; fields: reproductive)
    MI (Mitchell Pritchett; lay; fields: reproductive)
    CA (Cameron Tucker; lay; fields: reproductive)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), reproductive (central)

**Write**, in `runs/shared/run_v/practitioners/practitioners-b01-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_v/practitioners/practitioners-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
