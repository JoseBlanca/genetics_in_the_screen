You are practitioner coder practitioners-b01-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_j/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0044917 — Amazing Monsieur Fabre — dossier `runs/shared/run_j/dossiers/tt0044917.md`; enrichment `runs/shared/run_j/dossiers/tt0044917.enrichment.md`
    HF (Jean-Henri Fabre; scientist; fields: nature_study)
    JU (Jules Fabre, his son; lay; fields: nature_study)
    MI (John Stuart Mill; lay; fields: nature_study)
    DA (Charles Darwin; scientist; fields: nature_study)
    - fields: medical (mention), nature_study (central)
- tt0046876 — Creature from the Black Lagoon — dossier `runs/shared/run_j/dossiers/tt0046876.md`; enrichment `runs/shared/run_j/dossiers/tt0046876.enrichment.md`
    MA (Dr Carl Maia; scientist; fields: nature_study)
    DR (Dr David Reed; scientist; fields: nature_study)
    MW (Dr Mark Williams; scientist, authority; fields: nature_study)
    KL (Kay Lawrence; scientist; fields: nature_study)
    TH (Dr Edwin Thompson; scientist; fields: nature_study)
    - fields: medical (mention), nature_study (central)
- tt0052667 — Caltiki, the Immortal Monster — dossier `runs/shared/run_j/dossiers/tt0052667.md`; enrichment `runs/shared/run_j/dossiers/tt0052667.enrichment.md`
    JF (Prof. John Fielding; scientist; fields: medical, nature_study)
    RO (Prof. Rodriguez; scientist; fields: nature_study)
    NI (Nieto; scientist; fields: none)
    UL (Ulmer; scientist; fields: none)
    AS (an astronomer; scientist; fields: none)
    - fields: medical (relevant), nature_study (relevant)
- tt0067482 — A New Leaf — dossier `runs/shared/run_j/dossiers/tt0067482.md`; enrichment `runs/shared/run_j/dossiers/tt0067482.enrichment.md`
    HN (Henrietta Lowell; scientist; fields: nature_study)
    WA (Wagner, at the University of Michigan; scientist; fields: nature_study)
    - fields: genetic (mention), nature_study (relevant)
- tt0069005 — Night of the Lepus — dossier `runs/shared/run_j/dossiers/tt0069005.md`; enrichment `runs/shared/run_j/dossiers/tt0069005.enrichment.md`
    RB (Roy Bennett; scientist; fields: genetic, nature_study)
    GB (Gerry Bennett; scientist; fields: genetic, nature_study)
    EC (Elgin Clark, college president; authority; fields: nature_study)
    DD (Dr Dirkson; scientist; fields: genetic)
    LE (Dr Leopold; scientist; fields: none)
    DM (the doctor who attends Amanda; clinician; fields: none)
    - fields: genetic (central), medical (mention), medical_research (mention), veterinary (mention), nature_study (relevant)

**Write**, in `runs/shared/run_j/practitioners/practitioners-b01-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_j/practitioners/practitioners-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
