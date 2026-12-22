You are practitioner coder practitioners-b01-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0279441 — Out of the Unknown "Stranger in the Family" — dossier `works/dossiers/tt0279441.md`; enrichment `works/dossiers/tt0279441.enrichment.md`
    FA (Charles Wilson, the father; scientist)
    EV (Dr. Evans; scientist, authority)
    BR (Brown; operative, scientist)
    HA (Hall, the man who follows Boy; operative, scientist)
- tt0149027 — Soy leyenda — dossier `works/dossiers/tt0149027.md`; enrichment `works/dossiers/tt0149027.enrichment.md`
    NE (Robert Neville; scientist)
- tt0066349 — Secrets of Sex — dossier `works/dossiers/tt0066349.md`; enrichment `works/dossiers/tt0066349.enrichment.md`
    MC (Mary-Clare; scientist)
    RI (Dr. Rilke; scientist, authority)
- tt0069895 — The Crazies — dossier `works/dossiers/tt0069895.md`; enrichment `works/dossiers/tt0069895.enrichment.md`
    JU (Judy; clinician)
    WA (Dr. Watts; scientist, clinician)
- tt0070423 — The Mutations — dossier `works/dossiers/tt0070423.md`; enrichment `works/dossiers/tt0070423.enrichment.md`
    NO (Professor Nolter; scientist)
    LY (Mr. Lynch; lay)
    RE (Brian Redford; scientist)
    TO (Tony; scientist)
    HE (Hedi; scientist)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b01-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
