You are practitioner coder dry1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment lists.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (4), each with the people to code (id, name, expertise, units):**
- tt0067525 (The Omega Man): files works/dossiers/tt0067525.enrichment.md, works/dossiers/tt0067525.md
  NE (Robert Neville; scientist, clinician, operative)
- tt0020549 (The Very Idea): files works/dossiers/tt0020549.enrichment.md, works/dossiers/tt0020549.md
  AC (Alan Camp; scientist)
  JG (Joe Garvin; lay)
  NO (Nora; lay)
- tt8782974 (Mommy's Little Princess): files works/dossiers/tt8782974.enrichment.md, works/dossiers/tt8782974.md
  LZ (Lizzy; lay)
  JU (Julianna; lay)
  BT (Bethany; lay)
  DO (Bethany's uncle Donald; investigator)
- tt20565150 (Triptych): files works/dossiers/tt20565150.enrichment.md, works/dossiers/tt20565150.md
  JB (Dr. Julia Bátiz; clinician, scientist, authority; units: Triad Project, clones)
  BS (Dr. Bernardo Sáenz; clinician, authority; units: Triad Project)
  MY (Dr. Meyer; scientist; units: Triad Project)
  MI (Mila; operative; units: Triad Project)
  HS (Captain Humberto Solana; investigator; units: Triad Project)
  AL (Aleida Trujano; lay; units: Triad Project)
  BE (Rebecca "Becca" Fuentes; investigator; units: Triad Project, clones)
  TA (Tamara Sánchez; lay; units: Triad Project, clones)
  FT (Federico Trujano (Aleida's father); clinician, authority; units: Triad Project)
  DF (Dolores Fuentes (Becca's mother); lay; units: Triad Project)
  BF (Beatriz Fonseca; clinician; units: Triad Project)

**Write**, in `runs/codification/practitioners_dryrun/coder1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list; every trait; an evidence line for each value other than `not_shown`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/practitioners_dryrun/coder1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
