You are practitioner coder practitioners-b09-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0310851 — The Case of the Whitechapel Vampire — dossier `runs/shared/run_k/dossiers/tt0310851.md`; enrichment `runs/shared/run_k/dossiers/tt0310851.enrichment.md`
    CH (Dr Chagas; scientist; fields: nature_study)
    AB (Brother Abel; clinician; fields: medical)
    MA (Brother Marstoke; authority; fields: medical)
    MG (Sister Margaret; clinician; fields: medical)
    - fields: medical (relevant), medical_research (mention), nature_study (relevant)
- tt0311113 — Master and Commander: The Far Side of the World — dossier `runs/shared/run_k/dossiers/tt0311113.md`; enrichment `runs/shared/run_k/dossiers/tt0311113.enrichment.md`
    MT (Dr Stephen Maturin; clinician, scientist; fields: medical, nature_study)
    BK (Lord Blakeney; operative; fields: nature_study)
    PD (Padeen Colman; clinician; fields: medical, nature_study)
    HG (Higgins; clinician; fields: medical)
    - fields: medical (relevant), nature_study (relevant)
- tt0313300 — The Blue Butterfly — dossier `runs/shared/run_k/dossiers/tt0313300.md`; enrichment `runs/shared/run_k/dossiers/tt0313300.enrichment.md`
    OS (Alan Osborn; scientist; fields: nature_study)
    PT (Pete Carlton; lay; fields: nature_study)
    - fields: medical (mention), nature_study (central)
- tt0329485 — The Butterfly — dossier `runs/shared/run_k/dossiers/tt0329485.md`; enrichment `runs/shared/run_k/dossiers/tt0329485.enrichment.md`
    JU (Julien; lay; fields: nature_study)
    EL (Elsa; lay; fields: nature_study)
    IB (Isabelle, Elsa's mother; clinician; fields: none)
    MN (the man who trades the sighting; not_stated; fields: nature_study)
    - fields: medical (mention), psychiatric (mention), nature_study (central)
- tt0339291 — A Series of Unfortunate Events — dossier `runs/shared/run_k/dossiers/tt0339291.md`; enrichment `runs/shared/run_k/dossiers/tt0339291.enrichment.md`
    MM (Dr Montgomery Montgomery, Uncle Monty; scientist; fields: nature_study)
    GU (Gustav, Monty's assistant; scientist; fields: nature_study)
    - fields: nature_study (relevant)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b09-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b09-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
