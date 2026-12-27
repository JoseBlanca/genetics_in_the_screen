You are practitioner coder practitioners-b02-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0061550 — Gappa the Triphibian Monster — dossier `runs/shared/run_k/dossiers/tt0061550.md`; enrichment `runs/shared/run_k/dossiers/tt0061550.enrichment.md`
    TO (Tonoka; scientist; fields: nature_study)
    KU (Hiroshi Kurosaki; lay; fields: nature_study)
    IT (Itoko Koyanagi; lay; fields: nature_study)
    FU (Funazu; authority; fields: nature_study)
    - fields: nature_study (relevant)
- tt0063442 — Planet of the Apes — dossier `runs/shared/run_k/dossiers/tt0063442.md`; enrichment `runs/shared/run_k/dossiers/tt0063442.enrichment.md`
    DO (Dodge; scientist; fields: none)
    ZI (Zira; clinician, scientist; fields: psychological, veterinary, nature_study)
    CO (Cornelius; scientist; fields: nature_study)
    ZA (Dr. Zaius; authority; fields: medical_research, veterinary)
    GA (Galen; clinician; fields: veterinary)
    - fields: genetic (mention), medical (mention), medical_research (relevant), psychiatric (mention), psychological (relevant), veterinary (relevant), nature_study (central)
- tt0069946 — The Day of the Dolphin — dossier `runs/shared/run_k/dossiers/tt0069946.md`; enrichment `runs/shared/run_k/dossiers/tt0069946.enrichment.md`
    TE (Jake Terrell; scientist, authority; fields: nature_study)
    MT (Maggie Terrell; scientist; fields: nature_study)
    DE (Harold DeMilo; authority; fields: nature_study)
    - fields: veterinary (mention), nature_study (central)
- tt0070531 — Phase IV — dossier `runs/shared/run_k/dossiers/tt0070531.md`; enrichment `runs/shared/run_k/dossiers/tt0070531.enrichment.md`
    HU (Ernest Hubbs; scientist, authority; fields: nature_study)
    LE (James Lesko; scientist; fields: nature_study)
    - fields: genetic (mention), nature_study (central)
- tt0075425 — Where Adam Stood — dossier `runs/shared/run_k/dossiers/tt0075425.md`; enrichment `runs/shared/run_k/dossiers/tt0075425.enrichment.md`
    GO (Philip Gosse; scientist; fields: nature_study)
    BR (William Brackley; scientist; fields: nature_study)
    DA (Charles Darwin; scientist; fields: nature_study)
    - fields: psychiatric (mention), nature_study (central)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b02-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
