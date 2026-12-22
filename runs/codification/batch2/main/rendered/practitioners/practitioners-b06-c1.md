You are practitioner coder practitioners-b06-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0744056 — War of the Worlds "The Pied Piper" — dossier `works/dossiers/tt0744056.md`; enrichment `works/dossiers/tt0744056.enrichment.md`
    DA (Dr. Martin Daniels; scientist, authority)
    MZ (Malzor; authority)
    MN (Mana; scientist)
- tt0109791 — Felidae — dossier `works/dossiers/tt0109791.md`; enrichment `works/dossiers/tt0109791.enrichment.md`
    CL (Claudandus, known as Pascal; scientist)
    JO (Joker; authority)
    PR (Julius Preterius; scientist)
    ZI (Ziebold; scientist)
- tt0112685 — Class of Nuke 'Em High Part 3: The Good, the Bad and the Subhumanoid — dossier `works/dossiers/tt0112685.md`; enrichment `works/dossiers/tt0112685.enrichment.md`
    HO (Professor Melvina Holt; scientist)
    SL (Dr. Slag, Ph.D.; authority)
- tt0114196 — Proteus — dossier `works/dossiers/tt0114196.md`; enrichment `works/dossiers/tt0114196.enrichment.md`
    BK (Leonard Brinkstone; authority)
    SH (Dr. Shelley; scientist)
    SO (Dr. Carol Soames; scientist)
- tt0635180 — Lois & Clark: The New Adventures of Superman "Seconds" — dossier `works/dossiers/tt0635180.md`; enrichment `works/dossiers/tt0635180.enrichment.md`
    LX (Lex Luthor; authority)
    MB (Dr. Isaac Mamba; scientist)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b06-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b06-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
