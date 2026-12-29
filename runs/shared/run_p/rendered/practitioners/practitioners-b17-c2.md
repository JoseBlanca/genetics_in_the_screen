You are practitioner coder practitioners-b17-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt28317181 — The Grapes of Joy — dossier `runs/shared/run_p/dossiers/tt28317181.md`; enrichment `runs/shared/run_p/dossiers/tt28317181.enrichment.md`
    HS (Haruna Soma; lay; fields: nature_practice)
    SA (Shinsuke Akiyoshi; lay; fields: nature_practice)
    TY (Tatsuya Yashiki; lay; fields: nature_practice)
    WA (Mrs. Akiyoshi; lay; fields: nature_practice)
    TA (Taro Akiyoshi; lay; fields: nature_practice)
    - fields: nature_practice (central)
- tt2833788 — Dex Hamilton and the Doomsday Swarm — dossier `runs/shared/run_p/dossiers/tt2833788.md`; enrichment `runs/shared/run_p/dossiers/tt2833788.enrichment.md`
    DX (Dex Hamilton; scientist, authority; fields: nature_study, nature_practice)
    JE (Jenny 10; engineer, scientist; fields: nature_study, nature_practice)
    ZP (Zap; operative; fields: nature_practice)
    TU (Tung; operative; fields: nature_practice)
    HU (Hartley Hunter; operative; fields: nature_practice)
    - fields: genetic (mention), veterinary (mention), nature_study (relevant), nature_practice (central)
- tt3113836 — Strange Nature — dossier `runs/shared/run_p/dossiers/tt3113836.md`; enrichment `runs/shared/run_p/dossiers/tt3113836.enrichment.md`
    KS (Kim Sweet; lay; fields: nature_study)
    BR (Brody Sweet; lay; fields: nature_study)
    TD (Trent Douglas; scientist; fields: nature_study)
    - fields: medical (relevant), medical_research (mention), veterinary (mention), nature_study (central), nature_practice (relevant)
- tt3359650 — Crushed — dossier `runs/shared/run_p/dossiers/tt3359650.md`; enrichment `runs/shared/run_p/dossiers/tt3359650.enrichment.md`
    HA (Harriet Rose; lay; fields: nature_practice)
    RO (Robert Rose; lay; fields: nature_practice)
    IV (Ivan; lay; fields: nature_practice)
    - fields: genetic (mention), psychiatric (mention), mind_not_stated (mention), veterinary (mention), nature_practice (central)
- tt4737724 — Just Quacks — dossier `runs/shared/run_p/dossiers/tt4737724.md`; enrichment `runs/shared/run_p/dossiers/tt4737724.enrichment.md`
    CO (Mr. Corbett; lay; fields: nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (mention), nature_practice (central)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b17-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b17-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
