You are practitioner coder practitioners-b08-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0223154 — Dogra Magra — dossier `runs/shared/run_r/dossiers/tt0223154.md`; enrichment `runs/shared/run_r/dossiers/tt0223154.enrichment.md`
    MA (Prof. Keishi Masaki; clinician, scientist, authority; fields: genetic, psychiatric)
    WA (Prof. Kyotaro Wakabayashi; clinician, scientist, authority; fields: genetic, psychiatric)
    - fields: genetic (central), medical (mention), psychiatric (central)
- tt0225219 — The Boys of St. Vincent: 15 Years Later — dossier `runs/shared/run_r/dossiers/tt0225219.md`; enrichment `runs/shared/run_r/dossiers/tt0225219.enrichment.md`
    PS (the psychiatrist; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (relevant)
- tt0276863 — Ten Days Without Love — dossier `runs/shared/run_r/dossiers/tt0276863.md`; enrichment `runs/shared/run_r/dossiers/tt0276863.enrichment.md`
    MI (Miguel Román; clinician; fields: medical, psychiatric)
    DA (David; clinician; fields: medical)
    - fields: medical (relevant), psychiatric (relevant)
- tt0289765 — Red Dragon — dossier `runs/shared/run_r/dossiers/tt0289765.md`; enrichment `runs/shared/run_r/dossiers/tt0289765.enrichment.md`
    LE (Dr Hannibal Lecter; clinician; fields: none)
    CI (Dr Frederick Chilton; clinician, scientist, authority; fields: psychiatric)
    - fields: genetic (mention), medical (mention), psychiatric (relevant), veterinary (mention)
- tt0290230 — Lathe of Heaven — dossier `runs/shared/run_r/dossiers/tt0290230.md`; enrichment `runs/shared/run_r/dossiers/tt0290230.enrichment.md`
    GE (George Orr; lay; fields: psychiatric)
    HA (Dr Haber; clinician, scientist; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b08-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b08-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
