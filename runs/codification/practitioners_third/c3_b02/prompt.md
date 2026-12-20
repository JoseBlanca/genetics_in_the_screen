You are practitioner coder c3_b02 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (4), each with the people to code (id, name, expertise, units):**
- tt0088083 (Sexmission): files works/dossiers/tt0088083.enrichment.md, works/dossiers/tt0088083.md
  KU (Professor Wiktor Kuppelweiser; scientist)
  MX (Max Paradys; lay)
  AB (Albert Starski; scientist)
  GC (the chief of Genetix; scientist)
  LA (Lamia Reno; scientist)
  YA (Dr. Yanda, chief surgeon; clinician)
- tt0110093 (I Love Trouble): files works/dossiers/tt0110093.enrichment.md, works/dossiers/tt0110093.md
  BK (Dr. Darryl M. Beekman; scientist)
  HV (Alexander Hervey; scientist)
  CH (Wilson (Willy) Chess; authority)
- tt0282178 (Earth vs. the Spider): files works/dossiers/tt0282178.enrichment.md, works/dossiers/tt0282178.md
  QU (Quentin Kemmer; lay)
  CA (Dr. Callaway, BiochemCo's manager; scientist, authority)
  PT (the pathologist; clinician)
- tt0305011 (Clone High): files works/dossiers/tt0305011.enrichment.md, works/dossiers/tt0305011.md
  SC (Principal Cinnamon J. Scudworth; scientist, authority; units: Cloney Island, GESH)
  CV (George Washington Carver (clone); scientist; units: Cloney Island)
  CP (Colonel Principal; authority; units: GESH)


**Write**, in `runs/codification/practitioners_third/c3_b02/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/practitioners_third/c3_b02/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
