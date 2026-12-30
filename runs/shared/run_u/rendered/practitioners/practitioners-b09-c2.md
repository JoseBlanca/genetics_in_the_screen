You are practitioner coder practitioners-b09-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0870984 — Antichrist — dossier `runs/shared/run_u/dossiers/tt0870984.md`; enrichment `runs/shared/run_u/dossiers/tt0870984.enrichment.md`
    HE (He (the husband); clinician; fields: psychological)
    WA (Dr. Wayne; clinician; fields: none)
    - fields: psychiatric (mention), psychological (central)
- tt0882755 — One, Two, Many — dossier `runs/shared/run_u/dossiers/tt0882755.md`; enrichment `runs/shared/run_u/dossiers/tt0882755.enrichment.md`
    DE (Derek; clinician; fields: psychological)
    - fields: psychological (relevant)
- tt0909294 — Backfire — dossier `runs/shared/run_u/dossiers/tt0909294.md`; enrichment `runs/shared/run_u/dossiers/tt0909294.enrichment.md`
    ME (Meredith Golden; clinician; fields: psychological)
    BR (Bruce Golden; clinician, authority; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychiatric (mention), psychological (central)
- tt0910555 — Generic Thriller — dossier `runs/shared/run_u/dossiers/tt0910555.md`; enrichment `runs/shared/run_u/dossiers/tt0910555.enrichment.md`
    FR (Sigmund Freud (a character in the play); clinician; fields: psychological)
    - fields: genetic (mention), psychological (relevant)
- tt0919672 — Jarlens død — dossier `runs/shared/run_u/dossiers/tt0919672.md`; enrichment `runs/shared/run_u/dossiers/tt0919672.enrichment.md`
    MR (Marie; clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychological (relevant)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b09-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b09-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
