You are practitioner coder practitioners-b08-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0779668 — Lisa the Simpson — dossier `works/dossiers/tt0779668.md`; enrichment `works/dossiers/tt0779668.enrichment.md`
    DS (Dr. Simpson; clinician)
    HB (Dr. Hibbert; clinician)
- tt0224772 — Code Name Phoenix — dossier `works/dossiers/tt0224772.md`; enrichment `works/dossiers/tt0224772.enrichment.md`
    MO (Lucy Chang's mother; scientist)
    IM (the illegal marketer of the virus; lay)
    BM (the beauty products magnate; authority)
    FO (Dr. Fong; not_stated)
- tt0244684 — No One Sleeps — dossier `works/dossiers/tt0244684.md`; enrichment `works/dossiers/tt0244684.enrichment.md`
    ST (Stefan Hein; scientist)
    GH (Dr. Georg Hein, Stefan's father; scientist)
    BU (Dr. Richard Burroughs; clinician)
- tt0636177 — Unnatural Selection — dossier `works/dossiers/tt0636177.md`; enrichment `works/dossiers/tt0636177.enrichment.md`
    HG (Dr. William Hargrove; scientist)
    CH (Professor Challenger; scientist)
- tt0238552 — Replicant — dossier `works/dossiers/tt0238552.md`; enrichment `works/dossiers/tt0238552.enrichment.md`
    SR (Stan Reisman; authority)
    TE (the technician; scientist)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b08-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b08-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
