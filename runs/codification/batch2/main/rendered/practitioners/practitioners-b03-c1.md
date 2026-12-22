You are practitioner coder practitioners-b03-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0651211 — Mork & Mindy "Mindy, Mindy, Mindy" — dossier `works/dossiers/tt0651211.md`; enrichment `works/dossiers/tt0651211.enrichment.md`
    MO (Mork; lay)
    EL (the Orkan Elder; authority, scientist)
- tt0083885 — Endangered Species — dossier `works/dossiers/tt0083885.md`; enrichment `works/dossiers/tt0083885.enrichment.md`
    ST (Steele; operative, authority)
    VO (Vosburgh; authority)
    RO (Dr. Ross; clinician)
- tt0084935 — Yor, the Hunter from the Future — dossier `works/dossiers/tt0084935.md`; enrichment `works/dossiers/tt0084935.enrichment.md`
    OV (the Overlord; authority, scientist)
    EN (Ena; scientist)
- tt0393183 — The Crystal Cube — dossier `works/dossiers/tt0393183.md`; enrichment `works/dossiers/tt0393183.enrichment.md`
    CO (Dr. Adrian Cowlacey; scientist, clinician)
    BE (Max Belhaven; scientist)
    BU (Dr. Samuel Buckheader; scientist)
    WO (Harris Edgley-Woad; scientist)
    GP (the GP of the 1986 sketch; clinician, authority)
    BI (the bishop of Horley; authority)
- tt0592582 — The Greatest American Hero "Heaven Is in Your Genes" — dossier `works/dossiers/tt0592582.md`; enrichment `works/dossiers/tt0592582.enrichment.md`
    ST (Dr. Striegel; scientist, authority)
    GD (Dr. Tom Gardner; scientist)
    KP (Dr. Kris Peterson; scientist)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b03-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b03-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
