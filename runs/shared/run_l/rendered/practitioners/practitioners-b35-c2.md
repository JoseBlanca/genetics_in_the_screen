You are practitioner coder practitioners-b35-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt6156584 — Snowpiercer — dossier `runs/shared/run_l/dossiers/tt6156584.md`; enrichment `runs/shared/run_l/dossiers/tt6156584.enrichment.md`
    ME (Melanie Cavill; engineer, authority; fields: reproductive, medical_research; units: The Drawers, Alex's donor father)
    NM (Nima Rousseau; scientist; fields: medical_research; units: The cold treatment, The Gemini trials, Alex's donor father)
    KL (Henry Klimpt; clinician, scientist; fields: medical_research; units: The Drawers)
    JS (Jinju Seong; scientist; fields: medical_research; units: The Drawers)
    JO (Josie Wellstead; clinician; fields: none; units: The Drawers, The cold treatment)
    PE (Dr. Pelton; clinician; fields: medical; units: The Drawers, The cold treatment, S3E7 "Ouroboros")
    AU (Miss Audrey; clinician; fields: mind_not_stated; units: The Drawers, Audrey's Nightcar sessions)
    ZA (Zarah Ferami; lay; fields: genetic, mind_not_stated; units: The cold treatment, Audrey's Nightcar sessions)
    WI (Joseph Wilford; engineer, authority; fields: genetic, medical_research, mind_not_stated; units: The Drawers, The cold treatment, Audrey's Nightcar sessions)
    HW (Mrs. Headwood; scientist, clinician; fields: genetic, medical, medical_research; units: The cold treatment)
    HH (Mr. Headwood; scientist, clinician; fields: genetic, medical, medical_research; units: The cold treatment)
    MI (Admiral Anton Milius; operative, authority; fields: medical_research; units: The Gemini trials)
    - fields: The Drawers: medical (mention), medical_research (relevant); The cold treatment: genetic (central), medical (relevant), medical_research (central); The Gemini trials: medical_research (relevant); Audrey's Nightcar sessions: mind_not_stated (central); S3E7 "Ouroboros": medical (relevant); Alex's donor father: genetic (mention), reproductive (relevant)
    - settled storylines (units): The Drawers (arc: tt6900132, tt8157204, tt8157206, tt8157208, tt8157210, tt8157212, tt8157214, tt8157216, tt11162544, tt15215394, tt14979996, tt15079028, tt15061636); The cold treatment (arc: tt11146896, tt11165534, tt11165544, tt11165554, tt11170770, tt11162544, tt11162546, tt11162550, tt14979996, tt15215398, tt15127814, tt15061636, tt15155850, tt32020925, tt31805239, tt31805241, tt31805243, tt31805246, tt32020945); The Gemini trials (arc: tt31867311, tt31805239, tt31805241); Audrey's Nightcar sessions (arc: tt8157204, tt11162540, tt11162546, tt15127818); S3E7 "Ouroboros" (episode: tt15127818); Alex's donor father (arc: tt31805246, tt32020945)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b35-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b35-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
