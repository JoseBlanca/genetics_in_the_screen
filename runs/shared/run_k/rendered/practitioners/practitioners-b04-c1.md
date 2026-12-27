You are practitioner coder practitioners-b04-c1 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_k/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0081229 — Night of the Demon — dossier `runs/shared/run_k/dossiers/tt0081229.md`; enrichment `runs/shared/run_k/dossiers/tt0081229.enrichment.md`
    NU (Professor Bill Nugent; scientist; fields: nature_study)
    CA (Carla Thomas; lay; fields: nature_study)
    PX (Dr Paxton; clinician; fields: psychiatric)
    HR (Dr Harris; clinician; fields: none)
    - fields: genetic (mention), medical (mention), psychiatric (relevant), mind_not_stated (relevant), nature_study (central)
- tt0083001 — Roar — dossier `runs/shared/run_k/dossiers/tt0083001.md`; enrichment `runs/shared/run_k/dossiers/tt0083001.enrichment.md`
    HK (Hank; scientist; fields: nature_study)
    MV (Mativo; scientist; fields: none)
    - fields: medical (mention), veterinary (mention), nature_study (central)
- tt0090322 — The Wild Beasts — dossier `runs/shared/run_k/dossiers/tt0090322.md`; enrichment `runs/shared/run_k/dossiers/tt0090322.enrichment.md`
    BE (Dr. Rupert "Rip" Berner; clinician, scientist; fields: veterinary)
    MT (Matteos; scientist; fields: veterinary)
    - fields: medical (mention), veterinary (relevant), nature_study (relevant)
- tt0091415 — Link — dossier `runs/shared/run_k/dossiers/tt0091415.md`; enrichment `runs/shared/run_k/dossiers/tt0091415.enrichment.md`
    PH (Dr. Steven Phillip; scientist; fields: nature_study)
    JC (Jane Chase; scientist; fields: nature_study)
    - fields: reproductive (mention), medical (mention), veterinary (mention), nature_study (relevant)
- tt0095243 — Gorillas in the Mist — dossier `runs/shared/run_k/dossiers/tt0095243.md`; enrichment `runs/shared/run_k/dossiers/tt0095243.enrichment.md`
    FO (Dian Fossey; clinician; fields: veterinary, nature_study)
    LE (Dr. Louis Leakey; scientist; fields: nature_study)
    SE (Sembagare; lay; fields: nature_study)
    CB (Bob Campbell; lay; fields: nature_study)
    - fields: medical (mention), veterinary (relevant), nature_study (central)

**Write**, in `runs/shared/run_k/practitioners/practitioners-b04-c1/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_k/practitioners/practitioners-b04-c1/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
