You are practitioner coder practitioners-b16-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt22713098 — Episode #2.24 — dossier `works/dossiers/tt22713098.md`; enrichment `works/dossiers/tt22713098.enrichment.md`
    SH (Jiang Shiyi; operative)
- tt21308888 — Paradise — dossier `works/dossiers/tt21308888.md`; enrichment `works/dossiers/tt21308888.enrichment.md`
    SO (Sophie Theissen; scientist, authority)
    MX (Max Toma; lay)
    EL (Elena Toma; clinician)
    BG (Dr. Berg; clinician)
- tt32123395 — Altered — dossier `works/dossiers/tt32123395.md`; enrichment `works/dossiers/tt32123395.enrichment.md`
    KE (Senator Frank Kessler; authority, scientist)
    LS (Dr. Liam Smith; scientist)
- tt31036941 — Jurassic World Rebirth — dossier `works/dossiers/tt31036941.md`; enrichment `works/dossiers/tt31036941.enrichment.md`
    WI (Williams; scientist)
    KR (Martin Krebs; authority)
    LO (Dr. Henry Loomis; scientist)
    ZB (Zora Bennett; operative)
- tt8707622 — Rogue Trooper — dossier `works/dossiers/tt8707622.md`; enrichment `works/dossiers/tt8707622.enrichment.md`
    

**Write**, in `runs/codification/batch3/main/practitioners/practitioners-b16-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch3/main/practitioners/practitioners-b16-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
