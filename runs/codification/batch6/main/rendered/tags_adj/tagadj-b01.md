You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0099700 — Gremlins 2: The New Batch — dossier `works/dossiers/tt0099700.md`; enrichment `works/dossiers/tt0099700.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b01-c1/tt0099700.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0099700.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0101591 — Class of Nuke 'Em High Part II: Subhumanoid Meltdown — dossier `works/dossiers/tt0101591.md`; enrichment `works/dossiers/tt0101591.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b01-c1/tt0101591.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0101591.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt0112634 — Carnosaur 2 — dossier `works/dossiers/tt0112634.md`; enrichment `works/dossiers/tt0112634.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b02-c1/tt0112634.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0112634.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt0113948 — Nemesis 2: Nebula — dossier `works/dossiers/tt0113948.md`; enrichment `works/dossiers/tt0113948.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b02-c1/tt0113948.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0113948.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 6 ZU reject{none; whole_genome} → AL | not_stated (by_heredity))
    - `dna_identification`: tagger no, rule yes (basis: action 10 NB discover{molecular_test; identity} → KD,AL | identify,acquire)
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime clandestine; access not_applicable)
- tt0113950 — Nemesis 3: Prey Harder — dossier `works/dossiers/tt0113950.md`; enrichment `works/dossiers/tt0113950.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b02-c1/tt0113950.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0113950.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `predictive_testing`: tagger no, rule yes (basis: action 9 FA discover{molecular_test; whole_genome,fertility} → KU,AL | know)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 6 FA+CM confine{none; whole_genome,fertility} → AL | know (by_heredity))
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0114658 — Theodore Rex — dossier `works/dossiers/tt0114658.md`; enrichment `works/dossiers/tt0114658.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b02-c1/tt0114658.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b01-c1/tt0114658.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'slaves to our DNA, or able to rise above it')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 11 KA+SH confine{none; ancestry} → MY,TE,SB | preserve,reproduce (by_heredity); context social_axis minority_allegory)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `dystopia`: tagger no, rule yes (basis: time near_future; regime normalised, access imposed)
- tt0119279 — Bleeders — dossier `works/dossiers/tt0119279.md`; enrichment `works/dossiers/tt0119279.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b03-c1/tt0119279.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b02-c1/tt0119279.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 KG prevent{none; disease} → AF | shape_heredity)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'John, raised as a normal man, proves to be a Van Daam by blood')
- tt0120611 — Blade — dossier `works/dossiers/tt0120611.md`; enrichment `works/dossiers/tt0120611.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b03-c1/tt0120611.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b02-c1/tt0120611.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Blade's inborn vampire thirst against what he chooses to be')
    - `genetic_discrimination`: tagger no, rule yes (basis: action 3 PB reject{none; ancestry} → FR | not_stated (by_heredity); social_axis: race_ethnicity)
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe RV (Karen's retrovirus vaccine): action 11 KA create{engineering; disease} → RV | heal)
- tt0123816 — Earth: Final Conflict — dossier `works/dossiers/tt0123816.md`; enrichment `works/dossiers/tt0123816.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b17-c1/tt0123816.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b09-c1/tt0123816.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 191 LI modify{unexplained; ancestry,disease} → LI | not_applicable (genome changed with no design))
    - `donor_conception`: tagger no, rule yes (basis: action 175 JC+SA+ZO create{assisted_reproduction,selection,engineering,cloning; ability,behaviour,disease} → EM,BB,SA,WO,HM,BR,SU | shape_heredity,control (third-party source SA))
- tt0140751 — Mr. Murder — dossier `works/dossiers/tt0140751.md`; enrichment `works/dossiers/tt0140751.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b04-c1/tt0140751.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b02-c1/tt0140751.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'the designed and conditioned killer comes to love')
    - `predictive_testing`: tagger no, rule yes (basis: action 12 PL discover{molecular_test; identity,ability} → AL,KO | identify)
    - `dna_identification`: tagger no, rule yes (basis: action 12 PL discover{molecular_test; identity,ability} → AL,KO | identify)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch6/main/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch6/main/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
