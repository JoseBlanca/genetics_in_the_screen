You are practitioner coder c3_b06 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise).

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0374455 (Stargate Atlantis): files works/dossiers/tt0374455.enrichment.md, works/dossiers/tt0374455.md
  BE (Dr. Carson Beckett; clinician, scientist; units: ATA gene, The Gift, Retrovirus, Tao of Rodney, Michael's hybrids)
  BC (the Beckett clone; clinician, scientist; units: Michael's hybrids)
  MK (Dr. Rodney McKay; scientist; units: ATA gene, Tao of Rodney, Michael's hybrids)
  SH (Lt. Col. John Sheppard; operative; units: Retrovirus, Michael's hybrids, ATA gene)
  WE (Dr. Elizabeth Weir; authority; units: Retrovirus)
  KE (Dr. Jennifer Keller; clinician, scientist; units: Michael's hybrids, Keller's gene therapy)
  WO (Richard Woolsey; authority; units: Keller's gene therapy)
  ZE (Dr. Radek Zelenka; scientist; units: Retrovirus, Tao of Rodney)
  LP (the Lord Protector; authority; units: ATA gene)
  MA (Mara; lay; units: ATA gene)
  OT (Otho; authority; units: ATA gene)
  CO (Cowen; authority; units: ATA gene)
  WS (the Wraith scientist who experimented on Teyla's ancestors; scientist; units: The Gift)
  EL (Ellia; lay; units: Retrovirus)
  MI (Michael Kenmore; scientist; units: Retrovirus, Michael's hybrids)
  WQ (the Queen of Michael's hive; authority; units: Retrovirus)
  WQS (the Queen of the cloning facility; authority; units: Spoils of War)
  TD (Todd; authority; units: Spoils of War, Keller's gene therapy)
  AL (the Asgard leader; authority, scientist; units: The Lost Tribe)
  JA (Dr. Daniel Jackson; scientist; units: The Lost Tribe)


**Write**, in `runs/codification/practitioners_third/c3_b06/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/practitioners_third/c3_b06/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
