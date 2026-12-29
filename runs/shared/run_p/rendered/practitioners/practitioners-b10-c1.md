You are practitioner coder practitioners-b10-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0301339 — Gentle Ben — dossier `runs/shared/run_p/dossiers/tt0301339.md`; enrichment `runs/shared/run_p/dossiers/tt0301339.enrichment.md`
    MARK (Mark Wedloe; lay; fields: nature_practice)
    JACK (Jack Wedloe; authority; fields: nature_practice)
    PETE (Pete; authority; fields: nature_practice)
    CULLY (Cully; lay; fields: nature_practice)
    - fields: medical (mention), nature_study (mention), nature_practice (central)
- tt0302531 — Endangered Species — dossier `runs/shared/run_p/dossiers/tt0302531.md`; enrichment `runs/shared/run_p/dossiers/tt0302531.enrichment.md`
    WARDEN (Warden; authority, operative; fields: nature_practice)
    - fields: medical (mention), nature_study (mention), nature_practice (relevant)
- tt0302739 — The Lost World — dossier `runs/shared/run_p/dossiers/tt0302739.md`; enrichment `runs/shared/run_p/dossiers/tt0302739.enrichment.md`
    CHAL (Professor George Challenger; scientist; fields: nature_study, nature_practice)
    SUMM (Professor Leo Summerlee; scientist; fields: nature_study, nature_practice)
    MALONE (Edward Malone; lay; fields: nature_practice)
    ROX (Lord John Roxton; lay; fields: nature_study)
    AGNES (Agnes Cluny; lay; fields: nature_practice)
    - fields: medical (mention), nature_study (central), nature_practice (relevant)
- tt0305396 — The Crocodile Hunter: Collision Course — dossier `runs/shared/run_p/dossiers/tt0305396.md`; enrichment `runs/shared/run_p/dossiers/tt0305396.enrichment.md`
    STEVE (Steve Irwin; lay; fields: nature_study, nature_practice)
    TERRI (Terri Irwin; lay; fields: nature_study, nature_practice)
    FLYNN (Sam Flynn; authority; fields: nature_practice)
    - fields: nature_study (relevant), nature_practice (central)
- tt0313239 — Hunting for Idiots — dossier `runs/shared/run_p/dossiers/tt0313239.md`; enrichment `runs/shared/run_p/dossiers/tt0313239.enrichment.md`
    KANG (Kang-sik; lay; fields: nature_practice)
    HONG (Hong-ik; lay; fields: nature_practice)
    DIR (the director of the mental hospital; clinician, authority; fields: psychiatric)
    - fields: medical (mention), psychiatric (relevant), nature_practice (relevant)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b10-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b10-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
