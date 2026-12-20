You are practitioner coder c3_b03 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0459392 (Hammerhead: Shark Frenzy): files works/dossiers/tt0459392.enrichment.md, works/dossiers/tt0459392.md
  KI (Dr. Preston King; scientist)
  ME (Dr. Katie Medevenko; scientist)
  KR (Dr. Krause; scientist)
- tt0466391 (Painkiller Jane): files works/dossiers/tt0466391.enrichment.md, works/dossiers/tt0466391.md
  ER (Peter Erfan (Irfan), alias Dr. Graham Knight and Captain Lucas Insley; scientist)
  WA (Colonel Ian Watts; authority)
- tt13110406 (Krispr): files works/dossiers/tt13110406.enrichment.md, works/dossiers/tt13110406.md
  EL (Dr Elijah Roelof; scientist)
  KR (Krispr G4-667 (Eve); lay)
  CR (Christian, head of the stem-cell department; scientist)
- tt1461321 (Fringe "Night of Desirable Objects"): files works/dossiers/tt1461321.enrichment.md, works/dossiers/tt1461321.md
  AH (Andre Hughes; clinician, scientist)
  WB (Walter Bishop; scientist)
- tt31425731 (Playdate): files works/dossiers/tt31425731.enrichment.md, works/dossiers/tt31425731.md
  MD (Simon Maddox; scientist, authority)
  KU (Colonel Kurtz; authority)


**Write**, in `runs/codification/practitioners_third/c3_b03/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/practitioners_third/c3_b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
