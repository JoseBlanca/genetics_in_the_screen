You are practitioner coder practitioners-b06-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0119567 — The Lost World: Jurassic Park — dossier `runs/shared/run_k/dossiers/tt0119567.md`; enrichment `runs/shared/run_k/dossiers/tt0119567.enrichment.md`
    HA (John Hammond; authority; fields: genetic, nature_study)
    LU (Peter Ludlow; authority; fields: genetic, nature_study)
    MA (Ian Malcolm; scientist; fields: none)
    SA (Sarah Harding; scientist, clinician; fields: veterinary, nature_study)
    NI (Nick Van Owen; operative; fields: nature_study)
    BU (Robert Burke; scientist; fields: nature_study)
    - fields: genetic (relevant), veterinary (relevant), nature_study (central)
- tt0120550 — Zeus and Roxanne — dossier `runs/shared/run_k/dossiers/tt0120550.md`; enrichment `runs/shared/run_k/dossiers/tt0120550.enrichment.md`
    MB (Mary Beth Dunhill; scientist; fields: nature_study)
    BE (Becky; scientist; fields: nature_study)
    CL (Claude Carver; scientist, authority; fields: nature_study)
    - fields: nature_study (central)
- tt0120685 — Godzilla — dossier `runs/shared/run_k/dossiers/tt0120685.md`; enrichment `runs/shared/run_k/dossiers/tt0120685.enrichment.md`
    NT (Niko "Nick" Tatopoulos; scientist; fields: nature_study)
    EC (Elsie Chapman; scientist; fields: nature_study)
    - fields: genetic (relevant), nature_study (relevant)
- tt0128755 — Time Tracers — dossier `runs/shared/run_k/dossiers/tt0128755.md`; enrichment `runs/shared/run_k/dossiers/tt0128755.enrichment.md`
    RU (J. Rudd; authority; fields: nature_study)
    JU (Julia Duffy; scientist; fields: nature_study)
    HR (John Harmon; scientist; fields: nature_study)
    CG (Dr. Carrington; scientist; fields: none)
    IC (Irina Cho; scientist; fields: none)
    - fields: genetic (mention), nature_study (relevant)
- tt0200469 — Bats — dossier `runs/shared/run_k/dossiers/tt0200469.md`; enrichment `runs/shared/run_k/dossiers/tt0200469.enrichment.md`
    MC (Alexander McCabe; scientist; fields: genetic)
    SC (Sheila Casper; scientist; fields: nature_study)
    JS (Jimmy Sands; scientist; fields: nature_study)
    HD (Tobe Hodge; scientist, authority; fields: nature_study)
    - fields: genetic (central), medical (mention), medical_research (mention), nature_study (relevant)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b06-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b06-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
