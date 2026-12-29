You are practitioner coder practitioners-b19-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_r/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt8237272 — Marionette — dossier `runs/shared/run_r/dossiers/tt8237272.md`; enrichment `runs/shared/run_r/dossiers/tt8237272.enrichment.md`
    MW (Dr. Marianne Winter; clinician; fields: psychiatric)
    MV (Dr. Albert McVittie; clinician; fields: psychiatric)
    MA (Dr. Mandelbaum; clinician, authority; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)
- tt8806104 — The Dead Center — dossier `runs/shared/run_r/dossiers/tt8806104.md`; enrichment `runs/shared/run_r/dossiers/tt8806104.enrichment.md`
    DF (Dr. Daniel Forrester; clinician; fields: psychiatric)
    SG (Dr. Sarah Grey; clinician, authority; fields: psychiatric)
    TV (Travis; clinician; fields: psychiatric)
    - fields: medical (mention), psychiatric (central)
- tt8907992 — The Girl on the Train — dossier `runs/shared/run_r/dossiers/tt8907992.md`; enrichment `runs/shared/run_r/dossiers/tt8907992.enrichment.md`
    HM (Dr. Hamid; clinician; fields: psychiatric)
    NU (Nusrat; clinician; fields: none)
    SH (Dr. Shekhar Kapoor; clinician; fields: none)
    - fields: genetic (mention), medical (mention), psychiatric (relevant), mind_not_stated (mention)
- tt9108686 — Fire Pink — dossier `runs/shared/run_r/dossiers/tt9108686.md`; enrichment `runs/shared/run_r/dossiers/tt9108686.enrichment.md`
    
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychiatric (relevant)
- tt9249086 — The Truth Will Set You Free (And Other Lies) — dossier `runs/shared/run_r/dossiers/tt9249086.md`; enrichment `runs/shared/run_r/dossiers/tt9249086.enrichment.md`
    FI (Dr. Fisher; clinician, authority; fields: psychiatric)
    SL (Dr. Luke Silva; clinician; fields: psychiatric)
    KO (Dr. Sophia Kowalska; clinician, scientist; fields: psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (mention), medical (mention), psychiatric (central)

**Write**, in `runs/shared/run_r/practitioners/practitioners-b19-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_r/practitioners/practitioners-b19-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
