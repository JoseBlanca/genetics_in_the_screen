You are practitioner coder practitioners-b03-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0092548 — American Ninja 2: The Confrontation — dossier `works/dossiers/tt0092548.md`; enrichment `works/dossiers/tt0092548.enrichment.md`
    SA (Professor Sanborn; scientist)
    LI (The Lion (Leo Burke); authority)
- tt0644550 — Baby Grobags — dossier `works/dossiers/tt0644550.md`; enrichment `works/dossiers/tt0644550.enrichment.md`
    HE (Helen Zeno; lay)
    CF (Cornelia Firth; authority)
    NG (Ned Grossberg; authority)
- tt0096804 — American Ninja 3: Blood Hunt — dossier `works/dossiers/tt0096804.md`; enrichment `works/dossiers/tt0096804.enrichment.md`
    SX (Dr. Saxon (the Cobra); scientist, authority)
    AN (General Andreas; authority)
- tt0098193 — The Return of Swamp Thing — dossier `works/dossiers/tt0098193.md`; enrichment `works/dossiers/tt0098193.enrichment.md`
    AR (Dr. Anton Arcane; scientist, authority)
    ZU (Dr. Lana Zurrell; scientist)
    RO (Dr. Rochelle; scientist)
    AH (Alec Holland / Swamp Thing; scientist)
- tt0099387 — The Death of the Incredible Hulk — dossier `works/dossiers/tt0099387.md`; enrichment `works/dossiers/tt0099387.enrichment.md`
    BN (David Banner / the Hulk; scientist)
    PR (Dr. Ronald Pratt; scientist)
    AM (Dr. Amy Pratt; scientist)

**Write**, in `runs/codification/batch5/main/practitioners/practitioners-b03-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch5/main/practitioners/practitioners-b03-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
