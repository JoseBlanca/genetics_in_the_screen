You are practitioner coder practitioners-b06-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0105811 — Whispers in the Dark — dossier `runs/shared/run_r/dossiers/tt0105811.md`; enrichment `runs/shared/run_r/dossiers/tt0105811.enrichment.md`
    AN (Ann Hecker; clinician; fields: psychiatric)
    LE (Leo Green; clinician; fields: psychological)
    SA (Sarah Green; clinician; fields: psychological)
    - fields: psychiatric (central), psychological (relevant)
- tt0106655 — Damini — dossier `runs/shared/run_r/dossiers/tt0106655.md`; enrichment `runs/shared/run_r/dossiers/tt0106655.enrichment.md`
    DR (the asylum doctor; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (relevant)
- tt0112883 — Don Juan DeMarco — dossier `runs/shared/run_r/dossiers/tt0112883.md`; enrichment `runs/shared/run_r/dossiers/tt0112883.enrichment.md`
    MI (Dr. Jack Mickler; clinician; fields: psychiatric)
    SW (Dr. Paul Showalter; clinician, authority; fields: psychiatric)
    - fields: psychiatric (central)
- tt0114746 — 12 Monkeys — dossier `runs/shared/run_r/dossiers/tt0114746.md`; enrichment `runs/shared/run_r/dossiers/tt0114746.enrichment.md`
    RA (Dr. Kathryn Railly; clinician; fields: psychiatric)
    GL (Dr. Leland Goines; scientist; fields: genetic, medical_research)
    PE (Dr. Peters; scientist; fields: genetic)
    - fields: genetic (central), medical (mention), medical_research (central), psychiatric (relevant), nature_study (mention)
- tt0120001 — Regeneration — dossier `runs/shared/run_r/dossiers/tt0120001.md`; enrichment `runs/shared/run_r/dossiers/tt0120001.enrichment.md`
    RI (Capt. William Rivers; clinician, scientist; fields: psychiatric)
    YE (Dr. Yealland; clinician; fields: psychiatric)
    BR (Brock; clinician; fields: psychiatric)
    - fields: genetic (mention), medical (mention), medical_research (mention), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b06-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b06-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
