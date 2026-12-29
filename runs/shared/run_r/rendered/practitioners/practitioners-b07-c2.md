You are practitioner coder practitioners-b07-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0135444 — Help Me... I'm Possessed — dossier `runs/shared/run_r/dossiers/tt0135444.md`; enrichment `runs/shared/run_r/dossiers/tt0135444.enrichment.md`
    BL (Dr. Arthur Blackwood; clinician, scientist, authority; fields: psychiatric)
    EL (Eleanor; clinician; fields: psychiatric)
    - fields: psychiatric (central)
- tt0142431 — Khamoshi — dossier `runs/shared/run_r/dossiers/tt0142431.md`; enrichment `runs/shared/run_r/dossiers/tt0142431.enrichment.md`
    CO (the Colonel (Colonel Sahab); clinician, scientist, authority; fields: psychiatric)
    RA (Radha; clinician; fields: psychiatric)
    BE (Beena; clinician; fields: psychiatric)
    RI (Dr. Rai; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)
- tt0143826 — Raptus — dossier `runs/shared/run_r/dossiers/tt0143826.md`; enrichment `runs/shared/run_r/dossiers/tt0143826.enrichment.md`
    DR (the director of the criminal asylum of St. Anselmo; clinician, authority; fields: psychiatric)
    - fields: genetic (relevant), psychiatric (central)
- tt0180073 — Quills — dossier `runs/shared/run_r/dossiers/tt0180073.md`; enrichment `runs/shared/run_r/dossiers/tt0180073.enrichment.md`
    CM (the Abbé de Coulmier; clinician, authority; fields: psychiatric)
    RC (Dr. Royer-Collard; clinician, authority; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)
- tt0185371 — House on Haunted Hill — dossier `runs/shared/run_r/dossiers/tt0185371.md`; enrichment `runs/shared/run_r/dossiers/tt0185371.enrichment.md`
    VA (Dr. Richard B. Vannacutt; clinician, scientist, authority; fields: medical_research, psychiatric)
    BL (Donald Blackburn; clinician; fields: none)
    - fields: medical (mention), medical_research (relevant), psychiatric (relevant)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b07-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b07-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
