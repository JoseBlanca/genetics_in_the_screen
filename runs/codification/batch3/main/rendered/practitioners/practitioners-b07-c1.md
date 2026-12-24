You are practitioner coder practitioners-b07-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0698552 — The Gettysburg Virus — dossier `works/dossiers/tt0698552.md`; enrichment `works/dossiers/tt0698552.enrichment.md`
    OLGA (Olga Vukavitch; scientist)
    FORS (Stanford Forsythe; scientist, authority)
    POE (Kevin Poe; scientist)
    DEV (the developer of the antitoxin; scientist)
- tt0157262 — 2001: A Space Travesty — dossier `works/dossiers/tt0157262.md`; enrichment `works/dossiers/tt0157262.enrichment.md`
    PRATT (Griffin Pratt; scientist, authority)
    KUN (Uschi Künstler; scientist)
- tt0228786 — The Crimson Rivers — dossier `works/dossiers/tt0228786.md`; enrichment `works/dossiers/tt0228786.enrichment.md`
    SF (Sertys's father; not_stated)
    CA (Remy Callois; lay)
    SE (Philippe Sertys; clinician, scientist)
    CH (Dr. Bernard Chernezé; clinician)
    FA (Fanny Ferreira; not_applicable)
- tt0239641 — Mimic 2 — dossier `works/dossiers/tt0239641.md`; enrichment `works/dossiers/tt0239641.enrichment.md`
    TY (Dr. Susan Tyler; scientist)
    RE (Remi Panos; scientist)
- tt0292634 — Raptor — dossier `works/dossiers/tt0292634.md`; enrichment `works/dossiers/tt0292634.enrichment.md`
    HY (Dr. Frank Hyde; scientist)
    KA (Karen; scientist)
    LY (Lyle; scientist)

**Write**, in `runs/codification/batch3/main/practitioners/practitioners-b07-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch3/main/practitioners/practitioners-b07-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
