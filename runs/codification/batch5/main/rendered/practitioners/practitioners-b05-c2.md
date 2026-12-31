You are practitioner coder practitioners-b05-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0118583 — Alien: Resurrection — dossier `works/dossiers/tt0118583.md`; enrichment `works/dossiers/tt0118583.enrichment.md`
    WR (Mason Wren; scientist, authority)
    GE (Jonathan Gediman; scientist)
    WI (Carlyn Williamson; scientist)
    PE (General Martin Perez; authority, operative)
- tt0130423 — The Third Twin — dossier `works/dossiers/tt0130423.md`; enrichment `works/dossiers/tt0130423.enrichment.md`
    JF (Jeannie Ferrami; scientist, investigator)
    BJ (Berrington Jones; scientist, authority)
    LI (Lisa; scientist)
- tt0706806 — Raven's Revenge — dossier `works/dossiers/tt0706806.md`; enrichment `works/dossiers/tt0706806.enrichment.md`
    BI (Bird; scientist)
    CO (Corbin; authority)
- tt0119891 — Phantoms — dossier `works/dossiers/tt0119891.md`; enrichment `works/dossiers/tt0119891.enrichment.md`
    FL (Timothy Flyte; scientist)
    HA (Bryce Hammond; authority, investigator)
    JE (Jenny Pailey; clinician)
    LI (Lisa Pailey; lay)
- tt0189973 — Lupin the 3rd: Crisis in Tokyo — dossier `works/dossiers/tt0189973.md`; enrichment `works/dossiers/tt0189973.enrichment.md`
    IS (Dr. Isshiki; scientist, clinician)
    SU (Michael Suzuki (the real one, posing as the bodyguard Gondo); authority)
    DB (the double of Suzuki; authority)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b05-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b05-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
