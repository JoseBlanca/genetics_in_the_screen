You are practitioner coder practitioners-b04-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0548926 — Cyborg — dossier `works/dossiers/tt0548926.md`; enrichment `works/dossiers/tt0548926.enrichment.md`
    AR (Dr. Arno; scientist)
    KR (Klaus Reichman; authority)
    CE (the head of Krestline; authority)
- tt0142234 — Dragon Ball Z: Bio-Broly — dossier `works/dossiers/tt0142234.md`; enrichment `works/dossiers/tt0142234.enrichment.md`
    JA (Mr. Jaguar; authority)
    CO (Dr. Collie; scientist)
    NI (Dr. Nine (Nain); scientist)
    MA (Maloja, the expelled shaman; lay)
- tt0112319 — Alien Nation: Body and Soul — dossier `works/dossiers/tt0112319.md`; enrichment `works/dossiers/tt0112319.enrichment.md`
    CB (Chorboke, posing as Roger Benson; scientist, authority)
    TV (Dr. Adrian Tivoli, formerly Vesant; scientist, clinician)
    CA (Dr. Cathy Frankel; clinician, scientist)
- tt0117218 — The Nutty Professor — dossier `works/dossiers/tt0117218.md`; enrichment `works/dossiers/tt0117218.enrichment.md`
    SK (Sherman Klump; scientist)
    BL (Buddy Love; lay)
    JA (Jason; scientist)
    CA (Carla Purty; scientist)
- tt0668504 — The Underneath/Phantom Limb — dossier `works/dossiers/tt0668504.md`; enrichment `works/dossiers/tt0668504.enrichment.md`
    DY (Connor Doyle; investigator, scientist, authority)
    AN (the O.S.I.R. analyst who does the autopsy; scientist, investigator)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b04-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b04-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
