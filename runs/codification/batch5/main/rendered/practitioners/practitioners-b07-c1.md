You are practitioner coder practitioners-b07-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0290102 — WW 3 — dossier `works/dossiers/tt0290102.md`; enrichment `works/dossiers/tt0290102.enrichment.md`
    UJ (John Sullivan (Uncle John); scientist)
    YU (Yuri Zenkovsky; scientist)
    SK (Serge Kurbsky; scientist)
    HA (Mr. Hamdoon; not_stated)
    JU (Dr. Judy Rosenberg; clinician)
- tt0731926 — The Fugitives — dossier `works/dossiers/tt0731926.md`; enrichment `works/dossiers/tt0731926.enrichment.md`
    MA (Macker; lay)
- tt0121765 — Star Wars: Episode II - Attack of the Clones — dossier `works/dossiers/tt0121765.md`; enrichment `works/dossiers/tt0121765.enrichment.md`
    LS (Lama Su; authority, scientist)
    JG (Jango Fett; operative)
    SD (Sifo-Dyas; operative)
    DK (Count Dooku (Tyranus); authority, operative)
- tt0314111 — Godzilla Against Mechagodzilla — dossier `works/dossiers/tt0314111.md`; enrichment `works/dossiers/tt0314111.enrichment.md`
    YU (Dr. Tokumitsu Yuhara; scientist, engineer)
- tt1089502 — Culture — dossier `works/dossiers/tt1089502.md`; enrichment `works/dossiers/tt1089502.enrichment.md`
    KT (Kelly Trent; scientist)
    ZA (Professor Noel Zachary (Z); scientist)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b07-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b07-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
