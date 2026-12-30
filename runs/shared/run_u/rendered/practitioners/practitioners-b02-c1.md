You are practitioner coder practitioners-b02-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0087522 — The Other Side of Gentleman — dossier `runs/shared/run_u/dossiers/tt0087522.md`; enrichment `runs/shared/run_u/dossiers/tt0087522.enrichment.md`
    UC (Uncle Chiu; lay; fields: psychological)
    JJ (Jo Jo; lay; fields: psychological)
    - fields: medical (mention), psychological (central)
- tt0087789 — Next of Kin — dossier `runs/shared/run_u/dossiers/tt0087789.md`; enrichment `runs/shared/run_u/dossiers/tt0087789.enrichment.md`
    TF (the Fosters' therapist; clinician; fields: psychological)
    TD (the Deryans' therapist; clinician; fields: psychological)
    - fields: medical (mention), psychological (relevant)
- tt0091553 — You'll Die at Midnight — dossier `runs/shared/run_u/dossiers/tt0091553.md`; enrichment `runs/shared/run_u/dossiers/tt0091553.enrichment.md`
    AN (Anna Berardi; clinician, scientist; fields: psychological)
    - fields: medical (mention), psychiatric (mention), psychological (relevant)
- tt0094794 — The Brain — dossier `runs/shared/run_u/dossiers/tt0094794.md`; enrichment `runs/shared/run_u/dossiers/tt0094794.enrichment.md`
    BL (Dr Anthony Blake; clinician, scientist, authority; fields: psychological)
    VV (Vivian; clinician; fields: psychological)
    VA (Varna; clinician, operative; fields: psychological)
    OB (the colleague who objects; scientist; fields: none)
    - fields: medical (mention), psychological (central)
- tt0095679 — Maxie — dossier `runs/shared/run_u/dossiers/tt0095679.md`; enrichment `runs/shared/run_u/dossiers/tt0095679.enrichment.md`
    DR (the doctor; clinician; fields: medical)
    SF (Sandy Ford; clinician; fields: medical)
    - fields: medical (relevant), psychological (mention)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b02-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
