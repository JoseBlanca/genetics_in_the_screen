You are practitioner coder practitioners-b13-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt1233519 — Caregiver — dossier `runs/shared/run_i/dossiers/tt1233519.md`; enrichment `runs/shared/run_i/dossiers/tt1233519.enrichment.md`
    SA (Sarah; lay; fields: medical)
    TE (Teddy; clinician; fields: medical)
    JO (Joseph; clinician; fields: medical)
    DB (Dr. Black; clinician; fields: medical)
    - fields: medical (central)
- tt1265647 — Ballistic — dossier `runs/shared/run_i/dossiers/tt1265647.md`; enrichment `runs/shared/run_i/dossiers/tt1265647.enrichment.md`
    MA (Dr. Ma; clinician; fields: medical)
    - fields: genetic (mention), medical (relevant)
- tt1281841 — Hare Ram — dossier `runs/shared/run_i/dossiers/tt1281841.md`; enrichment `runs/shared/run_i/dossiers/tt1281841.enrichment.md`
    ND (Naidamma; clinician; fields: medical)
    CD (the doctor who examines Ram as a child; clinician; fields: medical, mind_not_stated)
    DR (Dr. G. K. Reddy; clinician, scientist; fields: genetic, medical, medical_research)
    MN (G. Siva Reddy; authority; fields: genetic, medical, medical_research)
    OD (the doctor who attends Anjali; clinician; fields: medical, mind_not_stated)
    - fields: genetic (relevant), medical (relevant), medical_research (relevant), psychiatric (mention), mind_not_stated (relevant)
- tt1307410 — Execution Day — dossier `runs/shared/run_i/dossiers/tt1307410.md`; enrichment `runs/shared/run_i/dossiers/tt1307410.enrichment.md`
    PE (Dr Walter Penberthy; clinician; fields: medical)
    NU (Nurse Armstrong; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central), mind_not_stated (mention)
- tt1355627 — Evil Bong 2: King Bong — dossier `runs/shared/run_i/dossiers/tt1355627.md`; enrichment `runs/shared/run_i/dossiers/tt1355627.enrichment.md`
    VE (Velicity; clinician, scientist; fields: medical, medical_research)
    VF (Velicity's father; scientist; fields: medical_research)
    CY (Cyril; authority; fields: medical_research)
    - fields: medical (relevant), medical_research (relevant)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b13-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b13-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
