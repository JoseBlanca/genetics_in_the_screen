You are practitioner coder practitioners-b04-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0084684 — Silent Rage — dossier `works/dossiers/tt0084684.md`; enrichment `works/dossiers/tt0084684.enrichment.md`
    SP (Dr. Phillip Spires; scientist, clinician, authority)
    VA (Dr. Paul Vaughn; scientist, clinician)
    HA (Dr. Tom Halman; clinician)
- tt0084745 — Swamp Thing — dossier `works/dossiers/tt0084745.md`; enrichment `works/dossiers/tt0084745.enrichment.md`
    AH (Dr. Alec Holland, later the Swamp Thing; scientist)
    LH (Dr. Linda Holland; scientist)
    AR (Anton Arcane; authority)
    WH (Walter Holland; scientist)
- tt0087660 — Macross: Do You Remember Love? — dossier `works/dossiers/tt0087660.md`; enrichment `works/dossiers/tt0087660.enrichment.md`
    
- tt0497532 — Bagi, the Monster of Mighty Nature — dossier `works/dossiers/tt0497532.md`; enrichment `works/dossiers/tt0497532.enrichment.md`
    YI (Professor Yoko Ishigami; scientist)
    CF (the Chief of the SuperLife Center; authority, scientist)
    PM (the President of Monica; authority)
- tt0738551 — Reflections in Terror — dossier `works/dossiers/tt0738551.md`; enrichment `works/dossiers/tt0738551.enrichment.md`
    DI (Diana; scientist, authority)
    JU (Julie (Dr. Juliet Parrish); clinician, scientist)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b04-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b04-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
