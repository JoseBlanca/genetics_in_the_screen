You are tags adjudicator tagadj-b06 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt1376282 — Unloved — dossier `works/dossiers/tt1376282.md`; enrichment `works/dossiers/tt1376282.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b11-c1/tt1376282.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b06-c1/tt1376282.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 3 PN discover{molecular_test; behaviour} → JO,KG | identify,prove; action 4 BM reveal{molecular_test; behaviour} → JU,JO,KG | prove)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 12 JO confine{none; behaviour} → JO | not_stated (by_heredity))
- tt14202642 — Breakfast and Dinner — dossier `works/dossiers/tt14202642.md`; enrichment `works/dossiers/tt14202642.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b12-c1/tt14202642.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b06-c1/tt14202642.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `predictive_testing`: tagger no, rule yes (basis: action 1 HA+AY+DR create{assisted_reproduction,selection; kinship} → TA,AY,KE,HA | reproduce,bond (selection))
    - `genetic_discrimination`: tagger no, rule yes (basis: action 4 TA reject{none; kinship} → HA,AY | evade (by_heredity); social_axis: sex_gender)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal)
- tt1471520 — The Chinese Wall — dossier `works/dossiers/tt1471520.md`; enrichment `works/dossiers/tt1471520.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b11-c1/tt1471520.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b06-c1/tt1471520.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 7 not_stated discover{molecular_test; identity} → CL,OR,KG | prove; action 8 HU+BF reveal{molecular_test; identity} → JU,KG | prove; action 10 KI+TE discover{molecular_test; identity} → EX,KS | prove; action 11 KI reveal{molecular_test; origin,identity} → BF,HA,KS | acquire,prove)
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal)
- tt14906826 — Dogs in Space — dossier `works/dossiers/tt14906826.md`; enrichment `works/dossiers/tt14906826.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b32-c1/tt14906826.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b24-c1/tt14906826.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt15058024 — The Rise of the Beast — dossier `works/dossiers/tt15058024.md`; enrichment `works/dossiers/tt15058024.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b16-c1/tt15058024.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b08-c1/tt15058024.tags.json`
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 KF+DI modify{engineering; ability,behaviour} → KI,PR | weapon,enhance: subject PR, consent no_one)
- tt1543920 — Turtles Forever — dossier `works/dossiers/tt1543920.md`; enrichment `works/dossiers/tt1543920.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b11-c1/tt1543920.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b06-c1/tt1543920.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 6 CH discover{molecular_test; ancestry} → TA,TB,KD | know,weapon)
- tt15478076 — Inherited — dossier `works/dossiers/tt15478076.md`; enrichment `works/dossiers/tt15478076.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b16-c1/tt15478076.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b08-c1/tt15478076.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 8 LN argue{not_applicable; none} → PE,GA | shape_heredity,heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 SB use{engineering; disease} → PT | know,heal: subject PT, consent not_stated; action 3 SB modify{engineering; disease} → PT | heal: subject PT, consent not_stated; action 11 SB modify{engineering; disease} → SZ | heal: subject SZ, consent proxy, harmed)
- tt1591493 — No Ordinary Family — dossier `works/dossiers/tt1591493.md`; enrichment `works/dossiers/tt1591493.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b26-c1/tt1591493.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b18-c1/tt1591493.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 KI modify{mutagenesis; disease,ability} → KI | heal; action 2 KI modify{mutagenesis; disease,ability} → JO | heal; action 6 KI modify{mutagenesis; ability,disease} → RE,PA,SE,PR | enhance,know; action 34 ST care{mutagenesis; disease} → HO | heal; action 35 CR modify{mutagenesis; disease,ability,behaviour} → RO | heal; action 39 ST modify{mutagenesis; disease,ability,appearance} → WI | heal,evade; action 44 JM modify{mutagenesis; ability,disease} → ST | heal)
    - `predictive_testing`: tagger no, rule yes (basis: action 9 ST+KA discover{molecular_test; ability} → JM,ST,DA,TR,KO | know,protect; action 11 ST discover{molecular_test; intelligence} → JJ,KS | know; action 16 KA+ST discover{molecular_test,inference; ability} → JM,TR,KO | know,heal; action 42 ST+JM discover{molecular_test; ability} → SU,KO | identify; action 48 VI discover{molecular_test; ability} → BA,KA,KB | know)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
    - `animal_experimentation`: tagger no, rule yes (basis: action 20 ST modify{mutagenesis; ability} → RT | know: subject RT, consent no_one)
- tt1596029 — El Clon — dossier `works/dossiers/tt1596029.md`; enrichment `works/dossiers/tt1596029.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b27-c1/tt1596029.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b19-c1/tt1596029.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 21 JD rule{none; kinship} → DO,LE,DA | identify (by_heredity))
- tt1883002 — The Beginning of the End — dossier `works/dossiers/tt1883002.md`; enrichment `works/dossiers/tt1883002.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b11-c1/tt1883002.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b06-c1/tt1883002.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 4 DL+SL create{mutagenesis; disease} → VM,VF | weapon)
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 DL+SL use{biologic; disease} → LE | material,weapon)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch3/main/tags_adj/tagadj-b06/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch3/main/tags_adj/tagadj-b06/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
