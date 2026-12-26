You are practitioner coder practitioners-b01-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_b/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0063465 — Project X — dossier `runs/shared/run_b/dossiers/tt0063465.md`; enrichment `runs/shared/run_b/dossiers/tt0063465.enrichment.md`
    AR (Hagen Arnold; scientist, operative; fields: none)
    CR (Dr. Crowther; scientist; fields: medical, mind_not_stated)
    CG (Dr. Lee Craig; scientist; fields: mind_not_stated)
    TV (Dr. Tony Verity; scientist; fields: mind_not_stated)
    GA (Gregory Gallea; operative; fields: genetic)
    HO (Colonel Holt; authority; fields: mind_not_stated)
    HI (Raymond Hicks; authority; fields: mind_not_stated)
    - fields: genetic (central), medical (relevant), mind_not_stated (central)
- tt0096425 — Watchers — dossier `runs/shared/run_b/dossiers/tt0096425.md`; enrichment `runs/shared/run_b/dossiers/tt0096425.enrichment.md`
    SU (the project superior; authority; fields: genetic)
    - fields: genetic (central), medical (mention), veterinary (mention)
- tt0238552 — Replicant — dossier `runs/shared/run_b/dossiers/tt0238552.md`; enrichment `runs/shared/run_b/dossiers/tt0238552.enrichment.md`
    ST (Stan Reisman; authority; fields: genetic)
    - fields: genetic (central), medical (mention), mind_not_stated (mention)
- tt0239496 — Jack Frost 2: Revenge of the Mutant Killer Snowman — dossier `runs/shared/run_b/dossiers/tt0239496.md`; enrichment `runs/shared/run_b/dossiers/tt0239496.enrichment.md`
    
    - fields: genetic (central), medical (mention), psychiatric (mention)
- tt0384833 — Frankenfish — dossier `runs/shared/run_b/dossiers/tt0384833.md`; enrichment `runs/shared/run_b/dossiers/tt0384833.enrichment.md`
    JE (Jeff; lay; fields: genetic)
    MC (Mary Callahan; scientist; fields: none)
    - fields: genetic (relevant)

**Write**, in `runs/shared/run_b/practitioners/practitioners-b01-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_b/practitioners/practitioners-b01-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
