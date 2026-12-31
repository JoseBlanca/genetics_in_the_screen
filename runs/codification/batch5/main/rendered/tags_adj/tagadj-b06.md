You are tags adjudicator tagadj-b06 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt12838766 — Space Sweepers — dossier `works/dossiers/tt12838766.md`; enrichment `works/dossiers/tt12838766.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b15-c1/tt12838766.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b08-c1/tt12838766.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether DNA decides moral character')
- tt1341338 — Good Luck, Have Fun, Don't Die — dossier `works/dossiers/tt1341338.md`; enrichment `works/dossiers/tt1341338.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b17-c1/tt1341338.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b09-c1/tt1341338.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 2 CC create{cloning; whole_genome,behaviour,appearance} → CL,CE | replicate,shape_heredity)
    - `nature_nurture`: tagger yes, rule no (basis: no AC-H1 entry setting two forces against each other)
- tt13696224 — Episode #2.10 — dossier `works/dossiers/tt13696224.md`; enrichment `works/dossiers/tt13696224.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b13-c1/tt13696224.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b07-c1/tt13696224.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 15 TS+ST prevent{selection; disease} → TT,TS | protect; action 16 TO+MT+ST prevent{selection; disease} → TB,TO | not_stated)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 not_stated transmit{natural_reproduction; disease} → TB,TT | not_applicable; action 2 CL discover{molecular_test; disease} → TO,TB,KA | identify; action 3 CL reveal{molecular_test; disease} → TO,MT,KA | inform; action 4 SK reveal{molecular_test; disease} → TO,MT,KA | inform; action 6 ST discover{molecular_test; disease} → TO,TB,KA | identify; action 7 ST reveal{molecular_test; disease} → TO,MT,KA | inform; action 8 not_stated discover{molecular_test; disease} → TS,TT,KB | identify; action 15 TS+ST prevent{selection; disease} → TT,TS | protect; action 16 TO+MT+ST prevent{selection; disease} → TB,TO | not_stated; participant TB genetic_status disease_variant; participant TT genetic_status disease_variant; participant CD genetic_status disease_variant)
- tt1371111 — Cloud Atlas — dossier `works/dossiers/tt1371111.md`; enrichment `works/dossiers/tt1371111.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b12-c1/tt1371111.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b06-c1/tt1371111.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'can a fabricant be more than she was genomed to be?')
- tt14502728 — The Imperfects — dossier `works/dossiers/tt14502728.md`; enrichment `works/dossiers/tt14502728.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b35-c1/tt14502728.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b27-c1/tt14502728.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 10 SA modify{engineering; whole_genome,ability} → DO,ZO | enhance,shape_heredity; action 42 SA+FI modify{engineering; ability,appearance} → JU | know,shape_heredity)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what makes a monster: altered DNA or one's actions')
    - `predictive_testing`: tagger no, rule yes (basis: action 28 SA+BU discover{molecular_test; ability,identity} → BU,FI,KC | know,heal)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt1472415 — Darling — dossier `works/dossiers/tt1472415.md`; enrichment `works/dossiers/tt1472415.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b11-c1/tt1472415.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b06-c1/tt1472415.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is love decided by the genes or by the person who loves?')
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
    - `dystopia`: tagger yes, rule no (basis: time other_world; regime clandestine; access imposed)
- tt15048024 — Land Shark — dossier `works/dossiers/tt15048024.md`; enrichment `works/dossiers/tt15048024.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b15-c1/tt15048024.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b08-c1/tt15048024.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `gene_therapy`: tagger no, rule yes (basis: action 3 LS+YX modify{engineering; ability,appearance,fertility} → SH | material,heal)
- tt1877832 — X-Men: Days of Future Past — dossier `works/dossiers/tt1877832.md`; enrichment `works/dossiers/tt1877832.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b12-c1/tt1877832.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b06-c1/tt1877832.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `dystopia`: tagger yes, rule no (basis: time past; regime exceptional; access imposed)
- tt2215797 — Zero Hour — dossier `works/dossiers/tt2215797.md`; enrichment `works/dossiers/tt2215797.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b27-c1/tt2215797.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b19-c1/tt2215797.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 10 ML raise{upbringing; behaviour} → BO | know,shape_heredity)
    - `genetic_engineering`: tagger no, rule yes (basis: action 22 RG modify{engineering; disease} → VI | heal,evade)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Vincent's warrior genes and making against his choice')
    - `hereditary_disease`: tagger no, rule yes (basis: action 22 RG modify{engineering; disease} → VI | heal,evade; action 31 TH discover{molecular_test; disease} → ML,KM | know; participant VI genetic_status disease_variant; participant FC genetic_status disease_variant; participant BO genetic_status disease_variant)
    - `predictive_testing`: tagger no, rule yes (basis: action 31 TH discover{molecular_test; disease} → ML,KM | know)
    - `donor_conception`: tagger no, rule yes (basis: action 3 RG create{cloning,assisted_reproduction; whole_genome} → VI,FC,DI,SM | replicate,know (third-party source DI); action 6 RG create{cloning,assisted_reproduction; whole_genome} → HG,KS,SU | replicate,know (third-party source KS); action 26 TH+ML create{cloning,assisted_reproduction; whole_genome} → CY,JC,YA | replicate (third-party source JC); action 29 TH+ML create{cloning,assisted_reproduction; whole_genome} → CA,JC,AL | replicate (third-party source JC); action 30 ML+TH create{cloning,assisted_reproduction; whole_genome} → CL,JC,ML | replicate (third-party source JC))
    - `genetic_discrimination`: tagger no, rule yes (basis: action 4 LF confine{none; none} → VI,FC | not_stated (by_heredity); action 9 RG+RO reject{none; appearance} → VI | evade (by_heredity); social_axis: disability_health)
- tt2374144 — Gintama: The Movie: The Final Chapter: Be Forever Yorozuya — dossier `works/dossiers/tt2374144.md`; enrichment `works/dossiers/tt2374144.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b12-c1/tt2374144.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b06-c1/tt2374144.tags.json`
    - `evolution`: tagger no, rule yes (basis: action 3 NV create{engineering,evolution; disease} → WC,GF | not_applicable)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch5/main/tags_adj/tagadj-b06/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch5/main/tags_adj/tagadj-b06/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
