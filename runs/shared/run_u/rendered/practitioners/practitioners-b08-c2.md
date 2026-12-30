You are practitioner coder practitioners-b08-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0508907 — The Red Room — dossier `runs/shared/run_u/dossiers/tt0508907.md`; enrichment `runs/shared/run_u/dossiers/tt0508907.enrichment.md`
    PE (Professor Pettit; clinician, scientist; fields: psychological)
    BY (Dr. Marcus Byer; scientist; fields: psychological)
    AM (Amanda Russle; clinician; fields: psychological)
    WR (Dr. Marcie Wright; clinician; fields: psychological)
    CA (Cathy Frankel; scientist; fields: none)
    DL (the man with a dark lens; authority; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical_research (mention), psychological (central)
- tt0519606 — Nothing to Fear — dossier `runs/shared/run_u/dossiers/tt0519606.md`; enrichment `runs/shared/run_u/dossiers/tt0519606.enrichment.md`
    CR (Jonathan Crane, the Scarecrow; clinician, scientist; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychological (central)
- tt0708498 — Afterimage — dossier `runs/shared/run_u/dossiers/tt0708498.md`; enrichment `runs/shared/run_u/dossiers/tt0708498.enrichment.md`
    EZ (Ezri Dax; clinician; fields: psychological)
    SS (Benjamin Sisko; authority; fields: psychological)
    BA (Dr. Julian Bashir; clinician; fields: none)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychological (central)
- tt0710300 — Welcome to Bernie's — dossier `runs/shared/run_u/dossiers/tt0710300.md`; enrichment `runs/shared/run_u/dossiers/tt0710300.enrichment.md`
    PO (Dr. Leland Powell; clinician; fields: psychological)
    RE (Regina; authority; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychological (central)
- tt0747852 — There's No Business Like Shoe Business — dossier `runs/shared/run_u/dossiers/tt0747852.md`; enrichment `runs/shared/run_u/dossiers/tt0747852.enrichment.md`
    MO (Mona Robinson; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychological (central)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b08-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b08-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
