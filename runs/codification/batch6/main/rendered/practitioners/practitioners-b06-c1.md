You are practitioner coder practitioners-b06-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0318819 — WXIII: Patlabor the Movie 3 — dossier `works/dossiers/tt0318819.md`; enrichment `works/dossiers/tt0318819.enrichment.md`
    SM (Saeko Misaki; scientist)
    NW (Jun'ichi Nishiwaki; scientist)
    KU (Chief Kurisu; scientist, authority)
    IS (Colonel Ishihara; authority)
    PA (Colonel Packenzy; authority)
    KI (Kishida of the police laboratory; scientist, investigator)
- tt0326441 — Yesterday — dossier `works/dossiers/tt0326441.md`; enrichment `works/dossiers/tt0326441.enrichment.md`
    NO (Dr. Noh Eui-han; scientist, authority)
    HS (Kim Hui-su; scientist, investigator)
    LB (the laboratory analyst; scientist)
- tt0735870 — Breakout — dossier `works/dossiers/tt0735870.md`; enrichment `works/dossiers/tt0735870.enrichment.md`
    GR (Mr Griffin; scientist, authority)
    SP (Dr Sergei Poliakoff; scientist)
    TI (Tilly; scientist)
- tt0321473 — Blueprint — dossier `works/dossiers/tt0321473.md`; enrichment `works/dossiers/tt0321473.enrichment.md`
    IR (Iris Sellin; lay)
    FI (Professor Martin Fischer; scientist, clinician, authority)
- tt0340285 — Father's Affair — dossier `works/dossiers/tt0340285.md`; enrichment `works/dossiers/tt0340285.enrichment.md`
    DR (the family doctor (Terlinden); clinician)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b06-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b06-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
