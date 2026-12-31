You are practitioner coder practitioners-b02-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0519112 — The DNA Story — dossier `works/dossiers/tt0519112.md`; enrichment `works/dossiers/tt0519112.enrichment.md`
    BU (Dr. Joseph Burlson; scientist)
    RU (Dr. Eric Rubin; scientist)
- tt0080904 — Humanoids from the Deep — dossier `works/dossiers/tt0080904.md`; enrichment `works/dossiers/tt0080904.enrichment.md`
    DR (Dr. Susan Drake; scientist)
    BO (Charles Borden, president of Canco; authority)
- tt0126237 — Per Aspera Ad Astra — dossier `works/dossiers/tt0126237.md`; enrichment `works/dossiers/tt0126237.enrichment.md`
    GL (Professor Glan; scientist, authority)
    LE (Professor Sergei Lebedev; scientist, authority)
    IV (Professor Nadezhda Ivanova; scientist)
    TU (Turanchoks; authority)
- tt0527925 — Payload — dossier `works/dossiers/tt0527925.md`; enrichment `works/dossiers/tt0527925.enrichment.md`
    LI (Dr. Nell Lindsay; scientist, authority)
    HI (Dr. Sandy Hill; scientist)
- tt0404977 — Battle for the Lost Planet — dossier `works/dossiers/tt0404977.md`; enrichment `works/dossiers/tt0404977.enrichment.md`
    HO (Dr. Isaac Hoffenstein; scientist)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b02-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b02-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
