You are practitioner coder practitioners-b01-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0060672 — Mars Needs Women — dossier `works/dossiers/tt0060672.md`; enrichment `works/dossiers/tt0060672.enrichment.md`
    DO (Dop; authority, operative)
    BO (Dr. Marjorie Bolen; scientist)
    GB (Dr. Gustave Bolen; scientist)
- tt0063465 — Project X — dossier `works/dossiers/tt0063465.md`; enrichment `works/dossiers/tt0063465.enrichment.md`
    HA (Hagen Arnold; scientist, operative)
    CR (Dr. Crowther; scientist, clinician, authority)
    GA (Gregory Gallea; operative)
- tt0827559 — Place of Angels — dossier `works/dossiers/tt0827559.md`; enrichment `works/dossiers/tt0827559.enrichment.md`
    DE (Dr Denton; scientist)
    CH (Judy Chapman; scientist)
    C2 (the Mysteron reconstruction of Judy Chapman; operative)
- tt0624467 — The Clones — dossier `works/dossiers/tt0624467.md`; enrichment `works/dossiers/tt0624467.enrichment.md`
    AR (Dr. Arno; scientist)
    GL (Dr. Greta Gault; scientist)
- tt0649365 — TOD-5 — dossier `works/dossiers/tt0649365.md`; enrichment `works/dossiers/tt0649365.enrichment.md`
    MO (Paul Morse; scientist)
    FL (Dr. Victor Flory; authority)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b01-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b01-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
