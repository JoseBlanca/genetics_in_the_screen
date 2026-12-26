You are practitioner coder practitioners-b03-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_b/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt11539996 — Relay — dossier `runs/shared/run_b/dossiers/tt11539996.md`; enrichment `runs/shared/run_b/dossiers/tt11539996.enrichment.md`
    SG (Sarah Grant; scientist, operative; fields: genetic)
    - fields: genetic (relevant), medical (relevant)
- tt2397461 — Clifford the Big Red Dog — dossier `runs/shared/run_b/dossiers/tt2397461.md`; enrichment `runs/shared/run_b/dossiers/tt2397461.enrichment.md`
    TI (Zac Tieran; authority; fields: genetic)
    AL (Albert; scientist; fields: genetic)
    - fields: genetic (relevant), veterinary (mention)
- tt27331322 — Le début du silence — dossier `runs/shared/run_b/dossiers/tt27331322.md`; enrichment `runs/shared/run_b/dossiers/tt27331322.enrichment.md`
    ND (the neurologist; clinician; fields: genetic, medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (relevant)
- tt6290584 — My Zoe — dossier `runs/shared/run_b/dossiers/tt6290584.md`; enrichment `runs/shared/run_b/dossiers/tt6290584.enrichment.md`
    IS (Isabelle; scientist; fields: genetic)
    HD (Dr. Haas; clinician; fields: medical)
    WI (Dr. Winter; clinician; fields: medical)
    KE (Keller; clinician; fields: medical)
    TH (Thomas Fischer; scientist, clinician, authority; fields: genetic)
    AT (Anton; not_stated; fields: genetic)
    - fields: genetic (central), reproductive (mention), medical (relevant)
- tt6931938 — Jenny — dossier `runs/shared/run_b/dossiers/tt6931938.md`; enrichment `runs/shared/run_b/dossiers/tt6931938.enrichment.md`
    JE (Jenny; operative; fields: genetic)
    DE (Derek; scientist, clinician, operative; fields: genetic, medical)
    MR (Marcy; scientist, clinician, operative; fields: medical)
    BO (Boyd; scientist, clinician, operative; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant)

**Write**, in `runs/shared/run_b/practitioners/practitioners-b03-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_b/practitioners/practitioners-b03-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
