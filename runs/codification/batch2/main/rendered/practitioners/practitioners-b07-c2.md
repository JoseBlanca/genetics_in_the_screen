You are practitioner coder practitioners-b07-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0708634 — Star Trek: Deep Space Nine "The Quickening" — dossier `works/dossiers/tt0708634.md`; enrichment `works/dossiers/tt0708634.enrichment.md`
    BA (Julian Bashir; clinician, scientist)
    DX (Jadzia Dax; scientist)
    TR (Trevean; clinician)
- tt0119961 — Body Armor — dossier `works/dossiers/tt0119961.md`; enrichment `works/dossiers/tt0119961.enrichment.md`
    KR (Ramsey Krago; scientist, authority)
    SL (Sloane Matthews; lay)
    ER (Dr. Erhardt; scientist)
    MN (Dr. Anthony Mane; scientist)
- tt0272880 — Tekken: The Motion Picture — dossier `works/dossiers/tt0272880.md`; enrichment `works/dossiers/tt0272880.enrichment.md`
    BO (Dr. Bosconovitch; scientist, clinician, engineer)
    LE (Lee Chaolan; authority)
    HE (Heihachi Mishima; authority)
- tt0631314 — Lexx "Love Grows" — dossier `works/dossiers/tt0631314.md`; enrichment `works/dossiers/tt0631314.enrichment.md`
    RH (790; scientist)
- tt0218080 — Agent Red — dossier `works/dossiers/tt0218080.md`; enrichment `works/dossiers/tt0218080.enrichment.md`
    LC (Linda Christian; scientist)
    KT (Dr. Nikolai Kretz; operative)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b07-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b07-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
