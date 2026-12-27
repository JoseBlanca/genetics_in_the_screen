You are practitioner coder practitioners-b14-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt13375990 — Episode #1.4 — dossier `runs/shared/run_k/dossiers/tt13375990.md`; enrichment `runs/shared/run_k/dossiers/tt13375990.enrichment.md`
    LN (Li Nanen; lay; fields: nature_study)
    ZE (Zhou Erwen; scientist; fields: nature_study)
    GM (Gao Mu; scientist; fields: nature_study)
    PB (Professor Bai; scientist; fields: nature_study)
    WS (Wu Suowei; scientist; fields: nature_study)
    YB (Yu Buji; lay; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), nature_study (central)
- tt1350498 — Mega Shark vs. Giant Octopus — dossier `runs/shared/run_k/dossiers/tt1350498.md`; enrichment `runs/shared/run_k/dossiers/tt1350498.enrichment.md`
    MN (Emma MacNeil; scientist; fields: nature_study)
    LS (Lamar Sanders; scientist; fields: nature_study)
    SH (Seiji Shimada; scientist; fields: nature_study)
    VI (Vince; not_stated; fields: nature_study)
    DR (Dick Richie; authority; fields: nature_study)
    BX (Allan Baxter; authority; fields: nature_study)
    - fields: nature_study (central)
- tt1405865 — The Revenge of the Plants — dossier `runs/shared/run_k/dossiers/tt1405865.md`; enrichment `runs/shared/run_k/dossiers/tt1405865.enrichment.md`
    AN (Annie Edison; lay; fields: nature_study)
    RX (Roxy; lay; fields: nature_study)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (central)
- tt1436562 — Rio — dossier `runs/shared/run_k/dossiers/tt1436562.md`; enrichment `runs/shared/run_k/dossiers/tt1436562.enrichment.md`
    TU (Túlio Monteiro; scientist, clinician; fields: nature_study)
    LI (Linda Gunderson; lay; fields: nature_study)
    - fields: genetic (mention), veterinary (mention), nature_study (relevant)
- tt15006372 — Journey of My Heart — dossier `runs/shared/run_k/dossiers/tt15006372.md`; enrichment `runs/shared/run_k/dossiers/tt15006372.enrichment.md`
    AB (Abby Morgan; scientist; fields: nature_study)
    AL (Alice Hughes; lay; fields: nature_study)
    DV (Davis; authority; fields: nature_study)
    HR (Harry; not_stated; fields: nature_study)
    - fields: veterinary (mention), nature_study (central)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b14-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b14-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
