You are practitioner coder practitioners-b06-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0098321 — Shocking Dark — dossier `works/dossiers/tt0098321.md`; enrichment `works/dossiers/tt0098321.enrichment.md`
    RA (Professor Henry Raphelson; scientist, authority)
    SD (Dr. Sara Drumbull; scientist)
- tt0684172 — Polymorph — dossier `works/dossiers/tt0684172.md`; enrichment `works/dossiers/tt0684172.enrichment.md`
    
- tt0099701 — The Rift — dossier `works/dossiers/tt0099701.md`; enrichment `works/dossiers/tt0099701.enrichment.md`
    MM (Mark Macey; scientist)
    TG (Tony Garber; scientist)
    NC (Lieutenant Nina Crowley; scientist)
- tt0102800 — Robot Jox — dossier `works/dossiers/tt0102800.md`; enrichment `works/dossiers/tt0102800.enrichment.md`
    LP (Professor Laplace; scientist, authority)
- tt0109078 — Alien Nation: Dark Horizon — dossier `works/dossiers/tt0109078.md`; enrichment `works/dossiers/tt0109078.enrichment.md`
    GF (George Francisco; investigator)
    CA (Cathy Frankel; scientist, clinician)
    BR (Phyllis Bryant; authority)
    FS (the Purist who sent the flowers; operative)

**Write**, in `runs/codification/batch4/main/practitioners/practitioners-b06-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch4/main/practitioners/practitioners-b06-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
