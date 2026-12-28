You are tags adjudicator tagadj-b06 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt3148266 — 12 Monkeys — dossier `runs/shared/run_l/dossiers/tt3148266.md`; enrichment `runs/shared/run_l/dossiers/tt3148266.enrichment.md`; facts `runs/shared/run_l/facts/facts-b31-c1/tt3148266.facts.json`; tagger `runs/shared/run_l/tags/tags-b23-c1/tt3148266.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 2 KI use{not_stated; whole_genome} → MA | know,shape_heredity; action 3 KI create{not_stated; ability,disease} → OL | enhance,shape_heredity)
    - `mutants`: tagger no, rule yes (basis: action 21 RV modify{spontaneous; disease} → RV | not_applicable)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'breeding makes people strong and immune'; AC-H1 'is Athan a monster by birth, or made one?')
    - `hereditary_disease`: tagger no, rule yes (basis: action 34 HE reveal{engineering; disease} → JC,K_GT | inform; action 41 JC+CR halt{engineering; disease} → AR,MK | contain; action 45 OP reveal{engineering; disease,origin} → CI,K_OR | inform; action 47 CI halt{engineering; disease} → MV,JC | contain; action 81 JC+JG+CR halt{engineering; disease} → RV,HU,AM | contain,protect; action 115 KJ+LS discover{molecular_test; ability,disease,whole_genome} → OL,K_OLG | know; action 146 JC+KJ halt{engineering; disease} → RV,HU,JC,CR | contain,protect)
    - `predictive_testing`: tagger no, rule yes (basis: action 115 KJ+LS discover{molecular_test; ability,disease,whole_genome} → OL,K_OLG | know)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 108 AM+MG confine{none; ability} → CR,AT | protect (by_heredity); social_axis: disability_health)
    - `gene_therapy`: tagger no, rule yes (basis: action 68 JC modify{biologic,unexplained; whole_genome} → JC | heal)
    - `animal_experimentation`: tagger no, rule yes (basis: action 14 MK use{not_stated; not_stated} → CZ | know: subject CZ, consent no_one, harmed)
    - `dystopia`: tagger no, rule yes (basis: time near_future; regime normalised, access imposed (psychiatric))
- tt3155320 — Extant — dossier `runs/shared/run_l/dossiers/tt3155320.md`; enrichment `runs/shared/run_l/dossiers/tt3155320.enrichment.md`; facts `runs/shared/run_l/facts/facts-b32-c1/tt3155320.facts.json`; tagger `runs/shared/run_l/tags/tags-b24-c1/tt3155320.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 40 SH+GS+LU free{biologic; disease} → HY,OF,MO | weapon,protect)
    - `predictive_testing`: tagger yes, rule no (basis: no molecular test of a trait or risk, no embryo or gamete selection)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `dystopia`: tagger no, rule yes (basis: time near_future; regime normalised, access imposed (psychiatric))
- tt4171032 — World of Tomorrow — dossier `runs/shared/run_l/dossiers/tt4171032.md`; enrichment `runs/shared/run_l/dossiers/tt4171032.enrichment.md`; facts `runs/shared/run_l/facts/facts-b13-c1/tt4171032.facts.json`; tagger `runs/shared/run_l/tags/tags-b07-c1/tt4171032.tags.json`
    - `dystopia`: tagger no, rule yes (basis: time far_future; regime normalised, access unequal)
- tt4378456 — Second Chance — dossier `runs/shared/run_l/dossiers/tt4378456.md`; enrichment `runs/shared/run_l/dossiers/tt4378456.enrichment.md`; facts `runs/shared/run_l/facts/facts-b33-c1/tt4378456.facts.json`; tagger `runs/shared/run_l/tags/tags-b25-c1/tt4378456.tags.json`
    - `predictive_testing`: tagger yes, rule no (basis: no molecular test of a trait or risk, no embryo or gamete selection)
    - `evolution`: tagger no, rule yes (basis: action 29 JP modify{evolution; whole_genome} → JP | not_applicable)
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 OT+MA use{not_stated; lifespan} → FI | know,mastery: subject FI, consent no_one; action 32 OT use{engineering; whole_genome} → RT,JP | know: subject RT, consent no_one; action 33 OT modify{engineering; whole_genome} → RT | know: subject RT, consent no_one)
- tt4511566 — Navy Seals vs. Zombies — dossier `runs/shared/run_l/dossiers/tt4511566.md`; enrichment `runs/shared/run_l/dossiers/tt4511566.enrichment.md`; facts `runs/shared/run_l/facts/facts-b13-c1/tt4511566.facts.json`; tagger `runs/shared/run_l/tags/tags-b07-c1/tt4511566.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 10 RB+ST use{not_applicable; none} → ZB | know,contain: subject ZB, consent no_one)
- tt4881806 — Jurassic World: Fallen Kingdom — dossier `runs/shared/run_l/dossiers/tt4881806.md`; enrichment `runs/shared/run_l/dossiers/tt4881806.enrichment.md`; facts `runs/shared/run_l/facts/facts-b13-c1/tt4881806.facts.json`; tagger `runs/shared/run_l/tags/tags-b07-c1/tt4881806.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 4 OW use{not_applicable; none} → BL | know: subject BL, consent not_applicable)
- tt4913936 — Red Ash: Magicicada — dossier `runs/shared/run_l/dossiers/tt4913936.md`; enrichment `runs/shared/run_l/dossiers/tt4913936.enrichment.md`; facts `runs/shared/run_l/facts/facts-b13-c1/tt4913936.facts.json`; tagger `runs/shared/run_l/tags/tags-b07-c1/tt4913936.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
- tt5076150 — Doubting Thomas — dossier `runs/shared/run_l/dossiers/tt5076150.md`; enrichment `runs/shared/run_l/dossiers/tt5076150.enrichment.md`; facts `runs/shared/run_l/facts/facts-b14-c1/tt5076150.facts.json`; tagger `runs/shared/run_l/tags/tags-b07-c1/tt5076150.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'blood or rearing and choice makes a father')
- tt5108168 — Isle of the Dead — dossier `runs/shared/run_l/dossiers/tt5108168.md`; enrichment `runs/shared/run_l/dossiers/tt5108168.enrichment.md`; facts `runs/shared/run_l/facts/facts-b14-c1/tt5108168.facts.json`; tagger `runs/shared/run_l/tags/tags-b07-c1/tt5108168.tags.json`
    - `gene_therapy`: tagger no, rule yes (basis: action 9 WE care{biologic; disease} → WE | heal; action 18 MI care{biologic; disease} → WE | heal)
- tt5776208 — Resident Evil: Vendetta — dossier `runs/shared/run_l/dossiers/tt5776208.md`; enrichment `runs/shared/run_l/dossiers/tt5776208.enrichment.md`; facts `runs/shared/run_l/facts/facts-b14-c1/tt5776208.facts.json`; tagger `runs/shared/run_l/tags/tags-b07-c1/tt5776208.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 2 AR create{engineering; disease,behaviour} → VI | weapon,control,punish; action 14 AR create{engineering; disease} → VS,RC | weapon)
    - `dna_identification`: tagger no, rule yes (basis: action 10 RC discover{molecular_test; ancestry} → VI,KV | know,identify; action 11 RC reveal{molecular_test; ancestry} → CR,LK,KV | inform)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_l/tags_adj/tagadj-b06/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_l/tags_adj/tagadj-b06/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
