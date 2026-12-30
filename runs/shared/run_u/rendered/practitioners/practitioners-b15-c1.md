You are practitioner coder practitioners-b15-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt27109885 — Bhari Taraganam — dossier `runs/shared/run_u/dossiers/tt27109885.md`; enrichment `runs/shared/run_u/dossiers/tt27109885.enrichment.md`
    SH (Shashidhar; clinician; fields: psychological)
    - fields: psychological (relevant)
- tt3249968 — Episode #1.1 — dossier `runs/shared/run_u/dossiers/tt3249968.md`; enrichment `runs/shared/run_u/dossiers/tt3249968.enrichment.md`
    PT (Dr. Park (Pak) Tae-hwa; clinician; fields: psychological)
    DI (the police station's director; authority; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychological (relevant)
- tt3400980 — Therapy for a Vampire — dossier `runs/shared/run_u/dossiers/tt3400980.md`; enrichment `runs/shared/run_u/dossiers/tt3400980.enrichment.md`
    FR (Sigmund Freud; clinician, scientist; fields: psychological)
    SE (the Count's servant (Ignaz); clinician; fields: medical)
    - fields: medical (relevant), psychological (relevant)
- tt3726704 — Experimenter — dossier `runs/shared/run_u/dossiers/tt3726704.md`; enrichment `runs/shared/run_u/dossiers/tt3726704.enrichment.md`
    SM (Stanley Milgram; scientist, clinician; fields: psychological)
    WI (Mr. Williams; lay; fields: psychological)
    MC (James McDonough; lay; fields: psychological)
    SA (Solomon Asch; scientist, clinician; fields: psychological)
    ER (Dr. Paul Errara; clinician; fields: none)
    - fields: medical (mention), psychiatric (mention), psychological (central)
- tt3824950 — See You Tomorrow — dossier `runs/shared/run_u/dossiers/tt3824950.md`; enrichment `runs/shared/run_u/dossiers/tt3824950.enrichment.md`
    CM (Chen Mo; clinician; fields: mind_not_stated)
    XY (Xiaoyu; lay; fields: mind_not_stated)
    GC (Guan Chun; clinician; fields: mind_not_stated)
    - fields: genetic (mention), medical (mention), psychiatric (mention), mind_not_stated (central)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b15-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b15-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
