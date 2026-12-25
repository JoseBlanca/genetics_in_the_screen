You are practitioner coder practitioners-b24-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0760437 — Ben 10 — dossier `works/dossiers/tt0760437.md`; enrichment `works/dossiers/tt0760437.enrichment.md`
    GW (Gwen Tennyson; lay; units: Animo)
    AN (Dr. Aloysius Animo; scientist; units: Animo)
    KL (Dr. Kelly; scientist; units: Animo)
    VI (Vilgax; authority; units: Animo)
    ZS (Ghostfreak (Zs'Skayr); authority; units: Ghostfreak)
    VK (Dr. Viktor; scientist, engineer; units: Ghostfreak)
    MU (the Mummy; operative; units: Ghostfreak)
    AZ (Azmuth; scientist; units: Secret of the Omnitrix)
    MY (Myaxx; scientist; units: Secret of the Omnitrix)
    - settled storylines (units): Animo (arc: tt0803915, tt0859901, tt0907979, tt1072776, tt1159741); Omnitrix bond (arc: tt0803905, tt0803910, tt0879431, tt1159741, tt1159742, tt17544392); Kevin 11 (arc: tt0803906, tt0826281, tt0879431, tt1127383); Ghostfreak (arc: tt0847943, tt0849835, tt0915899, tt1014200); Secret of the Omnitrix (arc: tt1159741, tt1159742, tt17544392)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b24-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b24-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
