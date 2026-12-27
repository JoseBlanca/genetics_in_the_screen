You are practitioner coder practitioners-b05-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0096010 — Oil Gobblers — dossier `runs/shared/run_k/dossiers/tt0096010.md`; enrichment `runs/shared/run_k/dossiers/tt0096010.enrichment.md`
    SO (Dr. Ivo Soukup; scientist; fields: veterinary, nature_study)
    BA (Dr. Lubomír Bauer; scientist; fields: veterinary, nature_study)
    NE (Emil Nedbal; lay; fields: nature_study)
    MR (Jirka Mráz; lay; fields: nature_study)
    - fields: medical (mention), veterinary (relevant), nature_study (central)
- tt0104463 — Humanoids from Atlantis — dossier `runs/shared/run_k/dossiers/tt0104463.md`; enrichment `runs/shared/run_k/dossiers/tt0104463.enrichment.md`
    RA (Doctor Fredericka O. Ray; scientist; fields: nature_study)
    - fields: nature_study (relevant)
- tt0107027 — Godzilla vs. Mechagodzilla II — dossier `runs/shared/run_k/dossiers/tt0107027.md`; enrichment `runs/shared/run_k/dossiers/tt0107027.enrichment.md`
    OM (Professor Hiroshi Omae; scientist; fields: nature_study)
    AZ (Azusa Gojo; scientist; fields: nature_study)
    AO (Kazuma Aoki; engineer, operative; fields: nature_study)
    MI (Miki Saegusa; operative; fields: nature_study)
    - fields: nature_study (relevant)
- tt0107715 — Nukie — dossier `runs/shared/run_k/dossiers/tt0107715.md`; enrichment `runs/shared/run_k/dossiers/tt0107715.enrichment.md`
    GL (Dr. Norman Glynn; scientist, authority; fields: nature_study)
    RH (Dr. Barbara Rhinestone; scientist; fields: nature_study)
    HA (Dr. Eric Harvey; scientist; fields: nature_study)
    - fields: medical (mention), nature_study (relevant)
- tt0113682 — Loch Ness — dossier `runs/shared/run_k/dossiers/tt0113682.md`; enrichment `runs/shared/run_k/dossiers/tt0113682.enrichment.md`
    DE (Dr. Jonathan Dempsey; scientist; fields: nature_study)
    AF (Adrian Foote; scientist; fields: nature_study)
    AB (Dr. Abernathy; scientist; fields: nature_study)
    ME (Dr. Robert Mercer; scientist, authority; fields: nature_study)
    - fields: medical (mention), nature_study (central)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b05-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b05-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
