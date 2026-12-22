You are practitioner coder practitioners-b08-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0260136 — The Avenging Fist — dossier `works/dossiers/tt0260136.md`; enrichment `works/dossiers/tt0260136.enrichment.md`
    CO (Combat 21 (War 21); operative)
- tt0187738 — Blade II — dossier `works/dossiers/tt0187738.md`; enrichment `works/dossiers/tt0187738.enrichment.md`
    DA (Eli Damaskinos; scientist, authority)
    NY (Nyssa Damaskinos; operative, scientist)
- tt0270688 — Teknolust — dossier `works/dossiers/tt0270688.md`; enrichment `works/dossiers/tt0270688.enrichment.md`
    RO (Rosetta Stone; scientist)
    MA (Marinne; lay)
    PC (the professor (Crick); scientist)
- tt0347016 — In Your Hands — dossier `works/dossiers/tt0347016.md`; enrichment `works/dossiers/tt0347016.enrichment.md`
    AN (Anna; lay)
    FR (Frank; lay)
    DR (the hospital doctor; clinician)
- tt0443567 — Left Behind: World at War — dossier `works/dossiers/tt0443567.md`; enrichment `works/dossiers/tt0443567.enrichment.md`
    NC (Nicolae Carpathia; authority)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b08-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b08-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
