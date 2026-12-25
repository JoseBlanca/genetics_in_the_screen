You are practitioner coder practitioners-b02-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_a/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0109193 — The Babymaker: The Dr. Cecil Jacobson Story — dossier `runs/shared/run_a/dossiers/tt0109193.md`; enrichment `runs/shared/run_a/dossiers/tt0109193.enrichment.md`
    JA (Dr. Cecil Jacobson; clinician; fields: reproductive, medical)
    MB (Mary Bennett; lay; fields: reproductive)
    SU (Sue Castellano; lay; fields: reproductive)
    BI (Bill Castellano; lay; fields: reproductive)
    MS (Dr. Mason; clinician; fields: medical)
    US (the independent ultrasound specialist; clinician; fields: medical)
    EM (the former employee; clinician; fields: none)
    - fields: genetic (relevant), reproductive (central), medical (relevant)
- tt0121490 — I Don't Give a Damn — dossier `runs/shared/run_a/dossiers/tt0121490.md`; enrichment `runs/shared/run_a/dossiers/tt0121490.enrichment.md`
    DR (the ward doctor; clinician; fields: medical)
    ME (the field medic; clinician; fields: medical)
    - fields: medical (relevant)
- tt0251474 — What Makes a Family — dossier `runs/shared/run_a/dossiers/tt0251474.md`; enrichment `runs/shared/run_a/dossiers/tt0251474.enrichment.md`
    JN (Janine Nielssen; clinician; fields: reproductive, medical)
    SA (Sandy Cataldi; lay; fields: reproductive)
    CD (the clinic doctor; clinician; fields: reproductive)
    PE (Peter; clinician; fields: medical)
    AN (Andrew; clinician; fields: medical)
    GA (Dr. Gage; clinician; fields: psychiatric)
    - fields: genetic (mention), reproductive (relevant), medical (relevant), psychiatric (relevant)
- tt0527351 — Bad Fortune — dossier `runs/shared/run_a/dossiers/tt0527351.md`; enrichment `runs/shared/run_a/dossiers/tt0527351.enrichment.md`
    SF (Sally Flanagan; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (mention), psychological (central)
- tt0582375 — Dark Victory — dossier `runs/shared/run_a/dossiers/tt0582375.md`; enrichment `runs/shared/run_a/dossiers/tt0582375.enrichment.md`
    FC (Frasier Crane; clinician; fields: psychiatric)
    NC (Niles Crane; clinician; fields: psychiatric)
    DA (Daphne Moon; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (central)

**Write**, in `runs/shared/run_a/practitioners/practitioners-b02-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_a/practitioners/practitioners-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
