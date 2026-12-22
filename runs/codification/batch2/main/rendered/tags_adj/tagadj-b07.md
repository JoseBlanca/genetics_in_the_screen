You are tags adjudicator tagadj-b07 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt3062096 — Inferno — dossier `works/dossiers/tt3062096.md`; enrichment `works/dossiers/tt3062096.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b12-c1/tt3062096.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b07-c1/tt3062096.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 3 ZO create{engineering; not_stated} → VI | weapon,protect)
- tt3695904 — Lewis "The Lions of Nemea: Part 1" — dossier `works/dossiers/tt3695904.md`; enrichment `works/dossiers/tt3695904.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b12-c1/tt3695904.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b07-c1/tt3695904.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'who is Tabitha's father: by blood or by raising')
    - `dystopia`: tagger no, rule yes (basis: time contemporary; regime normalised, access unequal)
- tt3896198 — Guardians of the Galaxy Vol. 2 — dossier `works/dossiers/tt3896198.md`; enrichment `works/dossiers/tt3896198.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b12-c1/tt3896198.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b07-c1/tt3896198.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 4 EG+ME transmit{natural_reproduction; ability,ancestry} → PQ | shape_heredity)
    - `human_enhancement`: tagger no, rule yes (basis: action 12 EG raise{upbringing; ability} → PQ | enhance,acquire)
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person)
- tt3974320 — Origin — dossier `works/dossiers/tt3974320.md`; enrichment `works/dossiers/tt3974320.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b12-c1/tt3974320.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b07-c1/tt3974320.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 JU+RE+ER modify{engineering; disease,ability} → ER | heal)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
    - `human_experimentation`: tagger no, rule yes (basis: action 5 JU+RE+ER modify{engineering; disease,ability} → ER | heal: subject ER, consent agreed, harmed; action 6 RE modify{engineering; not_stated} → RE | not_stated: subject RE, consent agreed, harmed)
- tt5258074 — Crossbreed — dossier `works/dossiers/tt5258074.md`; enrichment `works/dossiers/tt5258074.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b13-c1/tt5258074.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b07-c1/tt5258074.tags.json`
    - `cloning`: tagger no, rule yes (basis: action 1 OM create{cloning; whole_genome} → HN | food)
    - `dna_identification`: tagger no, rule yes (basis: action 4 WP discover{molecular_test; identity} → RY,TE,KW | not_applicable)
- tt5337806 — Charité — dossier `works/dossiers/tt5337806.md`; enrichment `works/dossiers/tt5337806.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b22-c1/tt5337806.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b15-c1/tt5337806.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether heredity fixes a person's worth and what a disabled child can become')
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 RG+ST prevent{selection; disease} → HS,OF | shape_heredity; action 2 RG+CR damage{none; disease} → HS | shape_heredity; action 3 AR use{none; disease} → CH | know; action 10 AN+AR conceal{none; disease} → KA,KN2 | protect,evade; action 14 KA reveal{none; disease} → BE,KN2 | inform; action 17 AR confine{none; disease} → KR | not_stated; action 19 AN+OT care{none; disease} → KR | protect; participant KR genetic_status disease_variant; participant CH genetic_status disease_variant; participant HS genetic_status disease_variant; participant OF genetic_status disease_variant)
    - `dna_identification`: tagger no, rule yes (basis: action 24 PK+WI discover{molecular_test; kinship} → KN4,FA | identify)
    - `based_on_true_story`: tagger yes, rule no (basis: based_on_real_events real_setting)
- tt5981944 — The Invisible Boy: Second Generation — dossier `works/dossiers/tt5981944.md`; enrichment `works/dossiers/tt5981944.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b13-c1/tt5981944.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b07-c1/tt5981944.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 2 ZV+DI use{none; ability} → YE,SP,KT | know,shape_heredity)
    - `hereditary_disease`: tagger no, rule yes (basis: action 8 KA care{none; disease,ability} → YE,MI,NT | heal; action 9 KA modify{engineering; disease,ability} → YE,SP,MI,NT | heal)
- tt6203998 — 626 Evolution — dossier `works/dossiers/tt6203998.md`; enrichment `works/dossiers/tt6203998.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b12-c1/tt6203998.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b07-c1/tt6203998.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 OR+KE use{none; ability,disease} → CL,S4,S6 | know; action 8 OR use{none; whole_genome,disease} → CL | know,material,heal)
- tt6656238 — The Rain — dossier `works/dossiers/tt6656238.md`; enrichment `works/dossiers/tt6656238.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b24-c1/tt6656238.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b17-c1/tt6656238.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 33 ST argue{not_applicable; none} → MA,ID | shape_heredity; action 38 RA argue{not_applicable; none} → SI,PV | shape_heredity,bond; action 40 ST+AP use{contagion,biologic; disease,ability} → TP | know,enhance,shape_heredity; action 50 RA+AP modify{contagion,biologic; disease,ability} → IN,RA | heal,shape_heredity; action 53 RA modify{contagion,biologic; disease,ability} → FI,BA | control,shape_heredity)
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `hereditary_disease`: tagger no, rule yes (basis: action 13 AP+DO+FR use{none; disease} → RA,DO | know,heal; action 23 JA use{molecular_test; disease} → RA | know,heal; action 36 SI damage{none; disease} → RA | contain,protect; action 41 ST+AP+FI use{none; disease,ability} → SA | know; action 55 SI+KI+FI damage{none; disease} → RA,IN | contain,protect)
    - `predictive_testing`: tagger no, rule yes (basis: action 23 JA use{molecular_test; disease} → RA | know,heal)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `animal_experimentation`: tagger no, rule yes (basis: action 27 FI use{biologic; disease} → RT | know: subject RT, consent no_one, harmed)
- tt6704606 — Madam Secretary "Revelation" — dossier `works/dossiers/tt6704606.md`; enrichment `works/dossiers/tt6704606.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b13-c1/tt6704606.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b07-c1/tt6704606.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 2 AQ use{biologic; disease} → SY | know,weapon: subject SY, consent overridden, harmed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch2/main/tags_adj/tagadj-b07/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch2/main/tags_adj/tagadj-b07/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
