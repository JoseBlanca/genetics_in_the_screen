You are practitioner coder practitioners-b09-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0790746 — Savage Planet — dossier `works/dossiers/tt0790746.md`; enrichment `works/dossiers/tt0790746.enrichment.md`
    AL (Allison Carlson; scientist)
    DU (Duncan West; scientist)
    JC (James Carlson; authority)
    GR (Gretchen Miller; clinician)
- tt0942279 — Yahrzeit: Part 2 — dossier `works/dossiers/tt0942279.md`; enrichment `works/dossiers/tt0942279.enrichment.md`
    HI (Heinrich Himmler; authority)
    ME (Joseph Mengele; clinician, scientist)
    AB (Abigail Dusniak (Frieda, born Kristina); lay)
    EV (Eve Lockhart, the team's forensic scientist; investigator, scientist)
- tt1816768 — Dog Day Afternoon — dossier `works/dossiers/tt1816768.md`; enrichment `works/dossiers/tt1816768.enrichment.md`
    JE (Jeremie Belpois; scientist, engineer)
- tt0400426 — Far Cry — dossier `works/dossiers/tt0400426.md`; enrichment `works/dossiers/tt0400426.enrichment.md`
    KR (Dr. Lucas Krieger; scientist, authority)
    GE (General Roderick; authority, operative)
- tt0960890 — Zombie Strippers — dossier `works/dossiers/tt0960890.md`; enrichment `works/dossiers/tt0960890.enrichment.md`
    CH (Dr. Chushfeld; scientist, authority)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b09-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b09-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
