You are practitioner coder practitioners-b11-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt0816711 — World War Z — dossier `works/dossiers/tt0816711.md`; enrichment `works/dossiers/tt0816711.enrichment.md`
    FB (Andrew Fassbach; scientist)
    SP (Dr. Spellman; scientist, clinician)
- tt1408101 — Star Trek Into Darkness — dossier `works/dossiers/tt1408101.md`; enrichment `works/dossiers/tt1408101.enrichment.md`
    SP (Spock; operative, scientist)
    MC (Leonard McCoy; clinician, scientist)
    CM (Carol Marcus; scientist)
    HA (Thomas Harewood; operative)
- tt2282917 — Platinum Data — dossier `works/dossiers/tt2282917.md`; enrichment `works/dossiers/tt2282917.enrichment.md`
    KG (Ryuhei Kagura; scientist)
    MI (Professor Rieko Minakami; clinician, scientist)
    ST (Saki Tateshina; scientist)
    SG (Shiga, head of the institute; authority)
- tt2166226 — A Brand New You — dossier `works/dossiers/tt2166226.md`; enrichment `works/dossiers/tt2166226.enrichment.md`
    SA (Santiago Morales; engineer)
    MU (Murray; scientist)
    OS (the other scientist; scientist)
- tt2962726 — The Anomaly — dossier `works/dossiers/tt2962726.md`; enrichment `works/dossiers/tt2962726.enrichment.md`
    FL (Dr. Francis Langham; scientist, clinician, authority)
    HL (Harkin Langham; authority)
    LE (Leonid Mermov; scientist)

**Write**, in `runs/codification/batch2/main/practitioners/practitioners-b11-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch2/main/practitioners/practitioners-b11-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
