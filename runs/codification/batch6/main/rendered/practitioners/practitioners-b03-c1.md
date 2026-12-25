You are practitioner coder practitioners-b03-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0709000 — Tuvix — dossier `works/dossiers/tt0709000.md`; enrichment `works/dossiers/tt0709000.enrichment.md`
    DO (The Doctor (EMH); clinician, scientist)
    JA (Captain Kathryn Janeway; authority)
    KE (Kes; scientist)
    KI (Harry Kim; engineer)
    TO (B'Elanna Torres; engineer)
    PA (Tom Paris; operative)
- tt0723375 — The Tick vs. Dot and Neil's Wedding — dossier `works/dossiers/tt0723375.md`; enrichment `works/dossiers/tt0723375.enrichment.md`
    NL (Dinosaur Neil; scientist)
    DO (Dot; lay)
    AR (Arthur; lay)
    TI (the Tick; lay)
    CH (Chairface Chippendale; lay)
    BM (the Breadmaster; lay)
    ES (El Seed; lay)
- tt0119279 — Bleeders — dossier `works/dossiers/tt0119279.md`; enrichment `works/dossiers/tt0119279.enrichment.md`
    KG (the King of Holland; authority)
    KA (Kathleen Strauss; clinician)
    MA (Dr. Marlowe; clinician, scientist)
    PE (Dr. Asa Peterson; clinician, scientist)
    LE (Lexi; clinician)
- tt0623974 — National Security — dossier `works/dossiers/tt0623974.md`; enrichment `works/dossiers/tt0623974.enrichment.md`
    GU (John Guidell; authority)
    MU (Leonard Murdoch; scientist)
    AB (Dean Abrams; scientist)
- tt0120611 — Blade — dossier `works/dossiers/tt0120611.md`; enrichment `works/dossiers/tt0120611.enrichment.md`
    WB (Dr. Curtis Webb; clinician)
    KA (Dr. Karen Jenson; clinician, scientist)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b03-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b03-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
