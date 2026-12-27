You are practitioner coder practitioners-b15-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt1593295 — Vital Signs — dossier `runs/shared/run_i/dossiers/tt1593295.md`; enrichment `runs/shared/run_i/dossiers/tt1593295.enrichment.md`
    SI (Simone Léger; clinician; fields: medical)
    - fields: medical (central), psychological (mention)
- tt1698097 — There's Only One Way to Try a Case — dossier `runs/shared/run_i/dossiers/tt1698097.md`; enrichment `runs/shared/run_i/dossiers/tt1698097.enrichment.md`
    BA (Dr. Barrera; clinician; fields: psychiatric)
    ER (Howard Erickson; authority; fields: psychiatric)
    CO (Coupet; authority; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical_research (relevant), psychiatric (relevant), psychological (mention)
- tt1704300 — Episode #1.2 — dossier `runs/shared/run_i/dossiers/tt1704300.md`; enrichment `runs/shared/run_i/dossiers/tt1704300.enrichment.md`
    JS (Jon Smith; scientist, operative; fields: medical_research)
    SP (Sophie Amsden; scientist; fields: medical_research)
    MJ (Marcel, Dr Jolivet; scientist; fields: medical_research)
    FA (Tom Fancher; clinician; fields: medical)
    HA (Ghalib Hassan; operative; fields: genetic)
    AD (Palmer Addison; operative; fields: genetic)
    HD (Steven Haldane; authority; fields: genetic, medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant), medical_research (central)
- tt1710900 — Stripperland — dossier `runs/shared/run_i/dossiers/tt1710900.md`; enrichment `runs/shared/run_i/dossiers/tt1710900.enrichment.md`
    LO (Doctor Logan; scientist; fields: genetic, medical_research)
    - fields: genetic (relevant), medical_research (relevant)
- tt17219484 — Clock — dossier `runs/shared/run_i/dossiers/tt17219484.md`; enrichment `runs/shared/run_i/dossiers/tt17219484.enrichment.md`
    SI (Dr. Elizabeth Simmons; clinician, scientist, authority; fields: medical, medical_research, psychological)
    WE (Dr. Webber; clinician; fields: medical)
    AN (Annika; clinician; fields: medical_research, psychological)
    AI (Aidan Patel; clinician; fields: none)
    - fields: reproductive (mention), medical (relevant), medical_research (central), psychological (relevant)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b15-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b15-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
