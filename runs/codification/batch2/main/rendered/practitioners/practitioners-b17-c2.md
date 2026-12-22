You are practitioner coder practitioners-b17-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0218791 — Sherlock Holmes in the 22nd Century — dossier `works/dossiers/tt0218791.md`; enrichment `works/dossiers/tt0218791.enrichment.md`
    HO (Sherlock Holmes; investigator; units: Clone Moriarty)
    MO (Professor James Moriarty, the clone; authority; units: Clone Moriarty)
    FE (Martin Fenwick; scientist; units: Clone Moriarty)
    HG (Sir Evan Hargreaves; scientist; units: Clone Moriarty)
    BL (Dr. Percy Blessington; clinician, scientist; units: Clone Moriarty)
    VI (Victor Hatherley; scientist; units: Clone Moriarty)
    WO (Michael Wooten; scientist; units: Clone Moriarty)
    JI (Jill Foxworth; lay; units: Clone Moriarty)
    VM (Victor Morris; scientist; units: S1E5 "The Crooked Man")
    BA (James Barclay; scientist, authority; units: S1E5 "The Crooked Man")
    CP (Chapman; scientist; units: S1E8 "The Scales of Justice")
    RO (Dr. Grimesby Roylott; scientist; units: S1E8 "The Scales of Justice")
    HE (Dr. Helen Roylott; scientist; units: S1E8 "The Scales of Justice")
    PR (Professor Jacob Presbury; scientist; units: S2E6 "The Adventure of the Creeping Man")
    TR (Trevor Bennett; scientist; units: S2E6 "The Adventure of the Creeping Man")
    - settled storylines (units): Clone Moriarty (arc: tt0922733, tt0922736, tt0922740, tt0922738, tt0922721, tt0922734, tt0922726, tt0922727); S1E5 "The Crooked Man" (episode: tt0922732); S1E8 "The Scales of Justice" (episode: tt0922741); S2E6 "The Adventure of the Creeping Man" (episode: tt0922722)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b17-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b17-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
