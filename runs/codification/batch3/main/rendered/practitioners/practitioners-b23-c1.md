You are practitioner coder practitioners-b23-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0756509 — Kyle XY — dossier `works/dossiers/tt0756509.md`; enrichment `works/dossiers/tt0756509.enrichment.md`
    KY (Kyle (781227); lay; units: S3E7 "Chemistry 101")
    JE (Jessi (781228, XX); lay; units: S3E7 "Chemistry 101")
    AB (Adam Baylin; scientist, authority; units: The pod experiment (Kyle and Jessi))
    WK (William Kern; scientist, authority; units: The pod experiment (Kyle and Jessi))
    BT (Brian Taylor; scientist; units: The pod experiment (Kyle and Jessi))
    SE (Sarah Emerson; scientist; units: The pod experiment (Kyle and Jessi))
    RT (Rebecca Thatcher; authority; units: The pod experiment (Kyle and Jessi))
    JB (Julian Ballantine; authority; units: The pod experiment (Kyle and Jessi))
    NI (Nicole Trager; clinician; units: The pod experiment (Kyle and Jessi))
    MC (Michael Cassidy; authority; units: The pod experiment (Kyle and Jessi), S3E7 "Chemistry 101")
    MK (Mark; scientist; units: The pod experiment (Kyle and Jessi))
    NA (Nate; scientist; units: The pod experiment (Kyle and Jessi), S3E7 "Chemistry 101")
    GK (Grace Kingsley; authority; units: The pod experiment (Kyle and Jessi))
    - settled storylines (units): The pod experiment (Kyle and Jessi) (arc: tt0822571, tt0839010, tt0850017, tt1016113, tt1016118, tt1016125, tt1016117, tt1121509, tt1121514, tt1186338, tt1192781, tt1244971, tt1244973, tt1244962); S3E7 "Chemistry 101" (episode: tt1244971)

**Write**, in `runs/codification/batch3/main/practitioners/practitioners-b23-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch3/main/practitioners/practitioners-b23-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
