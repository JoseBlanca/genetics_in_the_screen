You are practitioner coder practitioners-b07-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0363801 — Princesse Marie — dossier `runs/shared/run_u/dossiers/tt0363801.md`; enrichment `runs/shared/run_u/dossiers/tt0363801.enrichment.md`
    MB (Marie Bonaparte; lay; fields: psychological)
    SF (Sigmund Freud; clinician, scientist; fields: psychological)
    AF (Anna Freud; clinician; fields: psychological)
    LO (Rudolph Loewenstein; clinician; fields: psychological)
    LA (Laforgue; clinician; fields: psychological)
    HB (the doctor who operates on Marie (Halban); clinician; fields: medical)
    JE (Jean; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), psychiatric (mention), psychological (central), veterinary (mention)
- tt0380479 — Raped by an Angel 3: Sexual Fantasy of the Chief Executive — dossier `runs/shared/run_u/dossiers/tt0380479.md`; enrichment `runs/shared/run_u/dossiers/tt0380479.enrichment.md`
    HO (Ho Wai-Yee; clinician; fields: psychological)
    PR (the professor of psychology; scientist, clinician; fields: psychological)
    - fields: genetic (relevant; identification: yes), medical (mention), psychiatric (mention), psychological (central)
- tt0408199 — Cry in the Woods — dossier `runs/shared/run_u/dossiers/tt0408199.md`; enrichment `runs/shared/run_u/dossiers/tt0408199.enrichment.md`
    SA (Sara Rask; clinician; fields: psychological)
    - fields: psychiatric (relevant), psychological (relevant)
- tt0420133 — R20 — dossier `runs/shared/run_u/dossiers/tt0420133.md`; enrichment `runs/shared/run_u/dossiers/tt0420133.enrichment.md`
    GR (Gregory; clinician; fields: medical, psychological)
    TH (Thomas (R20); clinician; fields: psychological)
    IR (Irma Esbenhower; clinician; fields: medical)
    - fields: medical (relevant), psychological (relevant)
- tt0425395 — Relative Strangers — dossier `runs/shared/run_u/dossiers/tt0425395.md`; enrichment `runs/shared/run_u/dossiers/tt0425395.enrichment.md`
    RC (Richard Clayton; lay; fields: genetic, psychological)
    - fields: genetic (central), medical (mention), psychological (relevant)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b07-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b07-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
