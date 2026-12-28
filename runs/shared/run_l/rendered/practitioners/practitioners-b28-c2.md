You are practitioner coder practitioners-b28-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt1697793 — Outcasts — dossier `runs/shared/run_l/dossiers/tt1697793.md`; enrichment `runs/shared/run_l/dossiers/tt1697793.enrichment.md`
    TA (President Richard Tate; scientist, authority; fields: genetic, medical_research, nature_study; units: The ACs, The host force)
    ST (Dr Stella Isen; scientist, investigator, authority; fields: genetic, medical, medical_research, nature_study; units: The ACs, The host force, Ep 6 "Marie's childbirth")
    - fields: The ACs: genetic (central), medical (relevant), medical_research (relevant), mind_not_stated (mention); The host force: genetic (central), medical (relevant), medical_research (relevant), nature_study (relevant); Ep 6 "Marie's childbirth": medical (central)
    - settled storylines (units): The ACs (arc: tt1710089, tt1712428, tt1712429, tt1712430, tt1712431, tt1712432, tt1712433, tt1712434); The host force (arc: tt1712430, tt1712431, tt1712432, tt1712433, tt1712434); Ep 6 "Marie's childbirth" (episode: tt1712432)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b28-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b28-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
