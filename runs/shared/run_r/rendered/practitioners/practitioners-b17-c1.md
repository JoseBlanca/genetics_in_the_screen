You are practitioner coder practitioners-b17-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt5017936 — Prodigy — dossier `runs/shared/run_r/dossiers/tt5017936.md`; enrichment `runs/shared/run_r/dossiers/tt5017936.enrichment.md`
    FO (Dr. James Fonda; clinician; fields: psychological)
    PR (Agent Olivia Price; authority, operative; fields: psychiatric, psychological)
    BI (Colonel Birch; authority, operative; fields: medical_research)
    KE (Dr. Keaton; clinician, scientist; fields: medical_research, psychiatric)
    WE (Dr. Werner; scientist; fields: medical_research)
    - fields: genetic (mention), medical_research (relevant), psychiatric (relevant), psychological (central)
- tt5169112 — The Scorpion and the Frog — dossier `runs/shared/run_r/dossiers/tt5169112.md`; enrichment `runs/shared/run_r/dossiers/tt5169112.enrichment.md`
    PR (Dr. Henry Price; clinician; fields: psychiatric)
    CO (Price's colleague at the clinic; clinician; fields: psychiatric)
    GA (Dr. Garrison; clinician; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), psychiatric (central)
- tt5580252 — The Mad Whale — dossier `runs/shared/run_r/dossiers/tt5580252.md`; enrichment `runs/shared/run_r/dossiers/tt5580252.enrichment.md`
    CA (Dr. Benjamin Calhoun; clinician, scientist; fields: medical_research, psychiatric)
    WI (Dr. Withers; clinician, authority; fields: psychiatric)
    PS (Miss Phoebe Stokes; clinician; fields: psychiatric)
    - fields: medical_research (relevant), psychiatric (central)
- tt5877196 — Eden — dossier `runs/shared/run_r/dossiers/tt5877196.md`; enrichment `runs/shared/run_r/dossiers/tt5877196.enrichment.md`
    JO (Dr. András Jónás; clinician; fields: psychological)
    - fields: medical (relevant), medical_research (relevant), psychological (central)
- tt5989336 — The Manor — dossier `runs/shared/run_r/dossiers/tt5989336.md`; enrichment `runs/shared/run_r/dossiers/tt5989336.enrichment.md`
    TR (Doctor Tryvniak; clinician; fields: psychiatric)
    - fields: psychiatric (relevant)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b17-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b17-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
