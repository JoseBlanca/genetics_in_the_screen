You are tags adjudicator tagadj-b07 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt2099556 — Antiviral — dossier `works/dossiers/tt2099556.md`; enrichment `works/dossiers/tt2099556.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b12-c1/tt2099556.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b06-c1/tt2099556.tags.json`
    - `cloning`: tagger no, rule yes (basis: action 19 VT create{cloning; whole_genome} → CG,HA | replicate,material)
    - `dystopia`: tagger no, rule yes (basis: time near_future; regime normalised, access unequal)
- tt2113792 — The Demented — dossier `works/dossiers/tt2113792.md`; enrichment `works/dossiers/tt2113792.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b12-c1/tt2113792.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b06-c1/tt2113792.tags.json`
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe VI (the agent in the missile): action 1 not_stated create{not_stated; disease} → VI | weapon; action 5 VI modify{contagion; behaviour,disease} → IN | not_applicable; action 2 TR free{biologic; disease} → PO,VI | weapon)
- tt21308888 — Paradise — dossier `works/dossiers/tt21308888.md`; enrichment `works/dossiers/tt21308888.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b17-c1/tt21308888.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b09-c1/tt21308888.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 3 AE+SO use{none; lifespan} → DO,MX,RC | acquire,enhance; action 9 AE+SO use{none; lifespan} → EL,SO | acquire,enhance)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 not_stated transmit{natural_reproduction; disease} → LU | not_applicable; action 2 SO care{none; disease,lifespan} → LU | heal; participant LU genetic_status disease_variant)
    - `predictive_testing`: tagger yes, rule no (basis: no molecular test of a trait or risk, no embryo or gamete selection)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 10 MX confine{none; lifespan} → ME | acquire (by_heredity); social_axis: class)
- tt2185414 — Goliad — dossier `works/dossiers/tt2185414.md`; enrichment `works/dossiers/tt2185414.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b12-c1/tt2185414.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b06-c1/tt2185414.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 11 ST confine{none; behaviour} → GO,ST,FI | contain,protect (by_heredity))
- tt2226196 — The Double — dossier `works/dossiers/tt2226196.md`; enrichment `works/dossiers/tt2226196.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b06-c1/tt2226196.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b03-c1/tt2226196.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'the clone turns out the opposite of his original')
- tt22713098 — Episode #2.24 — dossier `works/dossiers/tt22713098.md`; enrichment `works/dossiers/tt22713098.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b16-c1/tt22713098.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b08-c1/tt22713098.tags.json`
    - `predictive_testing`: tagger yes, rule no (basis: no molecular test of a trait or risk, no embryo or gamete selection)
- tt2903538 — The Fly Room — dossier `works/dossiers/tt2903538.md`; enrichment `works/dossiers/tt2903538.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b13-c1/tt2903538.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b07-c1/tt2903538.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'do genes decide who we are and how we behave')
- tt2937900 — The Knick — dossier `works/dossiers/tt2937900.md`; enrichment `works/dossiers/tt2937900.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b28-c1/tt2937900.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b20-c1/tt2937900.tags.json`
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: race_ethnicity, disability_health))
- tt2975590 — Batman v Superman: Dawn of Justice — dossier `works/dossiers/tt2975590.md`; enrichment `works/dossiers/tt2975590.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b13-c1/tt2975590.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b07-c1/tt2975590.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 3 LX create{engineering; ability} → DD,ZD,LX | weapon (super-soldier))
    - `dna_identification`: tagger no, rule yes (basis: action 1 KE discover{molecular_test; identity} → ZD,KZ | identify)
- tt31036941 — Jurassic World Rebirth — dossier `works/dossiers/tt31036941.md`; enrichment `works/dossiers/tt31036941.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b17-c1/tt31036941.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b09-c1/tt31036941.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch3/main/tags_adj/tagadj-b07/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch3/main/tags_adj/tagadj-b07/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
