You are practitioner coder practitioners-b24-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0434694 — Mobile Suit Gundam SEED Destiny — dossier `works/dossiers/tt0434694.md`; enrichment `works/dossiers/tt0434694.enrichment.md`
    DJ (Lord Djibril; authority; units: The Extended)
    DR (the Minerva's doctor; clinician; units: The Extended)
    UH (Ulen Hibiki; scientist; units: Mendel)
    AF (Al Da Flaga; lay; units: Mendel)
    RZ (Rey Za Burrel; not_applicable; units: The Destiny Plan)
    GD (Gilbert Durandal; scientist, clinician; units: Mendel, The Destiny Plan)
    CN (Durandal's colleague, author of the notes; scientist; units: The Destiny Plan)
    - settled storylines (units): The Extended (arc: tt1213757, tt1213758, tt1236076, tt1236085); Mendel (arc: tt0773214, tt0934227, tt0934675, tt0934225); The Destiny Plan (arc: tt0773214, tt1236081, tt0934228, tt0934674, tt0934227, tt0934675, tt0934225)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b24-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b24-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
