You are practitioner coder practitioners-b16-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt15617690 — A Cup of Coffee and New Shoes On — dossier `works/dossiers/tt15617690.md`; enrichment `works/dossiers/tt15617690.enrichment.md`
    OP (the eye doctor; clinician)
- tt15797200 — Natural Order — dossier `works/dossiers/tt15797200.md`; enrichment `works/dossiers/tt15797200.enrichment.md`
    SM (Dr. Sam Griffith; clinician, authority)
    GR (Dr. Rob "Griff" Griffith; clinician)
    CT (Dr. Caleb Tucker; clinician)
- tt22325992 — Jessie's Story — dossier `works/dossiers/tt22325992.md`; enrichment `works/dossiers/tt22325992.enrichment.md`
    AD (Andrea; clinician)
    OP (the doctor; clinician)
- tt24786094 — Cade: The Tortured Crossing — dossier `works/dossiers/tt24786094.md`; enrichment `works/dossiers/tt24786094.enrichment.md`
    CE (Cale Altair; lay)
- tt26756685 — Revice Forward: Kamen Rider Live & Evil & Demons — dossier `works/dossiers/tt26756685.md`; enrichment `works/dossiers/tt26756685.enrichment.md`
    IC (Dr. Kagetaka Ichimura; scientist, clinician, authority)
    KA (Professor George Karizaki; scientist)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b16-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b16-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
