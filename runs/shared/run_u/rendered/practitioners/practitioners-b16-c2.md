You are practitioner coder practitioners-b16-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt4659186 — Hollander's Woods — dossier `runs/shared/run_u/dossiers/tt4659186.md`; enrichment `runs/shared/run_u/dossiers/tt4659186.enrichment.md`
    HO (Dr. Van Holtzman; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (relevant)
- tt5467554 — Daphne — dossier `runs/shared/run_u/dossiers/tt5467554.md`; enrichment `runs/shared/run_u/dossiers/tt5467554.enrichment.md`
    AD (Adam; clinician; fields: psychological)
    - fields: medical (relevant), psychological (relevant)
- tt6060156 — Toc Toc — dossier `runs/shared/run_u/dossiers/tt6060156.md`; enrichment `runs/shared/run_u/dossiers/tt6060156.enrichment.md`
    PA (Doctor Palomero, who poses as the patient Federico; clinician; fields: psychological)
    TI (Tiffany, the hired receptionist; lay; fields: psychological)
    BL (Blanca; scientist; fields: none)
    - fields: genetic (mention), medical (mention), psychological (central)
- tt6659936 — Every Time I Die — dossier `runs/shared/run_u/dossiers/tt6659936.md`; enrichment `runs/shared/run_u/dossiers/tt6659936.enrichment.md`
    SA (Sam; lay; fields: none)
    PS (the child psychologist; clinician; fields: psychological)
    - fields: medical (mention), psychiatric (mention), psychological (relevant), mind_not_stated (mention)
- tt7339172 — The Missing Page — dossier `runs/shared/run_u/dossiers/tt7339172.md`; enrichment `runs/shared/run_u/dossiers/tt7339172.enrichment.md`
    PR (Kevin Porter; clinician; fields: psychological)
    BO (Principal Bolan; authority; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychiatric (mention), psychological (central)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b16-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b16-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
