You are practitioner coder practitioners-b11-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0684908 — Steeling the Show — dossier `runs/shared/run_r/dossiers/tt0684908.md`; enrichment `runs/shared/run_r/dossiers/tt0684908.enrichment.md`
    DU (Dr. Dudworth; clinician, authority; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychiatric (relevant)
- tt0747915 — The Violet Hour — dossier `runs/shared/run_r/dossiers/tt0747915.md`; enrichment `runs/shared/run_r/dossiers/tt0747915.enrichment.md`
    WE (Dr. Horace Weinigger; clinician; fields: psychiatric)
    SI (the ward sister; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (relevant)
- tt0780606 — Shock to the System — dossier `runs/shared/run_r/dossiers/tt0780606.md`; enrichment `runs/shared/run_r/dossiers/tt0780606.enrichment.md`
    CO (Dr. Trevor Cornell; clinician, authority; fields: psychiatric)
    - fields: psychiatric (central)
- tt0855822 — Huddersfield — dossier `runs/shared/run_r/dossiers/tt0855822.md`; enrichment `runs/shared/run_r/dossiers/tt0855822.enrichment.md`
    
    - fields: medical (mention), psychiatric (relevant), mind_not_stated (mention)
- tt0896815 — Missing — dossier `runs/shared/run_r/dossiers/tt0896815.md`; enrichment `runs/shared/run_r/dossiers/tt0896815.enrichment.md`
    GJ (Dr. Gao Jing; clinician; fields: psychiatric)
    GD (Guo Dong (Dave); scientist; fields: none)
    TA (Dr. Tang; clinician, authority; fields: psychiatric)
    DD (the doctor who discharges Gao; clinician; fields: psychiatric)
    - fields: genetic (mention), medical (mention), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b11-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b11-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
