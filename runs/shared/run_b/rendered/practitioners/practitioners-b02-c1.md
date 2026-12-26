You are practitioner coder practitioners-b02-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_b/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0460745 — Chaos Theory — dossier `runs/shared/run_b/dossiers/tt0460745.md`; enrichment `runs/shared/run_b/dossiers/tt0460745.enrichment.md`
    DR (the doctor who gives the results; clinician; fields: genetic, medical)
    - fields: genetic (relevant), medical (relevant)
- tt0487928 — Dante 01 — dossier `runs/shared/run_b/dossiers/tt0487928.md`; enrichment `runs/shared/run_b/dossiers/tt0487928.enrichment.md`
    EL (Elisa; scientist, clinician; fields: genetic, psychiatric)
    PE (Perséphone; clinician, scientist; fields: psychiatric)
    CHA (Charon; authority; fields: genetic, psychiatric)
    - fields: genetic (central), medical (mention), psychiatric (central)
- tt0497532 — Bagi, the Monster of Mighty Nature — dossier `runs/shared/run_b/dossiers/tt0497532.md`; enrichment `runs/shared/run_b/dossiers/tt0497532.enrichment.md`
    YO (Professor Yoko Ishigami; scientist; fields: genetic)
    PC (the president of the SuperLife Center; authority, scientist; fields: genetic)
    PM (the President of Monica; authority; fields: genetic)
    - fields: genetic (central), reproductive (mention), medical (mention), veterinary (mention)
- tt0827559 — Place of Angels — dossier `runs/shared/run_b/dossiers/tt0827559.md`; enrichment `runs/shared/run_b/dossiers/tt0827559.enrichment.md`
    DD (Dr Denton; scientist; fields: genetic)
    JC (Judy Chapman; scientist; fields: genetic)
    CC (the Mysteron copy of Judy Chapman; operative; fields: genetic)
    CB (Captain Black; operative; fields: genetic)
    FA (Dr Fawn; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), medical (mention)
- tt0844894 — Species: The Awakening — dossier `runs/shared/run_b/dossiers/tt0844894.md`; enrichment `runs/shared/run_b/dossiers/tt0844894.enrichment.md`
    TH (Tom Hollander; scientist; fields: genetic, medical)
    FM (Forbes McGuire; scientist; fields: genetic, medical)
    - fields: genetic (central), reproductive (mention), medical (relevant)

**Write**, in `runs/shared/run_b/practitioners/practitioners-b02-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_b/practitioners/practitioners-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
