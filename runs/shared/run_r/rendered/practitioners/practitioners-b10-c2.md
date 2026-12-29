You are practitioner coder practitioners-b10-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0493451 — The Skeptic — dossier `runs/shared/run_r/dossiers/tt0493451.md`; enrichment `runs/shared/run_r/dossiers/tt0493451.enrichment.md`
    SH (Dr. Shepard; clinician; fields: psychiatric)
    CO (Dr. Warren Coven; scientist, authority; fields: psychological)
    - fields: medical (mention), medical_research (mention), psychiatric (relevant), psychological (relevant)
- tt0502809 — Voices Carry — dossier `runs/shared/run_r/dossiers/tt0502809.md`; enrichment `runs/shared/run_r/dossiers/tt0502809.enrichment.md`
    OS (Dr. Ostman; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (relevant)
- tt0513227 — De-Zanitized/The Monkey Song/Nighty-Night Toon — dossier `runs/shared/run_r/dossiers/tt0513227.md`; enrichment `runs/shared/run_r/dossiers/tt0513227.enrichment.md`
    SC (Dr. Otto Scratchansniff; clinician; fields: psychiatric)
    CH (the chairman of the board; authority; fields: psychiatric)
    LI (the listener to Scratchansniff's account; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychiatric (central)
- tt0608121 — Whipped Doggie — dossier `runs/shared/run_r/dossiers/tt0608121.md`; enrichment `runs/shared/run_r/dossiers/tt0608121.enrichment.md`
    HU (Dr. Craig "Huff" Huffstodt; clinician; fields: psychiatric)
    VM (the manager of the Venice home; clinician, authority; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), psychiatric (central)
- tt0661032 — Trouble in Mind — dossier `runs/shared/run_r/dossiers/tt0661032.md`; enrichment `runs/shared/run_r/dossiers/tt0661032.enrichment.md`
    BN (Mr Benson; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychiatric (central), veterinary (mention)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b10-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b10-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
