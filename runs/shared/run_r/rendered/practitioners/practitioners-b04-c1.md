You are practitioner coder practitioners-b04-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0082425 — Full Moon High — dossier `runs/shared/run_r/dossiers/tt0082425.md`; enrichment `runs/shared/run_r/dossiers/tt0082425.enrichment.md`
    BR (Dr. Jacob Brand; clinician; fields: psychiatric)
    - fields: medical (mention), medical_research (mention), psychiatric (relevant)
- tt0086637 — Zelig — dossier `runs/shared/run_r/dossiers/tt0086637.md`; enrichment `runs/shared/run_r/dossiers/tt0086637.enrichment.md`
    FL (Dr. Eudora Fletcher; clinician, scientist; fields: psychiatric)
    SI (Dr. Allan Sindell; clinician; fields: none)
    MY (Dr. Henry Mayerson; clinician; fields: none)
    - fields: medical (relevant), medical_research (mention), psychiatric (central)
- tt0091444 — I Like Bats — dossier `runs/shared/run_r/dossiers/tt0091444.md`; enrichment `runs/shared/run_r/dossiers/tt0091444.enrichment.md`
    JU (Professor Rudolf Jung; clinician, authority; fields: medical_research, psychiatric)
    SZ (Szulc; clinician; fields: psychiatric)
    WF (Professor Wolf; scientist, authority; fields: medical_research)
    - fields: medical (mention), medical_research (relevant), psychiatric (central)
- tt0092646 — Beyond Therapy — dossier `runs/shared/run_r/dossiers/tt0092646.md`; enrichment `runs/shared/run_r/dossiers/tt0092646.enrichment.md`
    ST (Stuart (Dr. Framingham); clinician; fields: psychiatric)
    CH (Charlotte (Mrs. Wallace); clinician; fields: psychiatric)
    - fields: psychiatric (central), mind_not_stated (mention)
- tt0094701 — Bad Dreams — dossier `runs/shared/run_r/dossiers/tt0094701.md`; enrichment `runs/shared/run_r/dossiers/tt0094701.enrichment.md`
    BE (Dr. Berrisford; clinician, scientist, authority; fields: psychiatric)
    KA (Dr. Alex Karmen; clinician; fields: psychiatric)
    CK (Karmen's colleague who reads the prescriptions; clinician; fields: none)
    - fields: medical (mention), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b04-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b04-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
