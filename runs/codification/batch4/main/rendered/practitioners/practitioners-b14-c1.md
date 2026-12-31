You are practitioner coder practitioners-b14-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt4288674 — It Came from the Desert — dossier `works/dossiers/tt4288674.md`; enrichment `works/dossiers/tt4288674.enrichment.md`
    RE (Dr. John Renard; scientist)
- tt6931938 — Jenny — dossier `works/dossiers/tt6931938.md`; enrichment `works/dossiers/tt6931938.enrichment.md`
    JE (Jenny (Traveler 4514); operative)
    DR (Derek (D13); clinician, scientist)
    MA (Marcy (Traveler 3569); clinician)
    BO (Boyd (Traveler 2185); clinician)
- tt3543918 — The Second Coming of Christ — dossier `works/dossiers/tt3543918.md`; enrichment `works/dossiers/tt3543918.enrichment.md`
    CH (the Chairman of New World Genetics, the Devil; authority)
    CE (Dr. Beatrix Cera; scientist)
    JZ (Dr. John Zachary; scientist)
- tt5311542 — Never Look Away — dossier `works/dossiers/tt5311542.md`; enrichment `works/dossiers/tt5311542.enrichment.md`
    SE (Professor Carl Seeband; clinician, authority)
    KR (Burghard Kroll; clinician, authority)
    MI (Dr. Franz Michaelis; clinician)
    GU (the guide at the "degenerate art" exhibition; lay)
    DR (the doctor who tells Ellie why she miscarries; clinician)
- tt5884052 — Pokémon: Detective Pikachu — dossier `works/dossiers/tt5884052.md`; enrichment `works/dossiers/tt5884052.enrichment.md`
    HO (Howard Clifford; authority)
    LA (Dr. Ann Laurent; scientist)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b14-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b14-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
