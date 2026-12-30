You are practitioner coder practitioners-b12-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt13391058 — The Perilous Internet Ring — dossier `runs/shared/run_u/dossiers/tt13391058.md`; enrichment `runs/shared/run_u/dossiers/tt13391058.enrichment.md`
    TO (Professor Tong; clinician; fields: psychological)
    PS (the psychologist who sees Nuo; clinician; fields: psychological)
    - fields: medical (mention), psychological (central), mind_not_stated (mention)
- tt13863358 — Intervention — dossier `runs/shared/run_u/dossiers/tt13863358.md`; enrichment `runs/shared/run_u/dossiers/tt13863358.enrichment.md`
    BL (Blanca; clinician; fields: none)
    LE (Leisa; clinician; fields: psychological)
    CH (Christopher; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (mention), psychological (central)
- tt15815530 — God of Dreams — dossier `runs/shared/run_u/dossiers/tt15815530.md`; enrichment `runs/shared/run_u/dossiers/tt15815530.enrichment.md`
    KC (Kuji's counselor; clinician; fields: psychiatric, psychological)
    BR (Dr. Bonnie Roberts; clinician, authority; fields: psychological)
    - fields: genetic (mention), medical_research (mention), psychiatric (central), psychological (relevant)
- tt1591622 — 10½ — dossier `runs/shared/run_u/dossiers/tt1591622.md`; enrichment `runs/shared/run_u/dossiers/tt1591622.enrichment.md`
    GI (Gilles Séguin; clinician; fields: psychological)
    PS (the psychiatrist; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (relevant), psychological (central)
- tt17595262 — The Last Client — dossier `runs/shared/run_u/dossiers/tt17595262.md`; enrichment `runs/shared/run_u/dossiers/tt17595262.enrichment.md`
    SU (Susanne Hartmann; clinician; fields: psychological)
    - fields: genetic (mention), psychiatric (mention), psychological (central)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b12-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b12-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
