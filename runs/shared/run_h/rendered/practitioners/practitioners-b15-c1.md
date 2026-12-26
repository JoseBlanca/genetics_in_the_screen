You are practitioner coder practitioners-b15-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt2592614 — Resident Evil: The Final Chapter — dossier `runs/shared/run_h/dossiers/tt2592614.md`; enrichment `runs/shared/run_h/dossiers/tt2592614.enrichment.md`
    MA (James Marcus; scientist, authority; fields: genetic, medical, medical_research)
    IS (Alexander Isaacs; scientist, authority; fields: genetic)
    DO (Doc; clinician; fields: medical)
    - fields: genetic (central), medical (relevant), medical_research (relevant)
- tt26424286 — Episode #1.8 — dossier `runs/shared/run_h/dossiers/tt26424286.md`; enrichment `runs/shared/run_h/dossiers/tt26424286.enrichment.md`
    DC (the doctor; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central)
- tt28301038 — Episode #1.8 — dossier `runs/shared/run_h/dossiers/tt28301038.md`; enrichment `runs/shared/run_h/dossiers/tt28301038.enrichment.md`
    HP (the daytime helper; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)
- tt2885524 — Episode #1.2 — dossier `runs/shared/run_h/dossiers/tt2885524.md`; enrichment `runs/shared/run_h/dossiers/tt2885524.enrichment.md`
    OP (Otto Powell; clinician; fields: medical)
    RT (Richard Truscott; clinician; fields: medical, psychiatric)
    JE (Jean Truscott; clinician; fields: medical)
    US (the hospital speaker who talks to Valerie; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), medical_research (mention), psychiatric (relevant)
- tt2912578 — Ankur Arora Murder Case — dossier `runs/shared/run_h/dossiers/tt2912578.md`; enrichment `runs/shared/run_h/dossiers/tt2912578.enrichment.md`
    AS (Viren Asthana; clinician, authority; fields: medical)
    RO (Romesh Sharma; clinician; fields: genetic, medical)
    RI (Riya Srivastava; clinician; fields: medical)
    RD (Rosina D'Costa; clinician; fields: medical)
    - fields: genetic (relevant; identification: yes), medical (central)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b15-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b15-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
