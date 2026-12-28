You are practitioner coder practitioners-b25-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt1258189 — Survivors — dossier `runs/shared/run_l/dossiers/tt1258189.md`; enrichment `runs/shared/run_l/dossiers/tt1258189.enrichment.md`
    WHI (Dr James Whitaker; scientist, authority; fields: genetic, medical_research; units: The laboratory)
    FIO (Fiona Douglas; scientist; fields: genetic, medical_research; units: The laboratory)
    SAM (Sami; scientist; fields: medical_research; units: The laboratory)
    SUS (the suspended scientist; scientist; fields: medical_research; units: The laboratory)
    VOL (the head of the team who tests the vaccine on himself; scientist, authority; fields: genetic, medical_research; units: The laboratory)
    LAN (Mr Landry; authority; fields: genetic, medical_research; units: The laboratory)
    ANY (Dr Anya Raczynski; clinician; fields: genetic, medical, medical_research; units: The laboratory, Anya the doctor, Ep 1.1 "Episode 1": the epidemic, Ep 2.5 "Episode 5": Sarah's quarantine)
    WIL (Samantha Willis; authority; fields: medical; units: Ep 1.1 "Episode 1": the epidemic)
    - fields: The laboratory: genetic (relevant), medical_research (central); Anya the doctor: medical (central), psychiatric (mention); Ep 1.1 "Episode 1": the epidemic: medical (relevant); Bob's broken leg: medical (relevant); Ep 1.3 "Episode 3": Kate's family in isolation: medical (central); Ep 2.5 "Episode 5": Sarah's quarantine: medical (central)
    - settled storylines (units): The laboratory (arc: tt1319024, tt1326101, tt1326102, tt1326104, tt1310628, tt1581226, tt1581227, tt1581230, tt1581231); Anya the doctor (arc: tt1319024, tt1326101, tt1326104, tt1310628, tt1581226, tt1581229, tt1581231); Ep 1.1 "Episode 1": the epidemic (episode: tt1319024); Bob's broken leg (arc: tt1326101, tt1310628); Ep 1.3 "Episode 3": Kate's family in isolation (episode: tt1326102); Ep 2.5 "Episode 5": Sarah's quarantine (episode: tt1581230)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b25-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b25-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
