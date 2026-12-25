You are practitioner coder practitioners-b25-c2 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). For each work below you describe how the work presents each person who does genetic work, following your sheet exactly. Judge from the evidence, as carefully as you can, and never go beyond it.

**Read, and read only:**
1. `docs/agent_docs/sheets/practitioners/practitioners.md` (your sheet: read it in full first);
2. `docs/agent_docs/sheets/practitioners/practitioners_format.md` (your output);
3. for each work, the files listed with it: its enrichment file (start with "How each person doing genetic or scientific work is presented"), its dossier, and for a series the episode dossiers the enrichment's table "The genetic stories" lists, in `works/dossiers/episodes/<id>.md` (read them for each storyline: the series files summarise). A series' settled storylines, listed with it below, are the units of its people.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder. Do not search the web or download anything.

**Your works (1), each with the people to code (id, name, expertise, units):**
- tt0458290 — Star Wars: The Clone Wars — dossier `works/dossiers/tt0458290.md`; enrichment `works/dossiers/tt0458290.enrichment.md`
    VD (Dr Nuvo Vindi; scientist, clinician; units: Blue Shadow Virus)
    NS (Nala Se; scientist, clinician; units: Ep S2E10 "The Deserter", Inhibitor chip and Order 66)
    LS (Lama Su; authority; units: Kamino, Inhibitor chip and Order 66)
    SD (Sifo-Dyas; operative; units: Ep S2E10 "The Deserter", Inhibitor chip and Order 66)
    DK (Count Dooku (Tyranus); authority; units: Ep S2E10 "The Deserter", Inhibitor chip and Order 66)
    PL (Chancellor Palpatine (Darth Sidious); authority; units: Buying clones, Zillo Beast, Inhibitor chip and Order 66)
    HB (Halle Burtoni; authority; units: Buying clones)
    SB (Dr Sionver Boll; scientist; units: Zillo Beast)
    AZ (AZI-3; clinician; units: Inhibitor chip and Order 66)
    - settled storylines (units): Blue Shadow Virus (arc: tt1371607, tt1380663); Ep S2E10 "The Deserter" (episode: tt1558186); Buying clones (arc: tt1707611, tt1558191); Zillo Beast (arc: tt1626033, tt1626034); Kamino (arc: tt1707609, tt1707620); Ep S4E10 "Carnage of Krell" (episode: tt2098413); Ep S5E12 "Missing in Action" (episode: tt2509308); Inhibitor chip and Order 66 (arc: tt3473218, tt3473222, tt3473226, tt3473230, tt3473256, tt9313968, tt9313978); Bad Batch (arc: tt4655360, tt4655358)

**Write**, in `runs/codification/batch6/main/practitioners/practitioners-b25-c2/` only:
- one `<imdb_id>.practitioners.json` per work, exactly in the format of `practitioners_format.md` (every person on the list, and `"records": []` for a work whose list is empty; every trait; an evidence line for each value other than `not_shown` or `not_applicable`; no null); check that each file parses;
- `feedback.md`: traits whose definition was unclear or overlapped another, with the works; minutes per work.

Helper files only in `runs/codification/batch6/main/practitioners/practitioners-b25-c2/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: works and people coded, the share of traits you left `not_shown`, and the three hardest calls.
