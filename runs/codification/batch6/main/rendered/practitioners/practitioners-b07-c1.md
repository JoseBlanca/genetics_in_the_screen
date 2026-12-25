You are practitioner coder practitioners-b07-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0391908 — Dark Waters — dossier `works/dossiers/tt0391908.md`; enrichment `works/dossiers/tt0391908.enrichment.md`
    QF (Dr. Dane Quatrell II, the father; scientist)
    DQ (Dane Quatrell, the son; scientist)
    SU (Allister Summerville; authority)
- tt3223980 — Unhuman — dossier `works/dossiers/tt3223980.md`; enrichment `works/dossiers/tt3223980.enrichment.md`
    MU (Dr. Mun; scientist, authority)
    WI (Dr. Willasinee; scientist, authority)
    NA (Narisara; scientist, clinician)
- tt0419706 — Doom — dossier `works/dossiers/tt0419706.md`; enrichment `works/dossiers/tt0419706.enrichment.md`
    SG (Dr. Samantha Grimm; scientist)
    CA (Dr. Todd Carmack; scientist)
- tt0434409 — V for Vendetta — dossier `works/dossiers/tt0434409.md`; enrichment `works/dossiers/tt0434409.enrichment.md`
    DS (Dr. Delia Surridge; scientist, clinician)
    SU (High Chancellor Adam Sutler; authority)
    CR (Peter Creedy; authority, operative)
    PO (Lewis Prothero; authority)
- tt0452640 — Locusts — dossier `works/dossiers/tt0452640.md`; enrichment `works/dossiers/tt0452640.enrichment.md`
    PE (Dr. Peter Axelrod; scientist)
    MD (Dr. Maddy Rierdon; scientist, authority)
    DR (Dr. Dan Dryer; scientist)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b07-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b07-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
