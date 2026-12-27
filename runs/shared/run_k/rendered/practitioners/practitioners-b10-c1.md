You are practitioner coder practitioners-b10-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0435617 — Chupacabra Terror — dossier `runs/shared/run_k/dossiers/tt0435617.md`; enrichment `runs/shared/run_k/dossiers/tt0435617.enrichment.md`
    PE (Dr. Peña; scientist; fields: nature_study)
    - fields: nature_study (central)
- tt0457400 — Land of the Lost — dossier `runs/shared/run_k/dossiers/tt0457400.md`; enrichment `runs/shared/run_k/dossiers/tt0457400.enrichment.md`
    MA (Dr. Rick Marshall; scientist; fields: nature_study)
    HO (Holly Cantrell; scientist; fields: nature_study)
    - fields: genetic (mention), medical (mention), nature_study (relevant)
- tt0473105 — Vampire Bats — dossier `runs/shared/run_k/dossiers/tt0473105.md`; enrichment `runs/shared/run_k/dossiers/tt0473105.enrichment.md`
    MR (Dr. Maddy Rierdon; scientist; fields: nature_study)
    DD (Dan Dryer; scientist; fields: nature_study)
    SC (Schuster, the warden; authority; fields: nature_study)
    - fields: genetic (mention), medical (mention), nature_study (central)
- tt0686860 — Across the Andes by Frog — dossier `runs/shared/run_k/dossiers/tt0686860.md`; enrichment `runs/shared/run_k/dossiers/tt0686860.enrichment.md`
    SN (Captain Walter Snetterton; scientist, operative; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (central)
- tt0688949 — Seeds of Time — dossier `runs/shared/run_k/dossiers/tt0688949.md`; enrichment `runs/shared/run_k/dossiers/tt0688949.enrichment.md`
    EP (Edwin Pargeter; scientist; fields: nature_study)
    RO (Rosemary Boxer; scientist, investigator; fields: nature_study)
    LT (Laura Thyme; investigator, lay; fields: nature_study)
    TS (Trevor Squires; scientist; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), medical_research (mention), nature_study (central)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b10-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b10-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
