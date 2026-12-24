You are practitioner coder practitioners-b14-c1 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, units):**
- tt7329298 — The Replacement — dossier `works/dossiers/tt7329298.md`; enrichment `works/dossiers/tt7329298.enrichment.md`
    AB (Abe Stagsen; lay)
    PC (President Abe; authority)
- tt8128866 — Triassic World — dossier `works/dossiers/tt8128866.md`; enrichment `works/dossiers/tt8128866.enrichment.md`
    MM (Marisa Martinelli; scientist, authority)
    DI (Diana Osgood; scientist)
    CO (Charles Ovidio; scientist)
    EV (Eva Nieves; scientist)
    HG (Steven Hagen; lay)
- tt8507474 — ADHD Is Necessary — dossier `works/dossiers/tt8507474.md`; enrichment `works/dossiers/tt8507474.enrichment.md`
    JY (Juan Yang (Mrs. Yang); lay)
    HE (Dr. Yi-xian He; scientist, clinician)
    DR (the doctor who diagnoses ADHD; clinician)
    LE (the school lecturer on genetics; lay)
- tt10662348 — Captain Underpants and the Confounding Concoction of the Crooked Combotato — dossier `works/dossiers/tt10662348.md`; enrichment `works/dossiers/tt10662348.enrichment.md`
    ME (Melvin Sneedly; scientist, engineer)
- tt5007434 — Breakdown Forest — dossier `works/dossiers/tt5007434.md`; enrichment `works/dossiers/tt5007434.enrichment.md`
    RP (the Ribbeck brother who is poisoned; scientist, authority)
    FI (the billionaire who finances the game; lay)
    FR (Dr. Froelich; clinician)
    WI (Witos; operative)

**Write**, in `runs/codification/batch3/main/practitioners/practitioners-b14-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch3/main/practitioners/practitioners-b14-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
