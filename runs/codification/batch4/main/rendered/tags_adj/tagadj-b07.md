You are tags adjudicator tagadj-b07 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt2200779 — Lockdown — dossier `works/dossiers/tt2200779.md`; enrichment `works/dossiers/tt2200779.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b12-c1/tt2200779.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b06-c1/tt2200779.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `dna_identification`: tagger no, rule yes (basis: action 7 FO reveal{molecular_test; ancestry,whole_genome} → OL,KV | inform)
- tt22325992 — Jessie's Story — dossier `works/dossiers/tt22325992.md`; enrichment `works/dossiers/tt22325992.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b16-c1/tt22325992.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b08-c1/tt22325992.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether the unknown genetic father makes Jessie who she is')
    - `predictive_testing`: tagger no, rule yes (basis: action 4 OP discover{molecular_test; disease} → JE,KM | identify; action 5 OP reveal{molecular_test; disease} → JE,KA,KM | inform,protect)
    - `donor_conception`: tagger yes, rule no (basis: no assisted reproduction with a third-party donor)
- tt24786094 — Cade: The Tortured Crossing — dossier `works/dossiers/tt24786094.md`; enrichment `works/dossiers/tt24786094.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b17-c1/tt24786094.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b09-c1/tt24786094.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 6 CE modify{engineering; disease} → CE | heal)
- tt2660734 — The Tomorrow People — dossier `works/dossiers/tt2660734.md`; enrichment `works/dossiers/tt2660734.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b26-c1/tt2660734.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b18-c1/tt2660734.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is John what the Annex alteration made him, or his own man?')
    - `predictive_testing`: tagger no, rule yes (basis: action 30 IR+JE discover{molecular_test; ability} → JY,KG | protect,know)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt26756685 — Revice Forward: Kamen Rider Live & Evil & Demons — dossier `works/dossiers/tt26756685.md`; enrichment `works/dossiers/tt26756685.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b17-c1/tt26756685.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b09-c1/tt26756685.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'do clones think as they were made, or for themselves?')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 8 MU+AL confine{none; ability} → RU,CH,HI | acquire (by_heredity); context social_axis minority_allegory)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt3257582 — Pokémon the Movie: Genesect and the Legend Awakened — dossier `works/dossiers/tt3257582.md`; enrichment `works/dossiers/tt3257582.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b13-c1/tt3257582.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b07-c1/tt3257582.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether beings made by people are fixed by that origin as enemies with no place in the world')
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt3260022 — Sapphire Blue — dossier `works/dossiers/tt3260022.md`; enrichment `works/dossiers/tt3260022.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b13-c1/tt3260022.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b07-c1/tt3260022.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt3410834 — The Divergent Series: Allegiant — dossier `works/dossiers/tt3410834.md`; enrichment `works/dossiers/tt3410834.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b14-c1/tt3410834.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b07-c1/tt3410834.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 1 SC modify{engineering; behaviour,intelligence} → HU | enhance)
    - `evolution`: tagger no, rule yes (basis: action 2 BU use{natural_reproduction,evolution; whole_genome,behaviour} → CH | shape_heredity,know; action 4 BU+NM use{natural_reproduction,evolution; whole_genome} → NM | shape_heredity; action 18 TR+CA halt{natural_reproduction,evolution; whole_genome,behaviour} → PX,CH,TR,CA,FO,BU | protect)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime clandestine; access imposed)
- tt3543918 — The Second Coming of Christ — dossier `works/dossiers/tt3543918.md`; enrichment `works/dossiers/tt3543918.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b14-c1/tt3543918.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b07-c1/tt3543918.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 BE modify{natural_reproduction; disease} → PL,HU | not_applicable; action 7 LS discover{molecular_test; disease} → AL,KA | identify; action 8 LS reveal{molecular_test; disease} → CE,KA | inform; participant AL genetic_status disease_variant)
    - `predictive_testing`: tagger no, rule yes (basis: action 7 LS discover{molecular_test; disease} → AL,KA | identify; action 8 LS reveal{molecular_test; disease} → CE,KA | inform)
- tt3843168 — Z Nation — dossier `works/dossiers/tt3843168.md`; enrichment `works/dossiers/tt3843168.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b27-c1/tt3843168.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b19-c1/tt3843168.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'will Lucy's descent make her saviour or ruin?')
    - `hereditary_disease`: tagger no, rule yes (basis: action 26 KU use{molecular_test,engineering; disease,whole_genome} → MU | acquire,know; action 39 HT reveal{engineering; origin,disease} → KL,TM | inform; action 68 MN confine{none; disease,ability} → LU,KE | acquire; action 84 ZN confine{none; disease} → LU,AD | acquire; action 101 SM discover{molecular_test; disease} → KB,MU | know,heal)
    - `predictive_testing`: tagger no, rule yes (basis: action 26 KU use{molecular_test,engineering; disease,whole_genome} → MU | acquire,know; action 101 SM discover{molecular_test; disease} → KB,MU | know,heal)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 68 MN confine{none; disease,ability} → LU,KE | acquire (by_heredity); action 84 ZN confine{none; disease} → LU,AD | acquire (by_heredity); context social_axis minority_allegory)
    - `gene_therapy`: tagger no, rule yes (basis: action 15 CL modify{biologic; disease} → CL,CB | heal; action 17 ME modify{biologic,contagion; disease,ability,appearance} → MU | know,heal; action 74 SM+WA+MU care{biologic,contagion; disease} → TK | heal; action 110 RD care{biologic; disease} → SM | heal)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch4/main/tags_adj/tagadj-b07/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch4/main/tags_adj/tagadj-b07/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
