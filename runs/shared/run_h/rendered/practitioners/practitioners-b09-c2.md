You are practitioner coder practitioners-b09-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_h/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0621593 — Blutrote Rosen — dossier `runs/shared/run_h/dossiers/tt0621593.md`; enrichment `runs/shared/run_h/dossiers/tt0621593.enrichment.md`
    DO (Professor Dorner; scientist, clinician; fields: medical_research)
    HO (Dr Hoffmann; clinician; fields: medical_research)
    MA (Vasily Malinovsky; scientist; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), medical_research (central)
- tt0719102 — Return to the Underground — dossier `runs/shared/run_h/dossiers/tt0719102.md`; enrichment `runs/shared/run_h/dossiers/tt0719102.enrichment.md`
    DON (Donatello; engineer, scientist; fields: genetic, medical, medical_research)
    SH (the Shredder; authority; fields: genetic)
    SY (Sydney (Quarry); lay; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (central), medical_research (relevant)
- tt0764037 — Tankin' It to the Streets — dossier `runs/shared/run_h/dossiers/tt0764037.md`; enrichment `runs/shared/run_h/dossiers/tt0764037.enrichment.md`
    AD (the army doctor; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), medical_research (central)
- tt0768302 — Fever — dossier `runs/shared/run_h/dossiers/tt0768302.md`; enrichment `runs/shared/run_h/dossiers/tt0768302.enrichment.md`
    CR (Dr. Cramer; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (central), medical_research (mention)
- tt0809076 — The Return of Optimus Prime: Part 2 — dossier `runs/shared/run_h/dossiers/tt0809076.md`; enrichment `runs/shared/run_h/dossiers/tt0809076.enrichment.md`
    JE (Jessica Morgan; scientist; fields: none)
    MM (Jessica's father (Mark Morgan); scientist; fields: genetic)
    SW (Gregory Swofford; scientist; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central)

**Write**, in `runs/shared/run_h/practitioners/practitioners-b09-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_h/practitioners/practitioners-b09-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
