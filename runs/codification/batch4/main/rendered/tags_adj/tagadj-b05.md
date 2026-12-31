You are tags adjudicator tagadj-b05 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0684172 — Polymorph — dossier `works/dossiers/tt0684172.md`; enrichment `works/dossiers/tt0684172.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b06-c1/tt0684172.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b03-c1/tt0684172.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `predictive_testing`: tagger no, rule yes (basis: action 6 KR+HO discover{molecular_test; origin,ability} → KN,PM | identify; action 7 KR+HO reveal{molecular_test; origin,ability} → KN,RI,CA | inform)
- tt0702794 — This Slide of Paradise — dossier `works/dossiers/tt0702794.md`; enrichment `works/dossiers/tt0702794.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b07-c1/tt0702794.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b04-c1/tt0702794.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'can obedience be bred into a being?')
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 VA use{not_stated; disease} → HY | know,heal)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 3 VA reject{none; whole_genome} → RJ | not_stated (by_heredity); context social_axis minority_allegory)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0779668 — Lisa the Simpson — dossier `works/dossiers/tt0779668.md`; enrichment `works/dossiers/tt0779668.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b08-c1/tt0779668.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b04-c1/tt0779668.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'does the Simpson gene decide Lisa's mind?')
    - `hereditary_disease`: tagger yes, rule no (basis: no action with trait disease, no disease_variant participant)
- tt0827559 — Place of Angels — dossier `works/dossiers/tt0827559.md`; enrichment `works/dossiers/tt0827559.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b01-c1/tt0827559.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b01-c1/tt0827559.tags.json`
    - `cloning`: tagger no, rule yes (basis: action 4 MY create{cloning,unexplained; identity} → C2,CH | replicate,weapon)
- tt0830161 — Grand Star — dossier `works/dossiers/tt0830161.md`; enrichment `works/dossiers/tt0830161.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b25-c1/tt0830161.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b17-c1/tt0830161.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'does personality pass with the grafted genes')
    - `dna_identification`: tagger no, rule yes (basis: action 15 DAM+SOL discover{molecular_test; ancestry} → CAL,K_CAL | identify; action 16 PAL reveal{molecular_test; ancestry} → DAM,K_CAL | inform)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime clandestine; access imposed)
- tt0964586 — Skin — dossier `works/dossiers/tt0964586.md`; enrichment `works/dossiers/tt0964586.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b11-c1/tt0964586.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b06-c1/tt0964586.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether descent decides what Sandra is')
    - `dystopia`: tagger yes, rule no (basis: time past; regime natural_only; access not_applicable)
- tt0993842 — Hanna — dossier `works/dossiers/tt0993842.md`; enrichment `works/dossiers/tt0993842.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b12-c1/tt0993842.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b06-c1/tt0993842.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt11829316 — Vampires — dossier `works/dossiers/tt11829316.md`; enrichment `works/dossiers/tt11829316.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b31-c1/tt11829316.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b23-c1/tt11829316.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `predictive_testing`: tagger no, rule yes (basis: action 3 RE use{molecular_test; lifespan} → MA,RA,IR,AN | know,acquire; action 4 RE discover{molecular_test; disease,lifespan} → K4,PP | know; action 7 RA halt{molecular_test; lifespan} → RS,EL | not_stated; action 17 EL reveal{molecular_test; lifespan} → K3,AN | inform; action 18 AN reveal{molecular_test; ability,lifespan} → K3,MA | inform; action 19 MA use{molecular_test; ability} → VA | heal; action 22 CS halt{molecular_test; ability} → SM,MA | preserve,punish)
- tt1256118 — Containment — dossier `works/dossiers/tt1256118.md`; enrichment `works/dossiers/tt1256118.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b11-c1/tt1256118.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b06-c1/tt1256118.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 15 RI halt{engineering; whole_genome,disease} → SM,VI | contain)
- tt12637626 — Konga TNT — dossier `works/dossiers/tt12637626.md`; enrichment `works/dossiers/tt12637626.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b15-c1/tt12637626.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b08-c1/tt12637626.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 12 none modify{spontaneous; whole_genome,appearance} → KO | not_applicable)
    - `animal_experimentation`: tagger no, rule yes (basis: action 3 PM use{engineering; whole_genome} → KO | know: subject KO, consent no_one; action 4 PM modify{engineering; whole_genome,appearance} → KO | know: subject KO, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch4/main/tags_adj/tagadj-b05/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch4/main/tags_adj/tagadj-b05/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
