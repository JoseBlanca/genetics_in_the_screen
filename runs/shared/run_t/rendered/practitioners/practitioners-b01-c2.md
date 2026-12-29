You are practitioner coder practitioners-b01-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_t/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0054033 — The Little Shop of Horrors — dossier `runs/shared/run_t/dossiers/tt0054033.md`; enrichment `runs/shared/run_t/dossiers/tt0054033.enrichment.md`
    SE (Seymour Krelboined; lay; fields: genetic, nature_practice)
    MU (Gravis Mushnick; lay; fields: nature_practice)
    FA (Dr. Phoebus Farb; clinician; fields: medical)
    - fields: genetic (relevant), medical (relevant), nature_study (mention), nature_practice (central)
- tt0091419 — Little Shop of Horrors — dossier `runs/shared/run_t/dossiers/tt0091419.md`; enrichment `runs/shared/run_t/dossiers/tt0091419.enrichment.md`
    SE (Seymour Krelborn; lay; fields: nature_practice)
    MU (Mr. Mushnik; lay; fields: nature_practice)
    OR (Orin Scrivello; clinician; fields: medical)
    PM (Patrick Martin; lay; fields: nature_practice)
    - fields: medical (relevant), nature_study (mention), nature_practice (central)
- tt0167203 — I Dreamed of Africa — dossier `runs/shared/run_t/dossiers/tt0167203.md`; enrichment `runs/shared/run_t/dossiers/tt0167203.enrichment.md`
    KU (Kuki Gallmann; lay; fields: nature_practice)
    PA (Paolo Gallmann; lay; fields: nature_practice)
    EM (Emanuele; lay; fields: nature_study)
    DE (Declan Fielding; lay; fields: nature_practice)
    - fields: medical (mention), veterinary (mention), nature_study (relevant), nature_practice (relevant)
- tt0201517 — Charisma — dossier `runs/shared/run_t/dossiers/tt0201517.md`; enrichment `runs/shared/run_t/dossiers/tt0201517.enrichment.md`
    YA (Goro Yabuike; investigator; fields: nature_practice)
    JI (Mitsuko Jinbo; scientist; fields: nature_study, nature_practice)
    KI (Kiriyama; lay; fields: nature_practice)
    DI (the late director of the sanatorium; clinician, authority; fields: nature_practice)
    - fields: genetic (mention), medical (mention), psychiatric (mention), nature_study (relevant), nature_practice (central)
- tt0301339 — Gentle Ben — dossier `runs/shared/run_t/dossiers/tt0301339.md`; enrichment `runs/shared/run_t/dossiers/tt0301339.enrichment.md`
    MA (Mark Wedloe; lay; fields: nature_practice)
    JA (Jack Wedloe; authority; fields: nature_practice)
    PE (Pete; authority; fields: nature_practice)
    CU (Cully; lay; fields: nature_practice)
    - fields: medical (mention), nature_study (mention), nature_practice (central)

**Write**, in `runs/shared/run_t/practitioners/practitioners-b01-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_t/practitioners/practitioners-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
