You are practitioner coder practitioners-b16-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt3164782 — From Dark — dossier `runs/shared/run_h/dossiers/tt3164782.md`; enrichment `runs/shared/run_h/dossiers/tt3164782.enrichment.md`
    KA (Kawano (Takashi); scientist; fields: medical_research)
    FU (Professor Furuchi; scientist, authority; fields: medical_research)
    SA (Sawamura (Masahiro); clinician; fields: medical)
    - fields: medical (relevant), medical_research (central)
- tt3644610 — The Truth About Beauty — dossier `runs/shared/run_h/dossiers/tt3644610.md`; enrichment `runs/shared/run_h/dossiers/tt3644610.enrichment.md`
    KD (Dr. Kim; clinician; fields: medical)
    CP (the Chief Physician; clinician, authority; fields: medical)
    WD (Weiwei's doctor; clinician; fields: medical)
    - fields: genetic (mention), medical (central), medical_research (mention), mind_not_stated (mention)
- tt3776150 — Fountain of Youth — dossier `runs/shared/run_h/dossiers/tt3776150.md`; enrichment `runs/shared/run_h/dossiers/tt3776150.enrichment.md`
    HM (Dr. Henry Morgan; scientist, clinician, investigator; fields: medical, medical_research)
    GA (Harold Price ("Dr. Frederick Gardner"); clinician, authority; fields: medical, medical_research)
    SS (Sasha Savchenko; scientist; fields: medical_research)
    AN (Anton Vann; clinician; fields: medical_research)
    JC (Dr. James Carter; clinician; fields: none)
    PR (the sanitarium promoter; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), medical_research (central)
- tt3810414 — Doktorn kommer — dossier `runs/shared/run_h/dossiers/tt3810414.md`; enrichment `runs/shared/run_h/dossiers/tt3810414.enrichment.md`
    EB (Dr Ernst Botman; clinician, scientist; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), medical_research (mention)
- tt3945124 — Episode #2.3 — dossier `runs/shared/run_h/dossiers/tt3945124.md`; enrichment `runs/shared/run_h/dossiers/tt3945124.enrichment.md`
    MB (Matron Frances Bolton; clinician, authority; fields: none)
    JO (Dr Joan Miller; clinician; fields: medical)
    PM (Dr Patrick McNaughton; clinician, authority; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b16-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b16-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
