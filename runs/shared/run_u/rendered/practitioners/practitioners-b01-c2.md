You are practitioner coder practitioners-b01-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0040444 — Hollow Triumph — dossier `runs/shared/run_u/dossiers/tt0040444.md`; enrichment `runs/shared/run_u/dossiers/tt0040444.enrichment.md`
    MU (John Muller; clinician; fields: psychological)
    BA (Dr. Victor Emil Bartok; clinician; fields: psychological)
    - fields: psychological (relevant)
- tt0057942 — Chi lavora è perduto (In capo al mondo) — dossier `runs/shared/run_u/dossiers/tt0057942.md`; enrichment `runs/shared/run_u/dossiers/tt0057942.enrichment.md`
    IN (the interviewer at AG; clinician; fields: psychological)
    PS (the psychiatrist in Geneva; clinician; fields: psychiatric)
    MW (the midwife; clinician; fields: medical)
    - fields: medical (relevant), psychiatric (relevant), psychological (relevant)
- tt0073615 — The Reincarnation of Peter Proud — dossier `runs/shared/run_u/dossiers/tt0073615.md`; enrichment `runs/shared/run_u/dossiers/tt0073615.enrichment.md`
    GO (Dr. Samuel Goodman; clinician, scientist; fields: psychological)
    SP (Dr. Spear; clinician; fields: none)
    - fields: medical (mention), psychiatric (mention), psychological (relevant), mind_not_stated (mention)
- tt0079660 — Old Boyfriends — dossier `runs/shared/run_u/dossiers/tt0079660.md`; enrichment `runs/shared/run_u/dossiers/tt0079660.enrichment.md`
    DI (Dianne Cruise (Brinks); clinician; fields: psychological)
    HF (Dr. Hoffman; clinician; fields: psychiatric)
    - fields: psychiatric (relevant), psychological (relevant)
- tt0087481 — Double Trouble — dossier `runs/shared/run_u/dossiers/tt0087481.md`; enrichment `runs/shared/run_u/dossiers/tt0087481.enrichment.md`
    VE (Dr. Albert Von Eisenberg; clinician; fields: psychological)
    - fields: genetic (mention), medical (mention), psychological (relevant)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b01-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
