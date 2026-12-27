You are practitioner coder practitioners-b18-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt3363766 — José Luis es descubierto — dossier `runs/shared/run_i/dossiers/tt3363766.md`; enrichment `runs/shared/run_i/dossiers/tt3363766.enrichment.md`
    GAL (Dr. Gallardo; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)
- tt3570210 — The Last Chance — dossier `runs/shared/run_i/dossiers/tt3570210.md`; enrichment `runs/shared/run_i/dossiers/tt3570210.enrichment.md`
    REI (Dr. Gene Reinold; scientist, clinician; fields: genetic, medical, medical_research)
    - fields: genetic (central), medical (relevant), medical_research (central)
- tt4058012 — 96 Souls — dossier `runs/shared/run_i/dossiers/tt4058012.md`; enrichment `runs/shared/run_i/dossiers/tt4058012.enrichment.md`
    JAC (Jack Sutree; scientist; fields: medical_research)
    RAM (Ram Tambel; scientist; fields: medical_research)
    MED (Medina; scientist, engineer; fields: medical_research)
    BLE (Dr William Bleu; authority, scientist; fields: medical_research)
    RED (Clayton Redfield; authority; fields: medical_research)
    VET (the veterinarian; clinician; fields: none)
    ERL (Dr Jim Erlandson; clinician; fields: none)
    - fields: genetic (mention), medical (mention), medical_research (central), psychiatric (relevant), veterinary (mention)
- tt4660534 — Episode #1.2 — dossier `runs/shared/run_i/dossiers/tt4660534.md`; enrichment `runs/shared/run_i/dossiers/tt4660534.enrichment.md`
    KEN (Kenshin (Shinta); lay; fields: medical)
    MEG (Takani Megumi; clinician; fields: medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (relevant)
- tt4704918 — Shark Island — dossier `runs/shared/run_i/dossiers/tt4704918.md`; enrichment `runs/shared/run_i/dossiers/tt4704918.enrichment.md`
    PAL (Dr Diane Palmer; scientist, authority; fields: genetic, medical_research)
    ROG (Roger; engineer; fields: genetic, medical_research)
    - fields: genetic (central), medical (mention), medical_research (central)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b18-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b18-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
