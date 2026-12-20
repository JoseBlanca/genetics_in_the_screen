You are practitioner coder c3_b05 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0204993 (Dark Angel): files works/dossiers/tt0204993.enrichment.md, works/dossiers/tt0204993.md
  MX (Max Guevara (X5-452); operative; units: Logan virus)
  LY (Colonel Donald Lydecker; authority, operative; units: Manticore, Tinga)
  RF (Elizabeth Renfro (Madame X); authority; units: Tinga, Logan virus, Manticore)
  SD (Sandeman; scientist, authority; units: Manticore, Logan virus, Breeding cult, Freaks in public)
  LO (Logan Cale (Eyes Only); investigator; units: Red Series)
  HN (Hannah, a Manticore nurse; clinician; units: Manticore)
  TN (Dr. Tanaka; scientist, clinician; units: Manticore)
  JH (Johanssen; authority, operative; units: Red Series)
  SC (Dr. Sam Carr; clinician; units: Red Series)
  LT (the ex-Manticore lab tech; scientist; units: Logan virus)
  AW (Ames White; authority, operative; units: Logan virus, Breeding cult, Freaks in public)
  SV (the scientist who treats Max's virus; scientist; units: Logan virus)
  GE (Dr. George (CDC); clinician, scientist; units: Logan virus)
  NB (Nurse Elizabeth Blanchard; clinician; units: Logan virus)
  SH (Dr. Shankar; clinician; units: Logan virus)
  CY (Cyril; scientist; units: Freaks in public)
  DI (Diamond; lay; units: Shorties in Love)
  CR (Croal, Synthedyne's CEO; authority; units: Shorties in Love)


**Write**, in `runs/codification/practitioners_third/c3_b05/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/practitioners_third/c3_b05/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
