You are practitioner coder practitioners-b31-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_l/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt3148266 — 12 Monkeys — dossier `runs/shared/run_l/dossiers/tt3148266.md`; enrichment `runs/shared/run_l/dossiers/tt3148266.enrichment.md`
    JC (James Cole; operative; fields: genetic; units: The virus, Ep 1.12 "Paradox")
    CR (Cassandra "Cassie" Railly; clinician, scientist; fields: genetic, medical, medical_research, psychiatric; units: The virus, Olivia and the Messengers, The search for a cure, Jones's serum and test subjects, Jennifer and the asylums, What made the Witness, Ep 1.3 "Cassandra Complex", Ep 1.12 "Paradox", Ep 2.1 "Year of the Monkey", Ep 2.8 "Lullaby", Ep 3.9 "Thief", Ep 4.1 "The End", Ep 4.5 "After")
    KJ (Katarina Jones; scientist, authority; fields: genetic, medical, medical_research; units: The virus, Olivia and the Messengers, The search for a cure, Jones's serum and test subjects, What made the Witness, Ep 1.12 "Paradox", Ep 2.1 "Year of the Monkey", Ep 2.8 "Lullaby", Ep 4.1 "The End")
    JG (Jennifer Goines; lay; fields: genetic; units: The virus)
    LG (Leland Goines; authority; fields: genetic; units: The virus)
    OP (Oliver Peters; scientist; fields: genetic, medical_research; units: The virus, The search for a cure)
    KI (Dr. Albert Kirschner; scientist; fields: genetic; units: Olivia and the Messengers)
    FO (Colonel Foster; authority; fields: medical_research; units: The search for a cure)
    EL (Elena; scientist; fields: medical_research; units: The search for a cure)
    KA (Benjamin Kalman; scientist, clinician; fields: medical; units: The virus, Ep 2.1 "Year of the Monkey")
    MG (Magdalena; operative; fields: genetic; units: What made the Witness)
    CE (Cassandra Railly the elder; clinician; fields: psychological; units: What made the Witness)
    JU (Jules Weitzman; clinician, authority; fields: medical; units: Ep 1.3 "Cassandra Complex")
    HE (Henri Toussaint; clinician, scientist; fields: medical; units: Ep 1.3 "Cassandra Complex")
    EZ (Eliza; clinician; fields: medical; units: Ep 3.9 "Thief")
    - fields: Olivia and the Messengers: genetic (central), reproductive (mention); The virus: genetic (central); The search for a cure: genetic (mention), medical_research (central); Jones's serum and test subjects: genetic (mention), medical_research (relevant); Jennifer and the asylums: psychiatric (central); What made the Witness: genetic (relevant), psychological (relevant); Ep 1.3 "Cassandra Complex": genetic (mention), medical (central); Ep 1.12 "Paradox": genetic (relevant), medical (central); Ep 2.1 "Year of the Monkey": medical (relevant); Ep 2.8 "Lullaby": medical (relevant); Ep 3.9 "Thief": medical (relevant); Ep 4.1 "The End": medical (relevant); Ep 4.5 "After": medical (relevant)
    - settled storylines (units): The virus (arc: tt4135892, tt4135886, tt4135904, tt4135960, tt4136010, tt4146402, tt4188922, tt4189068, tt4520928, tt4700858, tt5248858, tt7067018, tt8400858); Olivia and the Messengers (arc: tt4189068, tt4520928, tt4866400, tt4866402, tt4866406, tt5248862, tt5248880, tt6165682, tt6659954, tt7067018, tt7013660, tt8400858); The search for a cure (arc: tt4131526, tt4129690, tt5248858); Jones's serum and test subjects (arc: tt4135892, tt4135960, tt4146402, tt5210560, tt7013660); Jennifer and the asylums (arc: tt4135892, tt4135886, tt4188922, tt4866402, tt4866406, tt5248858); What made the Witness (arc: tt5964102, tt6165742); Ep 1.3 "Cassandra Complex" (episode: tt4135904); Ep 1.12 "Paradox" (episode: tt4189062); Ep 2.1 "Year of the Monkey" (episode: tt4520928); Ep 2.8 "Lullaby" (episode: tt5248854); Ep 3.9 "Thief" (episode: tt6165756); Ep 4.1 "The End" (episode: tt6659954); Ep 4.5 "After" (episode: tt7178256)

**Write**, in `runs/shared/run_l/practitioners/practitioners-b31-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_l/practitioners/practitioners-b31-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
