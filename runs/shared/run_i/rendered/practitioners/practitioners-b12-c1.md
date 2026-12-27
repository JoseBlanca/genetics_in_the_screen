You are practitioner coder practitioners-b12-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt1054832 — Chapter Eleven 'Powerless' — dossier `runs/shared/run_i/dossiers/tt1054832.md`; enrichment `runs/shared/run_i/dossiers/tt1054832.enrichment.md`
    MO (Mohinder Suresh; scientist, clinician; fields: genetic, medical)
    AD (Adam Monroe; lay; fields: genetic)
    BO (Bob Bishop; authority; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant), medical_research (mention)
- tt1065036 — Jane 113 — dossier `runs/shared/run_i/dossiers/tt1065036.md`; enrichment `runs/shared/run_i/dossiers/tt1065036.enrichment.md`
    RO (Dr. John Roberts; scientist, authority; fields: genetic, medical_research)
    CA (Dr. Seth Carpenter; scientist, clinician; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical_research (central)
- tt11006566 — Toxica — dossier `runs/shared/run_i/dossiers/tt11006566.md`; enrichment `runs/shared/run_i/dossiers/tt11006566.enrichment.md`
    SE (Professor Senca; scientist; fields: genetic, medical, medical_research)
    DA (DaVinci; scientist; fields: genetic, medical_research)
    KA (Kaya; lay; fields: genetic)
    - fields: genetic (central), medical (central), medical_research (relevant)
- tt11460818 — Helmet — dossier `runs/shared/run_i/dossiers/tt11460818.md`; enrichment `runs/shared/run_i/dossiers/tt11460818.enrichment.md`
    
    - fields: medical (central)
- tt1181919 — 20th Century Boys 3: Redemption — dossier `runs/shared/run_i/dossiers/tt1181919.md`; enrichment `runs/shared/run_i/dossiers/tt1181919.enrichment.md`
    FR (Friend (Katsumata); authority; fields: genetic)
    KI (Kiriko Endo; scientist; fields: genetic, medical_research)
    YA (Dr. Akio Yamane; scientist; fields: genetic)
    - fields: genetic (central), medical (relevant), medical_research (relevant)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b12-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b12-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
