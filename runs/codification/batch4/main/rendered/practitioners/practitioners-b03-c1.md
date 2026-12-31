You are practitioner coder practitioners-b03-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0078187 — Lupin the 3rd: The Mystery of Mamo — dossier `works/dossiers/tt0078187.md`; enrichment `works/dossiers/tt0078187.enrichment.md`
    MA (Mamo (Howard Lockewood), the original, now a brain; scientist, authority)
- tt0078062 — Parts: The Clonus Horror — dossier `works/dossiers/tt0078062.md`; enrichment `works/dossiers/tt0078062.enrichment.md`
    JK (Senator Jeff Knight; authority)
    DJ (Dr. Jameson; clinician, authority)
    DN (Dr. Nelson; clinician)
    WA (George Walker; authority)
- tt0553474 — The Silent Killer — dossier `works/dossiers/tt0553474.md`; enrichment `works/dossiers/tt0553474.enrichment.md`
    PB (Pam Ewing, born Barnes; lay)
    DH (Dr. Paul Holliston; clinician)
    PD (the paediatrician in Fort Worth; clinician)
- tt1469217 — Den of the Sleeping Demon — dossier `works/dossiers/tt1469217.md`; enrichment `works/dossiers/tt1469217.enrichment.md`
    
- tt0082910 — Piranha II: The Spawning — dossier `works/dossiers/tt0082910.md`; enrichment `works/dossiers/tt0082910.enrichment.md`
    TY (Tyler Sherman; scientist)
    NU (the morgue nurse; clinician)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b03-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b03-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
