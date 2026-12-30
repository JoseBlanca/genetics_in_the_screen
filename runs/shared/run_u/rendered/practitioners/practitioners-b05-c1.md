You are practitioner coder practitioners-b05-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_u/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0167404 — The Sixth Sense — dossier `runs/shared/run_u/dossiers/tt0167404.md`; enrichment `runs/shared/run_u/dossiers/tt0167404.enrichment.md`
    MC (Malcolm Crowe; clinician; fields: psychological)
    - fields: medical (mention), psychiatric (mention), psychological (central)
- tt0176666 — Dossier 51 — dossier `runs/shared/run_u/dossiers/tt0176666.md`; enrichment `runs/shared/run_u/dossiers/tt0176666.enrichment.md`
    
    - fields: psychological (central)
- tt0212275 — A Killer in Every Corner — dossier `runs/shared/run_u/dossiers/tt0212275.md`; enrichment `runs/shared/run_u/dossiers/tt0212275.enrichment.md`
    CA (Professor Marcus Carnaby; scientist, clinician; fields: psychological)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: psychiatric (mention), psychological (central)
- tt0219822 — Human Nature — dossier `runs/shared/run_u/dossiers/tt0219822.md`; enrichment `runs/shared/run_u/dossiers/tt0219822.enrichment.md`
    NB (Nathan Bronfman; scientist, clinician; fields: psychological)
    GA (Gabrielle; scientist; fields: psychological)
    WE (Wendell; clinician; fields: psychological)
    - fields: genetic (mention), medical (mention), psychiatric (mention), psychological (central)
- tt0233910 — Isola: Multiple Personality Girl — dossier `runs/shared/run_u/dossiers/tt0233910.md`; enrichment `runs/shared/run_u/dossiers/tt0233910.enrichment.md`
    YK (Yukari Kamo; clinician; fields: psychological)
    YT (Yayoi Takano, later Isola; scientist; fields: psychological)
    MB (Kazuhiko Manabe; scientist; fields: psychological)
    NO (Hiroko Nomura, the school counselor; clinician; fields: psychological)
    - fields: medical (mention), psychiatric (mention), psychological (central)

**Write**, in `runs/shared/run_u/practitioners/practitioners-b05-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_u/practitioners/practitioners-b05-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
