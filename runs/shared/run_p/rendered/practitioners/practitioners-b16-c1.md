You are practitioner coder practitioners-b16-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt2221648 — Return to Nim's Island — dossier `runs/shared/run_p/dossiers/tt2221648.md`; enrichment `runs/shared/run_p/dossiers/tt2221648.enrichment.md`
    NI (Nim Rusoe; lay; fields: nature_study, nature_practice)
    JA (Jack Rusoe; scientist; fields: nature_study, nature_practice)
    FE (Felix; scientist; fields: nature_study, nature_practice)
    ED (Edmund; lay; fields: nature_study)
    - fields: nature_study (central), nature_practice (central)
- tt23183590 — Soup Up — dossier `runs/shared/run_p/dossiers/tt23183590.md`; enrichment `runs/shared/run_p/dossiers/tt23183590.enrichment.md`
    PE (Petunia Pig; engineer; fields: nature_practice)
    BB (Bugs Bunny; engineer; fields: nature_practice)
    WC (Wile E. Coyote; scientist, engineer; fields: nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_practice (central)
- tt2464362 — The Seed — dossier `runs/shared/run_p/dossiers/tt2464362.md`; enrichment `runs/shared/run_p/dossiers/tt2464362.enrichment.md`
    SA (Saokam; lay; fields: nature_practice)
    AN (Ang, Saokam's second son; scientist; fields: nature_practice)
    KI (the King; authority; fields: nature_practice)
    NU (Kamnueng (Nueng); operative; fields: nature_practice)
    - fields: medical (mention), nature_practice (central)
- tt27576658 — Old Mr. Oak — dossier `runs/shared/run_p/dossiers/tt27576658.md`; enrichment `runs/shared/run_p/dossiers/tt27576658.enrichment.md`
    AD (Ada Twist; scientist; fields: nature_practice)
    RA (Principal Rahul; authority; fields: nature_practice)
    MI (Miguel; lay; fields: nature_practice)
    AR (Arthur; lay; fields: nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_practice (central)
- tt28306751 — Episode #1.6 — dossier `runs/shared/run_p/dossiers/tt28306751.md`; enrichment `runs/shared/run_p/dossiers/tt28306751.enrichment.md`
    SH (Sahad (later Pluto); scientist; fields: genetic, nature_practice)
    AB (Professor Abullah; scientist, engineer, authority; fields: none)
    PR (Sahad's professor; scientist; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant), nature_practice (relevant)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b16-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b16-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
