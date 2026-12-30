You are practitioner coder practitioners-b04-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0119143 — Forgotten Sins — dossier `runs/shared/run_u/dossiers/tt0119143.md`; enrichment `runs/shared/run_u/dossiers/tt0119143.enrichment.md`
    OF (Dr. Richard Ofshe; scientist; fields: psychological)
    KE (Dr. Kelson; clinician; fields: psychological)
    - fields: medical (mention), psychological (central)
- tt0119217 — Good Will Hunting — dossier `runs/shared/run_u/dossiers/tt0119217.md`; enrichment `runs/shared/run_u/dossiers/tt0119217.enrichment.md`
    SE (Sean Maguire; clinician; fields: psychological)
    LA (Gerald Lambeau; scientist; fields: none)
    HL (Henry Lipkin; clinician; fields: psychological)
    BT (the therapist with a book; clinician; fields: psychological)
    RI (Rich, the hypnotherapist; clinician; fields: psychological)
    - fields: medical (mention), psychological (central)
- tt0120373 — Trial and Error — dossier `runs/shared/run_u/dossiers/tt0120373.md`; enrichment `runs/shared/run_u/dossiers/tt0120373.enrichment.md`
    BR (Dr. Brown; clinician; fields: psychological)
    TH (Miss Thoreau; clinician; fields: medical)
    ST (Dr. Sherman Stone; clinician, authority; fields: none)
    DO (the doctor who prescribes the painkillers; clinician; fields: medical)
    - fields: medical (relevant), psychiatric (mention), psychological (relevant)
- tt0144900 — Error in Judgment — dossier `runs/shared/run_u/dossiers/tt0144900.md`; enrichment `runs/shared/run_u/dossiers/tt0144900.enrichment.md`
    LI (Dr. Liz Harmon; clinician; fields: psychological)
    SH (Shelley; clinician; fields: none)
    - fields: medical (mention), psychological (central)
- tt0163799 — Psy-Warriors — dossier `runs/shared/run_u/dossiers/tt0163799.md`; enrichment `runs/shared/run_u/dossiers/tt0163799.enrichment.md`
    WA (Colonel David Warren; clinician, scientist, authority; fields: psychological)
    SV (Captain Robert Stevens; clinician, scientist; fields: psychological)
    NO (Major Northey; operative; fields: psychological)
    HO (Captain John Hooper; operative; fields: psychological)
    DO (the doctor; clinician; fields: none)
    ED (Sir Edmund; authority; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (mention), psychological (central)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b04-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b04-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
