You are practitioner coder practitioners-b02-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0061409 — Creature with the Blue Hand — dossier `runs/shared/run_r/dossiers/tt0061409.md`; enrichment `runs/shared/run_r/dossiers/tt0061409.enrichment.md`
    MA (Dr. Albert Mangrove; clinician, authority; fields: psychiatric)
    RI (Richard Emerson (the Boss); lay; fields: psychiatric)
    DN (Nurse Dairen; clinician; fields: psychiatric)
    HA (Nurse Harris; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)
- tt0061496 — Prescription: Murder — dossier `runs/shared/run_r/dossiers/tt0061496.md`; enrichment `runs/shared/run_r/dossiers/tt0061496.enrichment.md`
    FL (Dr. Ray Flemming; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (relevant)
- tt0063515 — Rogue's Gallery — dossier `runs/shared/run_r/dossiers/tt0063515.md`; enrichment `runs/shared/run_r/dossiers/tt0063515.enrichment.md`
    VA (Valerie York; lay; fields: mind_not_stated)
    PE (Dr. Jonas Pettingill; clinician; fields: psychiatric)
    BE (Roy Benz; clinician, authority; fields: mind_not_stated)
    VD (Edmund Van Dermot; lay; fields: mind_not_stated)
    - fields: psychiatric (relevant), mind_not_stated (relevant)
- tt0067256 — The Case Is Closed, Forget It — dossier `runs/shared/run_r/dossiers/tt0067256.md`; enrichment `runs/shared/run_r/dossiers/tt0067256.enrichment.md`
    DR (the prison doctor who questions Vanzi; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (relevant)
- tt0067601 — The Possession of Joel Delaney — dossier `runs/shared/run_r/dossiers/tt0067601.md`; enrichment `runs/shared/run_r/dossiers/tt0067601.enrichment.md`
    ER (Dr. Erika Lorenz; clinician; fields: psychiatric)
    - fields: psychiatric (relevant)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b02-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b02-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
