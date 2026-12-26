You are practitioner coder practitioners-b08-c2 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does the work of a field that drives the story, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `runs/shared/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `runs/shared/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with its section on how each person doing the work is presented), its dossier, and for a series the episode dossiers the enrichment's table of stories lists, in `runs/shared/run_b/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, fields, units):**
- tt7020164 — The Fatal Mission — dossier `runs/shared/run_b/dossiers/tt7020164.md`; enrichment `runs/shared/run_b/dossiers/tt7020164.enrichment.md`
    BI (Bian Chen; clinician, authority, operative; fields: medical; units: Germ warfare in Tengchong, An Zi's wounds, The American patient, Captain Liao's wound)
    SU (Su Zhuo Yan; clinician, operative; fields: medical; units: Germ warfare in Tengchong, An Zi's wounds, The American patient, Captain Liao's wound, The new weapon of the Kachin Hills)
    OX (Old Xiao; clinician, operative; fields: medical; units: Germ warfare in Tengchong, An Zi's wounds, The American patient)
    DQ (Da Qiao; clinician, operative; fields: none; units: Germ warfare in Tengchong)
    KA (Colonel Ichiro Kamio; authority, operative; fields: genetic, medical; units: Germ warfare in Tengchong, The American patient)
    ZH (Zhao Ban Kuo; operative; fields: medical; units: Captain Liao's wound)
    ME (the medic (Old Fool); clinician, operative; fields: medical; units: Germ warfare in Tengchong, Ep 7 "The brother's transfusion", The poisonous trees)
    LC (Captain Liao Yi Fang; operative, authority; fields: medical; units: The poisonous trees)
    MT (Doctor Matsudani; clinician; fields: medical; units: The American patient)
    LN (Doctor Lin; clinician; fields: medical; units: Captain Liao's wound)
    UE (Professor Ueno; scientist; fields: genetic; units: The new weapon of the Kachin Hills)
    MO (Major Mitsuyoshi Momogu; operative, authority; fields: genetic; units: The new weapon of the Kachin Hills)
    - fields: Germ warfare in Tengchong: genetic (central); An Zi's wounds: medical (relevant); Ep 7 "The brother's transfusion": medical (central); The poisonous trees: medical (central); The American patient: medical (relevant); Captain Liao's wound: medical (central); The new weapon of the Kachin Hills: genetic (relevant)
    - settled storylines (units): Germ warfare in Tengchong (arc: tt7171550, tt7171552, tt7171558, tt7171592, tt7171614); An Zi's wounds (arc: tt7171552, tt7171558); Ep 7 "The brother's transfusion" (episode: tt7171556); The poisonous trees (arc: tt7171560, tt7171564); The American patient (arc: tt7171568, tt7171570, tt7171574, tt7171588); Captain Liao's wound (arc: tt7171602, tt7171604, tt7171606); The new weapon of the Kachin Hills (arc: tt7171612, tt7171618, tt7171626, tt7171630)

**Write**, in `runs/shared/run_b/practitioners/practitioners-b08-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/shared/run_b/practitioners/practitioners-b08-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
