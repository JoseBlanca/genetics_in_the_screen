You are practitioner coder practitioners-b09-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0201517 — Charisma — dossier `runs/shared/run_p/dossiers/tt0201517.md`; enrichment `runs/shared/run_p/dossiers/tt0201517.enrichment.md`
    JI (Mitsuko Jinbo; scientist; fields: nature_study, nature_practice)
    KI (Kiriyama; lay; fields: nature_practice)
    YA (Goro Yabuike; investigator; fields: nature_practice)
    NK (Nakasone; authority; fields: nature_study, nature_practice)
    DI (the late director of the sanatorium; clinician, authority; fields: nature_practice)
    - fields: genetic (mention), medical (mention), psychiatric (mention), nature_study (relevant), nature_practice (central)
- tt0245299 — The Mumbo Jumbo — dossier `runs/shared/run_p/dossiers/tt0245299.md`; enrichment `runs/shared/run_p/dossiers/tt0245299.enrichment.md`
    BO (Lucifer Bounder; authority; fields: nature_practice)
    AR (Archie; engineer; fields: nature_practice)
    - fields: genetic (mention), psychological (mention), nature_practice (relevant)
- tt0253556 — Reign of Fire — dossier `runs/shared/run_p/dossiers/tt0253556.md`; enrichment `runs/shared/run_p/dossiers/tt0253556.enrichment.md`
    QU (Quinn Abercromby; lay; fields: nature_practice)
    VZ (Denton Van Zan; operative, authority; fields: nature_study, nature_practice)
    AL (Alex Jensen; operative; fields: nature_study, nature_practice)
    ED (Eddie; lay; fields: nature_practice)
    - fields: medical (mention), nature_study (relevant), nature_practice (relevant)
- tt0259685 — Tremors 3: Back to Perfection — dossier `runs/shared/run_p/dossiers/tt0259685.md`; enrichment `runs/shared/run_p/dossiers/tt0259685.enrichment.md`
    BU (Burt Gummer; operative; fields: nature_study, nature_practice)
    JA (Jack Sawyer; lay; fields: nature_study, nature_practice)
    JO (Jodi Chang; lay; fields: nature_study, nature_practice)
    MG (Miguel; lay; fields: nature_study, nature_practice)
    NA (Nancy; lay; fields: nature_study)
    MI (Mindy; lay; fields: nature_study)
    ME (Dr. Andrew Merliss; scientist, authority; fields: nature_study, nature_practice)
    ST (Agent Frank Statler; authority; fields: nature_study, nature_practice)
    RU (Agent Rusk; authority; fields: nature_study, nature_practice)
    - fields: genetic (mention), nature_study (relevant), nature_practice (relevant)
- tt0284769 — Askari — dossier `runs/shared/run_p/dossiers/tt0284769.md`; enrichment `runs/shared/run_p/dossiers/tt0284769.enrichment.md`
    PA (Paula McKinley; scientist; fields: nature_study, nature_practice)
    JS (Joss McKinley; authority, operative; fields: nature_study, nature_practice)
    PK (Patrick Khumalo; authority; fields: nature_practice)
    - fields: nature_study (relevant), nature_practice (central)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b09-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b09-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
