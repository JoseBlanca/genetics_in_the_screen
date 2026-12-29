You are practitioner coder practitioners-b01-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0029602 — Springtime in the Rockies — dossier `runs/shared/run_p/dossiers/tt0029602.md`; enrichment `runs/shared/run_p/dossiers/tt0029602.enrichment.md`
    SA (Sandra Knight; authority; fields: veterinary, nature_practice)
    AU (Gene Autry; lay; fields: nature_practice)
    MO (Thad Morgan; lay; fields: nature_practice)
    - fields: medical (mention), veterinary (relevant), nature_practice (relevant)
- tt0043682 — Ivory Hunter — dossier `runs/shared/run_p/dossiers/tt0043682.md`; enrichment `runs/shared/run_p/dossiers/tt0043682.enrichment.md`
    PA (Bob Payton; authority, operative; fields: nature_practice)
    GW (Gwyl Davies; lay; fields: nature_practice)
    VT (the vet; clinician; fields: veterinary)
    - fields: medical (mention), veterinary (relevant), nature_study (mention), nature_practice (central)
- tt0053177 — Poem of the Sea — dossier `runs/shared/run_p/dossiers/tt0053177.md`; enrichment `runs/shared/run_p/dossiers/tt0053177.enrichment.md`
    ZA (Savva Zarudny; authority, lay; fields: nature_practice)
    AR (Aristarkhov; engineer, authority; fields: nature_practice)
    GR (Grekov; engineer; fields: nature_practice)
    GL (Valeriy Golik; engineer; fields: nature_practice)
    - fields: medical (mention), nature_practice (central)
- tt0054033 — The Little Shop of Horrors — dossier `runs/shared/run_p/dossiers/tt0054033.md`; enrichment `runs/shared/run_p/dossiers/tt0054033.enrichment.md`
    SE (Seymour Krelboined; lay; fields: nature_practice)
    MU (Gravis Mushnick; lay; fields: nature_practice)
    FB (Dr. Phoebus Farb; clinician; fields: medical)
    - fields: genetic (mention), medical (relevant), nature_study (mention), nature_practice (central)
- tt0055793 — Big Red — dossier `runs/shared/run_p/dossiers/tt0055793.md`; enrichment `runs/shared/run_p/dossiers/tt0055793.enrichment.md`
    RE (Rene Dumont; lay; fields: veterinary, nature_practice)
    HA (James Haggin; authority; fields: veterinary)
    - fields: genetic (mention), veterinary (relevant), nature_practice (relevant)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b01-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
