You are practitioner coder practitioners-b02-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_j/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (3), each with the people to code (id, name, expertise, fields, units):**
- tt0073195 — Jaws — dossier `runs/shared/run_j/dossiers/tt0073195.md`; enrichment `runs/shared/run_j/dossiers/tt0073195.enrichment.md`
    HO (Matt Hooper; scientist; fields: nature_study)
    - fields: medical (mention), nature_study (relevant)
- tt0112365 — Angels and Insects — dossier `runs/shared/run_j/dossiers/tt0112365.md`; enrichment `runs/shared/run_j/dossiers/tt0112365.enrichment.md`
    WI (William Adamson; scientist; fields: nature_study)
    MA (Matty Crompton; lay; fields: nature_study)
    HA (Sir Harald Alabaster; lay; fields: nature_study)
    - fields: genetic (mention), medical (mention), nature_study (central)
- tt0677761 — Food Chains — dossier `runs/shared/run_j/dossiers/tt0677761.md`; enrichment `runs/shared/run_j/dossiers/tt0677761.enrichment.md`
    NE (Dr. Katherine Nesbit; scientist; fields: nature_study)
    PA (Kenneth Patterson; authority; fields: medical_research, nature_study)
    SP (Dr. Fred Spivak; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical (relevant), medical_research (relevant), nature_study (relevant)

**Write**, in `runs/shared/run_j/practitioners/practitioners-b02-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_j/practitioners/practitioners-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
