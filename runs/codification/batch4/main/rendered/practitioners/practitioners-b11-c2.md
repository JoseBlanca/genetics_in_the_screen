You are practitioner coder practitioners-b11-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt1256118 — Containment — dossier `works/dossiers/tt1256118.md`; enrichment `works/dossiers/tt1256118.enrichment.md`
    HO (Dr. Jacob Hood; scientist, investigator)
    RI (Calvert "Cal" Rigdon; scientist, authority)
    PU (Alan Pulido; lay)
- tt1540486 — Love Blurts — dossier `works/dossiers/tt1540486.md`; enrichment `works/dossiers/tt1540486.enrichment.md`
    VE (Veronica Palmer; authority)
    LE (Dr. Lem Hewitt; scientist)
    PH (Dr. Phil Myman; scientist)
- tt6162158 — Jungle Emperor: The Brave Can Change the Future — dossier `works/dossiers/tt6162158.md`; enrichment `works/dossiers/tt6162158.enrichment.md`
    OY (Oyama (O'Donnell in the dub), CEO of Eternal Earth; authority)
    HK (Professor Hikawa (Dr. Halloway in the dub); scientist, authority)
- tt1619880 — Sharktopus — dossier `works/dossiers/tt1619880.md`; enrichment `works/dossiers/tt1619880.enrichment.md`
    NS (Dr. Nathan Sands; scientist, authority)
    NI (Nicole Sands; scientist, engineer)
    CX (Commander Cox; authority)
- tt0993842 — Hanna — dossier `works/dossiers/tt0993842.md`; enrichment `works/dossiers/tt0993842.enrichment.md`
    ER (Erik Heller; operative)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b11-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b11-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
