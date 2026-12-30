You are practitioner coder practitioners-b10-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0990946 — Come in, No.1/This Situation/All in the Mind — dossier `runs/shared/run_u/dossiers/tt0990946.md`; enrichment `runs/shared/run_u/dossiers/tt0990946.enrichment.md`
    HE (the man calling himself Dr. Heiliger; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychological (relevant)
- tt10147266 — Avsnitt 7 — dossier `runs/shared/run_u/dossiers/tt10147266.md`; enrichment `runs/shared/run_u/dossiers/tt10147266.enrichment.md`
    JA (Jan Söderberg; clinician; fields: psychological)
    YL (Ylva Söderberg; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: reproductive (mention), psychological (relevant)
- tt1039085 — Episode #1.36 — dossier `runs/shared/run_u/dossiers/tt1039085.md`; enrichment `runs/shared/run_u/dossiers/tt1039085.enrichment.md`
    RE (Reuven Dagan; clinician; fields: psychological)
    NA (Na'ama Lerner; clinician; fields: none)
    PS (the psychologist of the told story; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychological (central)
- tt1052344 — Ça se soigne? — dossier `runs/shared/run_u/dossiers/tt1052344.md`; enrichment `runs/shared/run_u/dossiers/tt1052344.enrichment.md`
    GO (Dr. Goëborg; clinician; fields: none)
    PA (the psychoanalyst; clinician; fields: psychological)
    DO (the doctor after the collapse; clinician; fields: psychiatric)
    LA (Bertrand Lavoisière; clinician, scientist; fields: psychiatric)
    - fields: medical (mention), psychiatric (central), psychological (relevant)
- tt10887736 — Trip — dossier `runs/shared/run_u/dossiers/tt10887736.md`; enrichment `runs/shared/run_u/dossiers/tt10887736.enrichment.md`
    AL (Ally Larkin; clinician; fields: psychological)
    JN (the woman calling herself Jan Rollins; clinician; fields: psychological)
    HA (Dr. Harris; clinician; fields: none)
    - fields: medical (mention), psychological (central)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b10-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b10-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
