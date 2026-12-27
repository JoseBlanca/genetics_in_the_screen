You are practitioner coder practitioners-b10-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_i/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0706806 — Raven's Revenge — dossier `runs/shared/run_i/dossiers/tt0706806.md`; enrichment `runs/shared/run_i/dossiers/tt0706806.enrichment.md`
    BI (Bird; scientist; fields: genetic, medical)
    CO (Corbin; authority; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant), medical_research (mention)
- tt0742251 — Cradle of the Deep — dossier `runs/shared/run_i/dossiers/tt0742251.md`; enrichment `runs/shared/run_i/dossiers/tt0742251.enrichment.md`
    JA (Dr. Wesley Janus; scientist; fields: medical_research)
    BE (Dr. Andrew Benton; scientist; fields: medical_research)
    NE (Admiral Harriman Nelson; authority, scientist; fields: medical_research)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), medical_research (central)
- tt0762085 — Coons! Night of the Bandits of the Night — dossier `runs/shared/run_i/dossiers/tt0762085.md`; enrichment `runs/shared/run_i/dossiers/tt0762085.enrichment.md`
    BL (Dr. Billington; clinician, scientist; fields: none)
    CC (Chester D. Charlesworth; scientist; fields: none)
    - fields: genetic (mention), medical (mention), medical_research (mention)
- tt0816711 — World War Z — dossier `runs/shared/run_i/dossiers/tt0816711.md`; enrichment `runs/shared/run_i/dossiers/tt0816711.enrichment.md`
    GL (Gerry Lane; investigator; fields: medical_research)
    FA (Dr. Andrew Fassbach; scientist; fields: medical_research)
    TH (Thierry Umutoni; authority; fields: medical_research)
    DS (Dr. Spellman; scientist; fields: medical_research)
    - fields: genetic (relevant), medical (relevant), medical_research (central)
- tt0818418 — The Thin White Line — dossier `runs/shared/run_i/dossiers/tt0818418.md`; enrichment `runs/shared/run_i/dossiers/tt0818418.enrichment.md`
    AN (Dr. Bernard Anderson; clinician, scientist; fields: medical_research, psychiatric)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: medical (mention), medical_research (central), psychiatric (relevant)

**Write**, in `runs/shared/run_i/practitioners/practitioners-b10-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_i/practitioners/practitioners-b10-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
