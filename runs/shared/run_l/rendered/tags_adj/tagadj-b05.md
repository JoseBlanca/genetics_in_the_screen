You are tags adjudicator tagadj-b05 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind, the care of animals and the study of nature (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_l/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt19359352 — Guilty Minds "Plan Your Baby" — dossier `runs/shared/run_l/dossiers/tt19359352.md`; enrichment `runs/shared/run_l/dossiers/tt19359352.enrichment.md`; facts `runs/shared/run_l/facts/facts-b09-c1/tt19359352.facts.json`; tagger `runs/shared/run_l/tags/tags-b05-c1/tt19359352.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `eugenics`: tagger no, rule yes (basis: action 3 PY+CC create{assisted_reproduction,selection; sex} → BB,CC | reproduce,shape_heredity; action 5 PY+KH+GV+KV create{assisted_reproduction,selection; sex} → AM,GV,KV | reproduce,shape_heredity; action 3 PY+CC create{assisted_reproduction,selection; sex} → BB,CC | reproduce,shape_heredity (selection for a population))
    - `donor_conception`: tagger no, rule yes (basis: action 3 PY+CC create{assisted_reproduction,selection; sex} → BB,CC | reproduce,shape_heredity (third-party source CC))
- tt19798116 — Maybe Baby — dossier `runs/shared/run_l/dossiers/tt19798116.md`; enrichment `runs/shared/run_l/dossiers/tt19798116.enrichment.md`; facts `runs/shared/run_l/facts/facts-b09-c1/tt19798116.facts.json`; tagger `runs/shared/run_l/tags/tags-b05-c1/tt19798116.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'do genes or carrying and raising make a child one's own')
- tt2128312 — The River "The Experiment" — dossier `runs/shared/run_l/dossiers/tt2128312.md`; enrichment `runs/shared/run_l/dossiers/tt2128312.enrichment.md`; facts `runs/shared/run_l/facts/facts-b10-c1/tt2128312.facts.json`; tagger `runs/shared/run_l/tags/tags-b05-c1/tt2128312.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 SCI discover{molecular_test; disease,lifespan} → TRI,XUL,KGE | know,heal; action 5 HAN halt{engineering; disease} → LAB | contain)
    - `predictive_testing`: tagger no, rule yes (basis: action 3 SCI discover{molecular_test; disease,lifespan} → TRI,XUL,KGE | know,heal)
- tt22769820 — Legion of Super-Heroes — dossier `runs/shared/run_l/dossiers/tt22769820.md`; enrichment `runs/shared/run_l/dossiers/tt22769820.enrichment.md`; facts `runs/shared/run_l/facts/facts-b10-c1/tt22769820.facts.json`; tagger `runs/shared/run_l/tags/tags-b05-c1/tt22769820.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 3 none modify{spontaneous; intelligence} → B5 | not_applicable; participant B5 variant_origin new_mutation)
- tt2302966 — I — dossier `runs/shared/run_l/dossiers/tt2302966.md`; enrichment `runs/shared/run_l/dossiers/tt2302966.enrichment.md`; facts `runs/shared/run_l/facts/facts-b10-c1/tt2302966.facts.json`; tagger `runs/shared/run_l/tags/tags-b05-c1/tt2302966.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 1 not_stated create{engineering; disease} → VIR | not_stated)
- tt23137390 — Immaculate — dossier `runs/shared/run_l/dossiers/tt23137390.md`; enrichment `runs/shared/run_l/dossiers/tt23137390.enrichment.md`; facts `runs/shared/run_l/facts/facts-b10-c1/tt23137390.facts.json`; tagger `runs/shared/run_l/tags/tags-b05-c1/tt23137390.tags.json`
    - `cloning`: tagger yes, rule no (basis: no action with technique cloning)
    - `donor_conception`: tagger no, rule yes (basis: relation JES genetic_source_of CHI (origin assisted); relation JES genetic_source_of FET (origin assisted))
- tt2458948 — Evangelion: 3.0+1.0 Thrice Upon a Time — dossier `runs/shared/run_l/dossiers/tt2458948.md`; enrichment `runs/shared/run_l/dossiers/tt2458948.enrichment.md`; facts `runs/shared/run_l/facts/facts-b11-c1/tt2458948.facts.json`; tagger `runs/shared/run_l/tags/tags-b06-c1/tt2458948.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 1 NV+GE create{cloning,engineering; behaviour,ability} → AY,SK,RL,AS,SO | mastery,control; action 2 AS reveal{engineering; behaviour} → RL,KN | inform)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
- tt2674976 — Dan Vs. "Dan Vs. Vegetables" — dossier `runs/shared/run_l/dossiers/tt2674976.md`; enrichment `runs/shared/run_l/dossiers/tt2674976.enrichment.md`; facts `runs/shared/run_l/facts/facts-b11-c1/tt2674976.facts.json`; tagger `runs/shared/run_l/tags/tags-b06-c1/tt2674976.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `human_enhancement`: tagger no, rule yes (basis: action 4 EL modify{mutagenesis; whole_genome} → DA | enhance)
- tt3011164 — Viyabari — dossier `runs/shared/run_l/dossiers/tt3011164.md`; enrichment `runs/shared/run_l/dossiers/tt3011164.enrichment.md`; facts `runs/shared/run_l/facts/facts-b12-c1/tt3011164.facts.json`; tagger `runs/shared/run_l/tags/tags-b06-c1/tt3011164.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 1 SR create{cloning; whole_genome} → C1,DM | replicate,know: subject DM, consent not_stated)
- tt3104304 — Ice Soldiers — dossier `runs/shared/run_l/dossiers/tt3104304.md`; enrichment `runs/shared/run_l/dossiers/tt3104304.enrichment.md`; facts `runs/shared/run_l/facts/facts-b12-c1/tt3104304.facts.json`; tagger `runs/shared/run_l/tags/tags-b06-c1/tt3104304.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 8 AM+LO discover{molecular_test; origin,ability} → SO,KW | know,prove)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_l/tags_adj/tagadj-b05/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_l/tags_adj/tagadj-b05/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
