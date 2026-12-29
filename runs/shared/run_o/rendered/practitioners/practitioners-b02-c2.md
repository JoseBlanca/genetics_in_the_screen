You are practitioner coder practitioners-b02-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_o/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (3), each with the people to code (id, name, expertise, fields, units):**
- tt0612018 — Alpha Male — dossier `runs/shared/run_o/dossiers/tt0612018.md`; enrichment `runs/shared/run_o/dossiers/tt0612018.enrichment.md`
    RU (Russell Varon; investigator; fields: nature_practice)
    GA (Terrence Gale; authority; fields: genetic, medical)
    BA (Dr. Bates; clinician; fields: psychiatric)
    MD (the medic who examines the sick girl; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant), medical_research (relevant), psychiatric (relevant), nature_study (mention), nature_practice (relevant)
- tt1436562 — Rio — dossier `runs/shared/run_o/dossiers/tt1436562.md`; enrichment `runs/shared/run_o/dossiers/tt1436562.enrichment.md`
    TU (Túlio Monteiro; scientist, clinician, authority; fields: nature_practice)
    LI (Linda Gunderson; lay; fields: nature_practice)
    - fields: genetic (mention), veterinary (mention), nature_study (mention), nature_practice (relevant)
- tt8411144 — Kaappaan — dossier `runs/shared/run_o/dossiers/tt8411144.md`; enrichment `runs/shared/run_o/dossiers/tt8411144.enrichment.md`
    KA (Kathiravan (Kathir); operative; fields: nature_practice)
    MH (Rajan Mahadev; authority; fields: genetic, nature_study, nature_practice)
    SA (Satyendran; scientist; fields: nature_study)
    DR (the surgeon who operates on Anjali; clinician; fields: medical)
    - fields: genetic (relevant), medical (relevant), nature_study (relevant), nature_practice (relevant)

**Write**, in `runs/shared/run_o/practitioners/practitioners-b02-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_o/practitioners/practitioners-b02-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
