You are practitioner coder practitioners-b06-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_a/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (4), each with the people to code (id, name, expertise, fields, units):**
- tt3121332 — Nasty Baby — dossier `runs/shared/run_a/dossiers/tt3121332.md`; enrichment `runs/shared/run_a/dossiers/tt3121332.enrichment.md`
    FR (Freddy; lay; fields: reproductive)
    PO (Polly; clinician; fields: reproductive)
    MO (Mo; lay; fields: reproductive)
    DR (Polly's doctor; clinician; fields: reproductive)
    - fields: genetic (mention), reproductive (central), medical (mention)
- tt4118626 — Heart of the Matter — dossier `runs/shared/run_a/dossiers/tt4118626.md`; enrichment `runs/shared/run_a/dossiers/tt4118626.enrichment.md`
    VI (Vincent Keller; clinician; fields: medical)
    JT (J.T. Forbes; scientist; fields: medical)
    GL (Dr. Glenroy; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central), psychological (relevant)
- tt6194850 — Zero 3 — dossier `runs/shared/run_a/dossiers/tt6194850.md`; enrichment `runs/shared/run_a/dossiers/tt6194850.enrichment.md`
    GI (Gintaras; authority; fields: medical)
    SA (Saulius; clinician; fields: medical)
    ME (the medic at the rehearsal; clinician; fields: medical)
    - fields: medical (relevant)
- tt7016284 — The Madman's Trial — dossier `runs/shared/run_a/dossiers/tt7016284.md`; enrichment `runs/shared/run_a/dossiers/tt7016284.enrichment.md`
    WA (William Agar; clinician; fields: psychiatric)
    RL (Robert Lessing; clinician; fields: medical, psychiatric)
    JS (John Sutton; clinician; fields: medical, psychiatric)
    CL (Caroline Lessing; lay; fields: psychiatric)
    NU (the nurse Harold attacks; clinician; fields: none)
    DU (Patrice Dupont; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), psychiatric (central), veterinary (mention)

**Write**, in `runs/shared/run_a/practitioners/practitioners-b06-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_a/practitioners/practitioners-b06-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
