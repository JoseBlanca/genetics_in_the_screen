You are practitioner coder practitioners-b15-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt2069189 — An Unjust Death — dossier `runs/shared/run_r/dossiers/tt2069189.md`; enrichment `runs/shared/run_r/dossiers/tt2069189.enrichment.md`
    LL (Lloyd Lowery; clinician, investigator; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (relevant), psychological (mention), mind_not_stated (mention)
- tt2208020 — The Brain Man — dossier `runs/shared/run_r/dossiers/tt2208020.md`; enrichment `runs/shared/run_r/dossiers/tt2208020.enrichment.md`
    WA (Washiya Mariko; clinician; fields: psychiatric)
    DR (the director of the psychiatric department; clinician, authority; fields: psychiatric)
    UT (Utsumi; clinician; fields: psychiatric)
    AI (Dr Aizawa; clinician, scientist, authority; fields: psychiatric)
    PS (Midorikawa's psychiatrist; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)
- tt2243399 — Manasaare — dossier `runs/shared/run_r/dossiers/tt2243399.md`; enrichment `runs/shared/run_r/dossiers/tt2243399.enrichment.md`
    DC (the doctor who takes Devika's case; clinician; fields: psychiatric)
    BA (Balaji, asylum staff; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)
- tt27199947 — The Jane Mysteries: Inheritance Lost — dossier `runs/shared/run_r/dossiers/tt27199947.md`; enrichment `runs/shared/run_r/dossiers/tt27199947.enrichment.md`
    HW (Dr. Hawthorne; clinician; fields: psychiatric)
    - fields: psychiatric (central)
- tt3089978 — Sorrow and Joy — dossier `runs/shared/run_r/dossiers/tt3089978.md`; enrichment `runs/shared/run_r/dossiers/tt3089978.enrichment.md`
    BI (Birkemose; clinician; fields: psychiatric)
    LA (Ebba Larsen; clinician; fields: psychiatric)
    - fields: genetic (mention), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b15-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b15-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
