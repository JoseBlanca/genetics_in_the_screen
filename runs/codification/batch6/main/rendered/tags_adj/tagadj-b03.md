You are tags adjudicator tagadj-b03 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0289830 — Taken — dossier `works/dossiers/tt0289830.md`; enrichment `works/dossiers/tt0289830.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b20-c1/tt0289830.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b12-c1/tt0289830.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 VS use{selection; ability} → RK,AB | know,shape_heredity; action 3 JO create{natural_reproduction,selection; ability,behaviour} → JA,SA | shape_heredity; action 4 VS create{not_stated; ability} → LA,LE,ND | shape_heredity; action 5 VS use{selection; ability} → JK | know,shape_heredity; action 21 VS use{selection; ability} → CH,LI,JK | shape_heredity; action 25 VS create{selection; ability,behaviour} → AL,LI,CH | shape_heredity,enhance; action 1 VS use{selection; ability} → RK,AB | know,shape_heredity (selection for a population))
    - `human_enhancement`: tagger no, rule yes (basis: action 25 VS create{selection; ability,behaviour} → AL,LI,CH | shape_heredity,enhance)
    - `hereditary_disease`: tagger yes, rule no (basis: no action with trait disease, no disease_variant participant)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 11 OC confine{none; ability} → JK | acquire (by_heredity); action 33 MC+CW confine{none; ability} → AL | acquire,know (by_heredity); action 41 MC confine{none; ability} → AL,LI | acquire,know (by_heredity))
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0321473 — Blueprint — dossier `works/dossiers/tt0321473.md`; enrichment `works/dossiers/tt0321473.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b06-c1/tt0321473.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b03-c1/tt0321473.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 5 FI use{none; whole_genome} → SI | know: subject SI, consent no_one)
- tt0326441 — Yesterday — dossier `works/dossiers/tt0326441.md`; enrichment `works/dossiers/tt0326441.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b06-c1/tt0326441.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b03-c1/tt0326441.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 3 NO+RS+GP modify{not_stated; behaviour} → GO,KD | weapon,shape_heredity)
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'what made Goliath a killer: altered genes or abuse')
    - `dna_identification`: tagger yes, rule no (basis: no molecular test of identity, ancestry or kinship)
- tt0340285 — Father's Affair — dossier `works/dossiers/tt0340285.md`; enrichment `works/dossiers/tt0340285.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b07-c1/tt0340285.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b04-c1/tt0340285.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 1 none modify{spontaneous; disease,fertility} → AR | not_applicable; participant AR variant_origin new_mutation)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'do shared genes or the years as father and son make Bo his son, to be loved')
    - `hereditary_disease`: tagger no, rule yes (basis: action 4 DR discover{molecular_test; disease,fertility} → AR,KI | know; action 5 DR reveal{molecular_test; disease,fertility} → AR,KI | inform; participant AR genetic_status disease_variant)
    - `predictive_testing`: tagger no, rule yes (basis: action 4 DR discover{molecular_test; disease,fertility} → AR,KI | know; action 5 DR reveal{molecular_test; disease,fertility} → AR,KI | inform)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 6 AR reject{none; kinship} → BO | not_stated (by_heredity))
- tt0386741 — Renaissance — dossier `works/dossiers/tt0386741.md`; enrichment `works/dossiers/tt0386741.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b08-c1/tt0386741.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b04-c1/tt0386741.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
- tt0391908 — Dark Waters — dossier `works/dossiers/tt0391908.md`; enrichment `works/dossiers/tt0391908.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b07-c1/tt0391908.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b04-c1/tt0391908.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 12 QF halt{selection,engineering; behaviour,ability} → PR,NV | not_stated (selection for a population))
- tt0419706 — Doom — dossier `works/dossiers/tt0419706.md`; enrichment `works/dossiers/tt0419706.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b07-c1/tt0419706.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b04-c1/tt0419706.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `nature_nurture`: tagger yes, rule no (basis: no AC-H1 entry setting two forces against each other)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 MA modify{engineering; ability,disease,intelligence} → MA | enhance)
    - `gene_therapy`: tagger no, rule yes (basis: action 15 SG modify{biologic; ability,behaviour} → RE | heal)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt0429422 — ReGenesis — dossier `works/dossiers/tt0429422.md`; enrichment `works/dossiers/tt0429422.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b21-c1/tt0429422.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b13-c1/tt0429422.tags.json`
    - `genetic_discrimination`: tagger yes, rule no (basis: no barring act by heredity on a person)
- tt0434409 — V for Vendetta — dossier `works/dossiers/tt0434409.md`; enrichment `works/dossiers/tt0434409.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b07-c1/tt0434409.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b04-c1/tt0434409.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `dystopia`: tagger yes, rule no (basis: time near_future; regime clandestine; access imposed)
- tt0452718 — Surface — dossier `works/dossiers/tt0452718.md`; enrichment `works/dossiers/tt0452718.enrichment.md`; facts `runs/codification/batch6/main/facts/facts-b22-c1/tt0452718.facts.json`; tagger `runs/codification/batch6/main/tags/tags-b14-c1/tt0452718.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 16 NM modify{unexplained; ability} → MI | not_applicable (genome changed with no design))
    - `hereditary_disease`: tagger no, rule yes (basis: participant MO genetic_status disease_variant)
    - `dna_identification`: tagger no, rule yes (basis: action 10 CP+LA discover{molecular_test; ancestry} → CR,KO | identify)
    - `human_experimentation`: tagger no, rule yes (basis: action 18 BL use{not_applicable; none} → NM,MI | know: subject MI, consent not_applicable, harmed)
    - `animal_experimentation`: tagger no, rule yes (basis: action 18 BL use{not_applicable; none} → NM,MI | know: subject NM, consent no_one, harmed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch6/main/tags_adj/tagadj-b03/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch6/main/tags_adj/tagadj-b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
