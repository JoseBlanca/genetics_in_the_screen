You are practitioner coder practitioners-b14-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt10880910 — Flesh of My Flesh — dossier `works/dossiers/tt10880910.md`; enrichment `works/dossiers/tt10880910.enrichment.md`
    AJ (Dr. AJ Austin; clinician)
    LM (Lamar; clinician)
    CN (Dr. Conrad Hawkins; clinician)
    MN (Dr. Mina Okafor; clinician)
    CO (a colleague of Mina's; clinician)
- tt7277942 — The Honeymoon Phase — dossier `works/dossiers/tt7277942.md`; enrichment `works/dossiers/tt7277942.enrichment.md`
    DR (The Director; scientist, authority)
- tt11815960 — The Superdeep — dossier `works/dossiers/tt11815960.md`; enrichment `works/dossiers/tt11815960.enrichment.md`
    AN (Anna Fedorova; scientist, clinician)
    GR (Dr. Grigoriev; scientist, authority)
    PE (Peter Kuznetsov; scientist, authority)
    OL (Olga; scientist)
    KI (Dr. Kira; clinician)
- tt15048024 — Land Shark — dossier `works/dossiers/tt15048024.md`; enrichment `works/dossiers/tt15048024.enrichment.md`
    QC (Qian Cheng; authority)
    YX (Dr. Ye Xin; scientist)
    YF (Ye Xin's father; scientist)
- tt12838766 — Space Sweepers — dossier `works/dossiers/tt12838766.md`; enrichment `works/dossiers/tt12838766.enrichment.md`
    SU (James Sullivan; scientist, engineer, authority)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b14-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b14-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
