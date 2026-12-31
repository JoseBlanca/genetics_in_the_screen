You are practitioner coder practitioners-b12-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt2790012 — The Pathos in the Pathogens — dossier `works/dossiers/tt2790012.md`; enrichment `works/dossiers/tt2790012.enrichment.md`
    TH (Leonard Thorne; scientist, authority)
    BR (Temperance Brennan; scientist, investigator)
    AR (Arastoo Vaziri; scientist, investigator)
    JA (Ivan Jacobs; clinician, authority)
    HO (Jack Hodgins; scientist, investigator)
    BU (Tessa Burke; scientist)
- tt1877832 — X-Men: Days of Future Past — dossier `works/dossiers/tt1877832.md`; enrichment `works/dossiers/tt1877832.enrichment.md`
    TK (Bolivar Trask; scientist, engineer, authority)
    ST (William Stryker; operative)
    NX (Richard Nixon; authority)
    MC (Hank McCoy / Beast; scientist)
- tt3743126 — Sharktopus vs. Pteracuda — dossier `works/dossiers/tt3743126.md`; enrichment `works/dossiers/tt3743126.enrichment.md`
    SY (Dr. Rico Symes; scientist, authority)
    LO (Lorena Christmas; scientist)
    FU (Vladimir Futon; scientist, engineer)
- tt3823912 — Team Hot Wheels: The Origin of Awesome! — dossier `works/dossiers/tt3823912.md`; enrichment `works/dossiers/tt3823912.enrichment.md`
    BR (Brandon; lay)
    RH (Rhett; lay)
    GA (Gage; lay)
    LA (Larry; scientist, engineer)
- tt3949660 — Teenage Mutant Ninja Turtles: Out of the Shadows — dossier `works/dossiers/tt3949660.md`; enrichment `works/dossiers/tt3949660.enrichment.md`
    DO (Donatello; scientist, engineer, operative)
    SH (Shredder; authority, operative)
    BS (Dr. Baxter Stockman; scientist, engineer)
    KR (Krang; authority)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b12-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b12-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
