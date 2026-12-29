You are practitioner coder practitioners-b12-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0514236 — Érase una rata — dossier `runs/shared/run_p/dossiers/tt0514236.md`; enrichment `runs/shared/run_p/dossiers/tt0514236.enrichment.md`
    JU (Juan Cuesta; lay; fields: nature_practice)
    EM (Emilio; lay; fields: nature_practice)
    CO (the pest-control consultant; lay; fields: nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), nature_practice (central)
- tt0595616 — Growing Pains — dossier `runs/shared/run_p/dossiers/tt0595616.md`; enrichment `runs/shared/run_p/dossiers/tt0595616.enrichment.md`
    TE (Dr Terence Morton; scientist; fields: medical_research, nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical_research (central), psychological (mention), veterinary (mention), nature_study (mention), nature_practice (relevant)
- tt0709402 — Peregrine — dossier `runs/shared/run_p/dossiers/tt0709402.md`; enrichment `runs/shared/run_p/dossiers/tt0709402.enrichment.md`
    PA (Paul Forrester, the alien; lay; fields: veterinary, nature_practice)
    CA (Casey Flynn; clinician; fields: veterinary)
    BR (Brian Willis; authority; fields: nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: veterinary (relevant), nature_study (mention), nature_practice (central)
- tt0801208 — Evilseed — dossier `runs/shared/run_p/dossiers/tt0801208.md`; enrichment `runs/shared/run_p/dossiers/tt0801208.enrichment.md`
    HE (He-Man; lay; fields: nature_practice)
    SO (the Sorceress; lay; fields: nature_practice)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: nature_study (mention), nature_practice (relevant)
- tt0847830 — Grow Your Own — dossier `runs/shared/run_p/dossiers/tt0847830.md`; enrichment `runs/shared/run_p/dossiers/tt0847830.enrichment.md`
    TH (the woman who prescribes the allotment; clinician; fields: psychological)
    AL (Dr Ali Masilou; clinician; fields: medical)
    - fields: medical (relevant), psychological (relevant), nature_practice (mention)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b12-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b12-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
