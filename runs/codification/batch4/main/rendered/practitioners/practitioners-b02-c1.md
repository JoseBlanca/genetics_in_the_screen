You are practitioner coder practitioners-b02-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0069795 — Blackenstein — dossier `works/dossiers/tt0069795.md`; enrichment `works/dossiers/tt0069795.enrichment.md`
    ST (Dr. Stein; scientist, clinician)
    WI (Dr. Winifred Walker; scientist, clinician)
    MA (Malcomb; scientist)
- tt0070222 — Invasion of the Bee Girls — dossier `works/dossiers/tt0070222.md`; enrichment `works/dossiers/tt0070222.enrichment.md`
    HA (Dr. Susan Harris; scientist)
    NO (Dr. Norstad; scientist, authority)
    KL (Herb Kline; scientist)
    WL (Dr. Stan Williams; scientist)
    FE (Dr. Aldo Ferrara; scientist, authority)
- tt0071336 — The Clones — dossier `works/dossiers/tt0071336.md`; enrichment `works/dossiers/tt0071336.enrichment.md`
    AP (Dr. Gerald Appleby; scientist)
    C1 (the first Appleby clone; scientist)
    SW (Dr. Carl Swafford; scientist)
    SX (the surviving Swafford (a clone, or the original); scientist)
    JI (Dr. Jim Bradigan; clinician)
- tt0076190 — The Incredible Hulk — dossier `works/dossiers/tt0076190.md`; enrichment `works/dossiers/tt0076190.enrichment.md`
    DA (Dr. David Banner / the creature; scientist)
    EL (Dr. Elaina Marks; scientist)
- tt0075620 — The Bees — dossier `works/dossiers/tt0075620.md`; enrichment `works/dossiers/tt0075620.enrichment.md`
    FM (Dr. Franklin Miller; scientist, authority)
    SA (Sandra Miller; lay)
    NO (Dr. John Norman; scientist)
    HU (Dr. Sigmund Hummel; scientist)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b02-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
