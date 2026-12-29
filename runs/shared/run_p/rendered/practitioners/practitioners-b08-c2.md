You are practitioner coder practitioners-b08-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals, the study of nature and the knowledge of nature applied (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_p/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (5), each with the people to code (id, name, expertise, fields, units):**
- tt0128239 — Grey Owl — dossier `runs/shared/run_p/dossiers/tt0128239.md`; enrichment `runs/shared/run_p/dossiers/tt0128239.enrichment.md`
    AR (Archie Belaney / Grey Owl; lay; fields: nature_study, nature_practice)
    PO (Anahareo (Pony); lay; fields: nature_practice)
    - fields: nature_study (relevant), nature_practice (central)
- tt0140067 — The Gardener — dossier `runs/shared/run_p/dossiers/tt0140067.md`; enrichment `runs/shared/run_p/dossiers/tt0140067.enrichment.md`
    BE (Ben Carter, the gardener; scientist; fields: nature_practice)
    KE (Detective Kelly; investigator; fields: genetic)
    DL (Del; scientist; fields: genetic)
    - fields: genetic (relevant; identification: yes), nature_study (mention), nature_practice (central)
- tt0158221 — Silver Wolf — dossier `runs/shared/run_p/dossiers/tt0158221.md`; enrichment `runs/shared/run_p/dossiers/tt0158221.enrichment.md`
    JE (Jesse McLean; lay; fields: nature_practice)
    RO (Roy McLean; authority; fields: veterinary, nature_practice)
    LU (Lucy Rockwell; lay; fields: nature_practice)
    - fields: veterinary (relevant), nature_study (mention), nature_practice (central)
- tt0167203 — I Dreamed of Africa — dossier `runs/shared/run_p/dossiers/tt0167203.md`; enrichment `runs/shared/run_p/dossiers/tt0167203.enrichment.md`
    KU (Kuki Gallmann; lay; fields: nature_practice)
    PA (Paolo Gallmann; lay; fields: nature_practice)
    EM (Emanuele; lay; fields: nature_study)
    DF (Declan Fielding; lay; fields: nature_practice)
    - fields: medical (mention), veterinary (mention), nature_study (relevant), nature_practice (relevant)
- tt0191653 — Wild Grizzly — dossier `runs/shared/run_p/dossiers/tt0191653.md`; enrichment `runs/shared/run_p/dossiers/tt0191653.enrichment.md`
    JO (Josh Harding; lay; fields: veterinary, nature_practice)
    FR (Ranger Frank Bradford; authority; fields: veterinary, nature_practice)
    JB (Jack Buck; authority; fields: veterinary, nature_practice)
    TE (Terri Bradford; lay; fields: nature_practice)
    - fields: veterinary (relevant), nature_study (mention), nature_practice (central)

**Write**, in `runs/shared/run_p/practitioners/practitioners-b08-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_p/practitioners/practitioners-b08-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
