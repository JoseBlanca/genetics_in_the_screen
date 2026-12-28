You are practitioner coder practitioners-b08-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt1516009 — Alleged — dossier `runs/shared/run_l/dossiers/tt1516009.md`; enrichment `runs/shared/run_l/dossiers/tt1516009.enrichment.md`
    PH (Uncle Phil; clinician, authority; fields: genetic, medical, mind_not_stated)
    - fields: genetic (relevant), medical (relevant), mind_not_stated (relevant), nature_study (mention)
- tt1539853 — Psych "Death Is in the Air" — dossier `runs/shared/run_l/dossiers/tt1539853.md`; enrichment `runs/shared/run_l/dossiers/tt1539853.enrichment.md`
    ML (Dr. Tony Mallon; scientist, authority; fields: genetic, medical_research)
    RE (Dr. Steven Reidman; scientist, clinician; fields: medical)
    LT (the lab technician; scientist; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant), medical_research (relevant)
- tt15745084 — V for Vengeance — dossier `runs/shared/run_l/dossiers/tt15745084.md`; enrichment `runs/shared/run_l/dossiers/tt15745084.enrichment.md`
    EM (Emma Addison; lay; fields: genetic)
    SC (Scarlett Addison; lay; fields: genetic)
    KA (Kate Addison; lay; fields: genetic, medical_research)
    BE (Bull's Eye; scientist; fields: genetic, medical_research)
    - fields: genetic (central), medical_research (central)
- tt1640751 — American Dad! "Son of Stan" — dossier `runs/shared/run_l/dossiers/tt1640751.md`; enrichment `runs/shared/run_l/dossiers/tt1640751.enrichment.md`
    ST (Stan Smith; operative; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central)
- tt1644808 — Midsomer Murders "Master Class" — dossier `runs/shared/run_l/dossiers/tt1644808.md`; enrichment `runs/shared/run_l/dossiers/tt1644808.enrichment.md`
    SM (Sir Michael Fielding; lay; fields: genetic)
    MI (Miriam Fielding; lay; fields: genetic)
    CN (Constance Fielding; lay; fields: genetic)
    JS (Jonas Slee; lay; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (mention)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b08-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b08-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
