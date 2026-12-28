You are practitioner coder practitioners-b11-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt2458948 — Evangelion: 3.0+1.0 Thrice Upon a Time — dossier `runs/shared/run_l/dossiers/tt2458948.md`; enrichment `runs/shared/run_l/dossiers/tt2458948.enrichment.md`
    GE (Gendo Ikari; authority; fields: genetic)
    RI (Ritsuko Akagi; scientist, engineer; fields: none)
    - fields: genetic (relevant), medical (mention)
- tt2674976 — Dan Vs. "Dan Vs. Vegetables" — dossier `runs/shared/run_l/dossiers/tt2674976.md`; enrichment `runs/shared/run_l/dossiers/tt2674976.enrichment.md`
    DA (Dan; lay; fields: genetic)
    EL (Elise Pearson; scientist, operative; fields: genetic)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (relevant)
- tt27172918 — HIP: High Intellectual Potential "18 Carats" — dossier `runs/shared/run_l/dossiers/tt27172918.md`; enrichment `runs/shared/run_l/dossiers/tt27172918.enrichment.md`
    EM (Émilie Fontaine; scientist, clinician; fields: genetic, medical)
    AR (Ariane Hellman; authority; fields: genetic, medical)
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - fields: genetic (central), medical (relevant)
- tt2788526 — Transformers Prime Beast Hunters: Predacons Rising — dossier `runs/shared/run_l/dossiers/tt2788526.md`; enrichment `runs/shared/run_l/dossiers/tt2788526.enrichment.md`
    SW (Shockwave; scientist; fields: genetic)
    SS (Starscream; operative, authority; fields: genetic)
    RT (Ratchet; clinician; fields: none)
    - fields: genetic (relevant), medical (mention)
- tt2976472 — Partners: The Movie III — dossier `runs/shared/run_l/dossiers/tt2976472.md`; enrichment `runs/shared/run_l/dossiers/tt2976472.enrichment.md`
    KM (Tsukasa Kamuro; authority, operative; fields: genetic)
    - fields: genetic (central)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b11-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b11-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
