You are practitioner coder practitioners-b01-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0038202 — A Friend Will Come Tonight — dossier `runs/shared/run_r/dossiers/tt0038202.md`; enrichment `runs/shared/run_r/dossiers/tt0038202.enrichment.md`
    LE (Dr Lestrade; clinician, authority; fields: medical, psychiatric)
    BE (Béatrice; clinician; fields: medical)
    - fields: genetic (mention), medical (relevant), medical_research (mention), psychiatric (relevant), nature_study (mention)
- tt0043668 — I'll Never Forget You — dossier `runs/shared/run_r/dossiers/tt0043668.md`; enrichment `runs/shared/run_r/dossiers/tt0043668.enrichment.md`
    PS (Peter Standish; scientist; fields: none)
    WS (Sir William Sutherland; clinician, authority; fields: psychiatric)
    - fields: medical (mention), psychiatric (relevant)
- tt0051732 — Home Before Dark — dossier `runs/shared/run_r/dossiers/tt0051732.md`; enrichment `runs/shared/run_r/dossiers/tt0051732.enrichment.md`
    DC (Dr Collins; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)
- tt0056428 — Der rote Rausch — dossier `runs/shared/run_r/dossiers/tt0056428.md`; enrichment `runs/shared/run_r/dossiers/tt0056428.enrichment.md`
    LI (Professor Lindner; clinician, authority; fields: psychiatric)
    - fields: psychiatric (central)
- tt0058468 — Die Physiker — dossier `runs/shared/run_r/dossiers/tt0058468.md`; enrichment `runs/shared/run_r/dossiers/tt0058468.enrichment.md`
    VZ (Dr. Mathilde von Zahnd; clinician, authority; fields: psychiatric)
    MO (Johann Wilhelm Möbius; scientist; fields: none)
    NE (Herbert Georg Beutler ("Newton") / Alec Jasper Kilton; scientist, operative; fields: none)
    EI (Ernst Heinrich Ernesti ("Einstein") / Joseph Eisler; scientist, operative; fields: none)
    MS (Monika Stettler; clinician; fields: psychiatric)
    IS (Irene Straub; clinician; fields: psychiatric)
    DM (Dorothea Moser; clinician; fields: psychiatric)
    - fields: psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b01-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
