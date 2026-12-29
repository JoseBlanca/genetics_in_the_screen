You are practitioner coder practitioners-b02-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0056560 — Tarzan Goes to India — dossier `runs/shared/run_p/dossiers/tt0056560.md`; enrichment `runs/shared/run_p/dossiers/tt0056560.enrichment.md`
    TA (Tarzan; lay; fields: nature_practice)
    MJ (the Maharajah; authority; fields: nature_practice)
    KA (Princess Kamara; lay; fields: nature_practice)
    JA (Jai; lay; fields: nature_practice)
    OH (O'Hara; engineer; fields: nature_practice)
    BR (Bryce; engineer, authority; fields: nature_practice)
    RA (Raju Kumar; engineer; fields: nature_practice)
    - fields: veterinary (mention), nature_practice (central)
- tt0059796 — Those Calloways — dossier `runs/shared/run_p/dossiers/tt0059796.md`; enrichment `runs/shared/run_p/dossiers/tt0059796.enrichment.md`
    CA (Cam Calloway; lay; fields: nature_practice)
    BU (Bucky Calloway; lay; fields: nature_practice)
    AL (Alf Simes; lay; fields: nature_practice)
    - fields: medical (mention), nature_practice (central)
- tt0061334 — Africa: Texas Style — dossier `runs/shared/run_p/dossiers/tt0061334.md`; enrichment `runs/shared/run_p/dossiers/tt0061334.enrichment.md`
    HA (Wing Commander Hayes; lay; fields: nature_practice)
    JS (Jim Sinclair; lay; fields: nature_practice)
    JH (John Henry; lay; fields: nature_practice)
    BK (Karl Bekker; lay; fields: nature_practice)
    FA (Fay Carter; clinician, scientist; fields: veterinary)
    CO (Dr. Hugo Copp; scientist; fields: none)
    OY (Mr. Oyondi; authority; fields: veterinary, nature_practice)
    VT (the vet of the game department; clinician; fields: veterinary)
    BV (Bekker's vet; clinician; fields: veterinary)
    - fields: mind_not_stated (mention), veterinary (relevant), nature_study (mention), nature_practice (central)
- tt0064708 — My Side of the Mountain — dossier `runs/shared/run_p/dossiers/tt0064708.md`; enrichment `runs/shared/run_p/dossiers/tt0064708.enrichment.md`
    SA (Sam Gribley; lay; fields: nature_study, nature_practice)
    MT (Miss Turner; lay; fields: nature_study)
    - fields: genetic (mention), nature_study (central), nature_practice (relevant)
- tt0064875 — Rascal — dossier `runs/shared/run_p/dossiers/tt0064875.md`; enrichment `runs/shared/run_p/dossiers/tt0064875.enrichment.md`
    ST (Sterling North; lay; fields: nature_practice)
    WN (Willard North; lay; fields: nature_practice)
    CS (Constable Stacey; authority; fields: nature_practice)
    - fields: medical (mention), nature_study (mention), nature_practice (central)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b02-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b02-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
