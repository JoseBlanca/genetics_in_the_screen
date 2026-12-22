You are practitioner coder practitioners-b14-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt12837488 — World of Tomorrow Episode Three: The Absent Destinations of David Prime — dossier `works/dossiers/tt12837488.md`; enrichment `works/dossiers/tt12837488.enrichment.md`
    DP (David Prime; lay)
    D2 (David 2; lay)
- tt8322060 — Tremors: Shrieker Island — dossier `works/dossiers/tt8322060.md`; enrichment `works/dossiers/tt8322060.enrichment.md`
    BI (Bill Davidson; authority, operative)
    JA (Dr. Jasmine "Jas" Welker; scientist)
    JI (Jimmy; scientist)
- tt9896768 — The Immortal Wars: Rebirth — dossier `works/dossiers/tt9896768.md`; enrichment `works/dossiers/tt9896768.enrichment.md`
    LA (Laurie Harvey; authority)
    DH (Dominion Harvey; authority)
- tt15662488 — Silent Witness "History - Part Six" — dossier `works/dossiers/tt15662488.md`; enrichment `works/dossiers/tt15662488.enrichment.md`
    NI (Dr Nikki Alexander; scientist, investigator)
    JK (Jack Hodgson; scientist, investigator)
    SI (Simone Tyler; scientist, investigator)
    SR (Professor Sam Ryan; scientist, investigator)
    FM (Fiona Mashaba; scientist)
    ED (Ethan Daley; authority)
    OH (Oscar Harris; authority)
- tt22881862 — NCIS: Los Angeles "Survival of the Fittest" — dossier `works/dossiers/tt22881862.md`; enrichment `works/dossiers/tt22881862.enrichment.md`
    EM (Nicholas Embry; scientist)
    YO (Xander Yost; scientist)
    HN (PFC Hanson; operative)
    WI (Williams, Hanson's roommate; operative)
    BH (the biohacker who helps the agents; scientist)
    LI (Lisa, who runs the lab; scientist, authority)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b14-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b14-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
