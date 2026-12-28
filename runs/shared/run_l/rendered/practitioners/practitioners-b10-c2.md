You are practitioner coder practitioners-b10-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt2033947 — Aazaan — dossier `runs/shared/run_l/dossiers/tt2033947.md`; enrichment `runs/shared/run_l/dossiers/tt2033947.enrichment.md`
    DOC (the Doctor; operative; fields: genetic, medical_research)
    MAH (Mahfouz; scientist, clinician; fields: medical_research)
    - fields: genetic (central), medical (mention), medical_research (relevant)
- tt2128312 — The River "The Experiment" — dossier `runs/shared/run_l/dossiers/tt2128312.md`; enrichment `runs/shared/run_l/dossiers/tt2128312.enrichment.md`
    EMM (Emmet Cole; scientist; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (mention), medical_research (central), nature_study (mention)
- tt22769820 — Legion of Super-Heroes — dossier `runs/shared/run_l/dossiers/tt22769820.md`; enrichment `runs/shared/run_l/dossiers/tt22769820.enrichment.md`
    BRN (Brainiac; authority; fields: genetic)
    - fields: genetic (relevant), medical (mention)
- tt2302966 — I — dossier `runs/shared/run_l/dossiers/tt2302966.md`; enrichment `runs/shared/run_l/dossiers/tt2302966.enrichment.md`
    VAS (Dr. Vasudevan; clinician; fields: genetic, medical)
    THI (Dr. Thiruvengadam; clinician; fields: medical)
    - fields: genetic (central), medical (relevant)
- tt23137390 — Immaculate — dossier `runs/shared/run_l/dossiers/tt23137390.md`; enrichment `runs/shared/run_l/dossiers/tt23137390.enrichment.md`
    TED (Father Sal Tedeschi; scientist, authority; fields: genetic)
    GAL (Dr. Gallo; clinician; fields: medical)
    - fields: genetic (central), medical (relevant)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b10-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b10-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
