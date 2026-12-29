You are practitioner coder practitioners-b01-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_o/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0062322 — Dry Summer — dossier `runs/shared/run_o/dossiers/tt0062322.md`; enrichment `runs/shared/run_o/dossiers/tt0062322.enrichment.md`
    OS (Osman; lay; fields: nature_practice)
    HA (Hasan; lay; fields: nature_practice)
    - fields: medical (mention), nature_practice (central)
- tt0093117 — Tadpole and the Whale — dossier `runs/shared/run_o/dossiers/tt0093117.md`; enrichment `runs/shared/run_o/dossiers/tt0093117.enrichment.md`
    DA (Daphne (Tadpole); lay; fields: nature_study, nature_practice)
    AN (Anne; scientist; fields: nature_study)
    - fields: medical_research (mention), nature_study (central), nature_practice (relevant)
- tt0102545 — No Telling — dossier `runs/shared/run_o/dossiers/tt0102545.md`; enrichment `runs/shared/run_o/dossiers/tt0102545.enrichment.md`
    GE (Geoffrey Gaines; scientist; fields: medical_research)
    AL (Alex Vine; scientist; fields: nature_practice)
    SI (Simon Raft; authority; fields: medical_research)
    CB (Chuck Boyd; lay; fields: nature_practice)
    PW (Paul White; lay; fields: nature_practice)
    - fields: genetic (mention), medical (mention), medical_research (central), nature_study (mention), nature_practice (relevant)
- tt0183620 — Out of the Wilderness — dossier `runs/shared/run_o/dossiers/tt0183620.md`; enrichment `runs/shared/run_o/dossiers/tt0183620.enrichment.md`
    ME (Melissa Talbot; lay; fields: nature_study)
    BY (Professor Ernest C. Byrd; scientist; fields: nature_study)
    DR (Melissa's doctor; clinician; fields: medical)
    NB (Nurse Blakely; clinician; fields: medical)
    - fields: medical (relevant), nature_study (relevant), nature_practice (mention)
- tt0488320 — Negadon: The Monster from Mars — dossier `runs/shared/run_o/dossiers/tt0488320.md`; enrichment `runs/shared/run_o/dossiers/tt0488320.enrichment.md`
    NA (Ryuichi Narasaki; scientist, engineer; fields: none)
    - fields: nature_study (mention), nature_practice (relevant)

**Write**, in `runs/shared/run_o/practitioners/practitioners-b01-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_o/practitioners/practitioners-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
