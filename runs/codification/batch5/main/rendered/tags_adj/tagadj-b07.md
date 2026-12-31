You are tags adjudicator tagadj-b07 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt2397461 — Clifford the Big Red Dog — dossier `works/dossiers/tt2397461.md`; enrichment `works/dossiers/tt2397461.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b15-c1/tt2397461.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b08-c1/tt2397461.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what made Clifford so big: genetic engineering or love')
    - `predictive_testing`: tagger no, rule yes (basis: action 5 AB discover{molecular_test; appearance} → CF,KN | know,food)
- tt26785742 — Ape vs. Mecha Ape — dossier `works/dossiers/tt26785742.md`; enrichment `works/dossiers/tt26785742.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b16-c1/tt26785742.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b08-c1/tt26785742.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'does the alien DNA decide how Abraham behaves?')
- tt27331322 — Le début du silence — dossier `works/dossiers/tt27331322.md`; enrichment `works/dossiers/tt27331322.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b16-c1/tt27331322.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b08-c1/tt27331322.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is Antoine's condition in his genes, or from what his parents did or failed to do?')
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 NE discover{molecular_test; disease} → AN,KN | know; action 4 NE reveal{molecular_test; disease} → MC,JU,KN | inform; participant AN genetic_status disease_variant)
    - `predictive_testing`: tagger no, rule yes (basis: action 3 NE discover{molecular_test; disease} → AN,KN | know; action 4 NE reveal{molecular_test; disease} → MC,JU,KN | inform)
- tt2758950 — Helix — dossier `works/dossiers/tt2758950.md`; enrichment `works/dossiers/tt2758950.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b28-c1/tt2758950.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b20-c1/tt2758950.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Michael's daughters: what they were bred for, or what they make of themselves'; AC-H1 'family by blood or by choice (Peter and the newborn, Kyle and Soren)')
    - `hereditary_disease`: tagger no, rule yes (basis: action 10 SJ+JW discover{engineering,molecular_test; disease} → IN,K_INF | identify,contain; action 14 HT reveal{engineering; disease,origin} → AF,SJ,K_VIR | inform,evade; action 22 AF+JW halt{engineering; disease,lifespan} → NA,NB | protect; action 31 SP halt{engineering; lifespan,disease} → LB | acquire; action 66 TX damage{biologic; lifespan,disease} → IM,JW | not_applicable)
    - `predictive_testing`: tagger no, rule yes (basis: action 10 SJ+JW discover{engineering,molecular_test; disease} → IN,K_INF | identify,contain; action 20 SJ discover{molecular_test; lifespan} → JW,K_IMM | know,heal)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 17 CS confine{none; lifespan} → JW | acquire,know (by_heredity); action 32 SP confine{none; lifespan} → JW,JA,HT | acquire (by_heredity); action 43 AM reject{none; lifespan} → MI | evade (by_heredity); action 46 AM confine{none; lifespan} → MI | control,punish,evade (by_heredity); context social_axis minority_allegory)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime clandestine; access imposed)
- tt2790012 — The Pathos in the Pathogens — dossier `works/dossiers/tt2790012.md`; enrichment `works/dossiers/tt2790012.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b12-c1/tt2790012.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b06-c1/tt2790012.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 BR discover{molecular_test,inference; disease,origin} → CV,KV | identify,heal)
    - `predictive_testing`: tagger no, rule yes (basis: action 5 BR discover{molecular_test,inference; disease,origin} → CV,KV | identify,heal)
    - `human_experimentation`: tagger no, rule yes (basis: action 6 JA care{not_applicable; none} → AR | heal: subject AR, consent agreed, harmed; action 7 HO care{not_applicable; none} → AR | heal: subject AR, consent not_stated)
- tt3450958 — War for the Planet of the Apes — dossier `works/dossiers/tt3450958.md`; enrichment `works/dossiers/tt3450958.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt3450958.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b07-c1/tt3450958.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 1 HS create{engineering; disease,intelligence} → VR | heal)
    - `mutants`: tagger no, rule yes (basis: action 4 none modify{spontaneous; disease} → VR | not_applicable)
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt3823912 — Team Hot Wheels: The Origin of Awesome! — dossier `works/dossiers/tt3823912.md`; enrichment `works/dossiers/tt3823912.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt3823912.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b07-c1/tt3823912.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 2 BR+RH use{engineering; ability} → DN,LA | enhance)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt3949660 — Teenage Mutant Ninja Turtles: Out of the Shadows — dossier `works/dossiers/tt3949660.md`; enrichment `works/dossiers/tt3949660.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt3949660.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b07-c1/tt3949660.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `evolution`: tagger no, rule yes (basis: action 2 BS modify{mutagenesis,evolution; ability,appearance,ancestry} → BB | weapon)
- tt5296406 — Designated Survivor — dossier `works/dossiers/tt5296406.md`; enrichment `works/dossiers/tt5296406.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b29-c1/tt5296406.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b21-c1/tt5296406.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether heredity makes some races superior (eugenics)'; AC-H1 'what makes Kirkman Leo's father: genes or rearing'; AC-H1 'whether shared DNA makes Seth and Stephanie father and daughter')
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person (social_axis: race_ethnicity))
- tt5475468 — 20 Weeks — dossier `works/dossiers/tt5475468.md`; enrichment `works/dossiers/tt5475468.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b14-c1/tt5475468.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b07-c1/tt5475468.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 5 MY prevent{none; disease} → BB | not_stated)
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 GC reveal{molecular_test; disease} → MY,RO,KB | inform; action 5 MY prevent{none; disease} → BB | not_stated; action 6 CH discover{molecular_test; disease} → BB,MY,KB | know; action 8 CH reveal{molecular_test; disease} → MY,RO,KB | inform)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch5/main/tags_adj/tagadj-b07/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch5/main/tags_adj/tagadj-b07/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
