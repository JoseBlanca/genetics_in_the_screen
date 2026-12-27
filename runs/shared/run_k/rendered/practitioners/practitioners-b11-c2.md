You are practitioner coder practitioners-b11-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0694884 — Mary Kay Place/Willie Nelson — dossier `runs/shared/run_k/dossiers/tt0694884.md`; enrichment `runs/shared/run_k/dossiers/tt0694884.enrichment.md`
    LA (Dr. Haskell Lack; scientist; fields: nature_study)
    LE (Leeuwenhoek; engineer; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychological (mention), nature_study (relevant)
- tt0700899 — Enter the Jaguar — dossier `runs/shared/run_k/dossiers/tt0700899.md`; enrichment `runs/shared/run_k/dossiers/tt0700899.enrichment.md`
    WI (Professor John Wilbur; scientist; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (relevant)
- tt0702982 — Nicodemus — dossier `runs/shared/run_k/dossiers/tt0702982.md`; enrichment `runs/shared/run_k/dossiers/tt0702982.enrichment.md`
    HA (Dr. Steven Hamilton; scientist; fields: medical_research, nature_study)
    LX (Lex Luthor; authority; fields: medical, medical_research, nature_study)
    DO (the doctor at Smallville Medical Center; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant), medical_research (relevant), nature_study (central)
- tt0707078 — The Bone Collectors — dossier `runs/shared/run_k/dossiers/tt0707078.md`; enrichment `runs/shared/run_k/dossiers/tt0707078.enrichment.md`
    PA (Paul Lassiter; authority; fields: nature_study)
    ST (Stuart Bondek; authority; fields: nature_study)
    PS (the paleontologist at the site; scientist; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (relevant)
- tt0733492 — The Sounds of Silence — dossier `runs/shared/run_k/dossiers/tt0733492.md`; enrichment `runs/shared/run_k/dossiers/tt0733492.enrichment.md`
    DO (Dr. Donna Debevic; scientist; fields: genetic, nature_study)
    TY (Tyler Reed; lay; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), nature_study (relevant)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b11-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b11-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
