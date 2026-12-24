You are practitioner coder practitioners-b03-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0610909 — The Beast Within — dossier `works/dossiers/tt0610909.md`; enrichment `works/dossiers/tt0610909.enrichment.md`
    DB (David Banner (the Hulk), alias Bradburn; scientist, clinician)
    CB (Dr. Claudia Baxter; scientist, clinician)
    MA (Dr. Malone, the zoo director; clinician, authority)
- tt0079758 — Prophecy — dossier `works/dossiers/tt0079758.md`; enrichment `works/dossiers/tt0079758.enrichment.md`
    RV (Dr. Robert Verne; clinician, investigator)
    MW (the Opie midwife; clinician)
- tt0812083 — The Spider-Woman and the Fly — dossier `works/dossiers/tt0812083.md`; enrichment `works/dossiers/tt0812083.enrichment.md`
    JD (Jessica Drew, Spider-Woman; lay)
    AD (Dr. Alex Drew; scientist)
    HG (Dr. Hagell, the Fly; scientist)
    RD (Dr. Reed; scientist)
- tt0080806 — Golem — dossier `works/dossiers/tt0080806.md`; enrichment `works/dossiers/tt0080806.enrichment.md`
    HO (Holtrum; clinician, scientist)
- tt0080859 — The Henderson Monster — dossier `works/dossiers/tt0080859.md`; enrichment `works/dossiers/tt0080859.enrichment.md`
    HE (Tom Henderson; scientist)
    LO (Louise Casimir; scientist)
    TE (Leo Tedeschi; scientist)

**Write**, in `runs/codification/batch3/main/practitioners/practitioners-b03-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch3/main/practitioners/practitioners-b03-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
