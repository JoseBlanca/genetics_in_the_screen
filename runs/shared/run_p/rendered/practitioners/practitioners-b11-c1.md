You are practitioner coder practitioners-b11-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0342735 — Manderlay — dossier `runs/shared/run_p/dossiers/tt0342735.md`; enrichment `runs/shared/run_p/dossiers/tt0342735.enrichment.md`
    GR (Grace; lay; fields: nature_practice)
    WH (Wilhelm; lay; fields: nature_practice)
    TI (Timothy; lay; fields: nature_practice)
    SM (Stanley Mays; lay; fields: nature_practice)
    - fields: medical (relevant), nature_practice (relevant)
- tt0386651 — Mountain Patrol — dossier `runs/shared/run_p/dossiers/tt0386651.md`; enrichment `runs/shared/run_p/dossiers/tt0386651.enrichment.md`
    RI (Ritai; operative, authority; fields: nature_practice)
    VT (the prisoner who had been a vet; clinician; fields: medical)
    - fields: medical (relevant), nature_practice (central)
- tt0421672 — Biotheraphy — dossier `runs/shared/run_p/dossiers/tt0421672.md`; enrichment `runs/shared/run_p/dossiers/tt0421672.enrichment.md`
    HI (Dr. Hirose; scientist, authority; fields: nature_study)
    DA (Dr. Date; scientist; fields: nature_study)
    MA (Mr. Maeda; scientist; fields: nature_study)
    TA (Ms. Tachibana (Mayumi); scientist; fields: nature_study)
    SH (Ms. Shiozawa; scientist; fields: none)
    SV (the survivor of the research group; scientist; fields: nature_study)
    - fields: nature_study (central), nature_practice (mention)
- tt0460592 — Udayon — dossier `runs/shared/run_p/dossiers/tt0460592.md`; enrichment `runs/shared/run_p/dossiers/tt0460592.enrichment.md`
    KU (Sooranad Kunju; lay; fields: nature_practice)
    PN (Ponnan; lay; fields: nature_practice)
    - fields: medical (mention), nature_practice (relevant)
- tt0487191 — Coral Reef Legend: Elfie of the Blue Sea — dossier `runs/shared/run_p/dossiers/tt0487191.md`; enrichment `runs/shared/run_p/dossiers/tt0487191.enrichment.md`
    NE (Neleus; authority, investigator; fields: nature_study)
    CM (Charisma; authority; fields: nature_practice)
    - fields: nature_study (relevant), nature_practice (central)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b11-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b11-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
