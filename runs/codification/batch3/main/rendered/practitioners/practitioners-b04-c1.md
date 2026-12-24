You are practitioner coder practitioners-b04-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0075035 — Panic — dossier `works/dossiers/tt0075035.md`; enrichment `works/dossiers/tt0075035.enrichment.md`
    AD (Professor Adams; scientist)
    JA (Jane Blake; scientist)
    MI (Mr. Milton; authority)
    SC (Sir Charles; authority)
    DO (the doctor who isolates the virus; clinician, scientist)
- tt0084726 — Star Trek II: The Wrath of Khan — dossier `works/dossiers/tt0084726.md`; enrichment `works/dossiers/tt0084726.enrichment.md`
    SP (Spock; scientist, operative, authority)
- tt0681826 — Science for Sale — dossier `works/dossiers/tt0681826.md`; enrichment `works/dossiers/tt0681826.enrichment.md`
    FL (Paul Flynn; scientist, clinician)
    QU (Dr. Quincy; investigator, scientist)
    WI (Christine Winston; clinician, authority)
    CA (Garfield Calhoun; authority)
- tt0109057 — Ai City — dossier `works/dossiers/tt0109057.md`; enrichment `works/dossiers/tt0109057.enrichment.md`
    AL (the Genetic Alloy (as Lai Lo Ching); scientist)
    LE (Kuu Ragua Lee; authority)
- tt0094074 — Superman IV: The Quest for Peace — dossier `works/dossiers/tt0094074.md`; enrichment `works/dossiers/tt0094074.enrichment.md`
    LU (Lex Luthor; scientist)
    LE (Lenny Luthor; lay)

**Write**, in `runs/codification/batch3/main/practitioners/practitioners-b04-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch3/main/practitioners/practitioners-b04-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
