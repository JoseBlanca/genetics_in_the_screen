You are practitioner coder practitioners-b06-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0559162 — Blood Will Out — dossier `works/dossiers/tt0559162.md`; enrichment `works/dossiers/tt0559162.enrichment.md`
    OT (Dr. Gregory Othon; scientist, clinician)
    RU (Martin Rutgers; authority, operative)
    MS (Dr. Mark Sloan; clinician, investigator)
    SN (Susan, Jesse's nurse girlfriend; clinician)
- tt0178223 — After the Truth — dossier `works/dossiers/tt0178223.md`; enrichment `works/dossiers/tt0178223.enrichment.md`
    ME (Josef Mengele; scientist, clinician)
    HI (Hilde Rohm; clinician)
- tt0703703 — Second Generation — dossier `works/dossiers/tt0703703.md`; enrichment `works/dossiers/tt0703703.enrichment.md`
    RY (Ryan Ollman; scientist)
    DE (Dr. Derek Ollman; scientist)
    SH (Sheila; scientist)
- tt0190273 — Blood — dossier `works/dossiers/tt0190273.md`; enrichment `works/dossiers/tt0190273.enrichment.md`
    DY (Dr. Carl Dyson; scientist, authority)
- tt0239496 — Jack Frost 2: Revenge of the Mutant Killer Snowman — dossier `works/dossiers/tt0239496.md`; enrichment `works/dossiers/tt0239496.enrichment.md`
    PS (Sam's psychiatrist; clinician)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b06-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b06-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
