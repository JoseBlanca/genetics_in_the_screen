You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics, assisted reproduction, medicine, the mind and the care of animals (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `runs/shared/sheets/B/tags.md` (the tag definitions: read it in full first) and `runs/shared/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `runs/shared/run_b/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `docs/agent_docs/`, nothing in `runs/` outside your own folder, the sheets named above and the files this prompt names or lists. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0063465 — Project X — dossier `runs/shared/run_b/dossiers/tt0063465.md`; enrichment `runs/shared/run_b/dossiers/tt0063465.enrichment.md`; facts `runs/shared/run_b/facts/facts-b01-c1/tt0063465.facts.json`; tagger `runs/shared/run_b/tags/tags-b01-c1/tt0063465.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt0096425 — Watchers — dossier `runs/shared/run_b/dossiers/tt0096425.md`; enrichment `runs/shared/run_b/dossiers/tt0096425.enrichment.md`; facts `runs/shared/run_b/facts/facts-b01-c1/tt0096425.facts.json`; tagger `runs/shared/run_b/tags/tags-b01-c1/tt0096425.tags.json`
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0112173 — Space: Above and Beyond — dossier `runs/shared/run_b/dossiers/tt0112173.md`; enrichment `runs/shared/run_b/dossiers/tt0112173.enrichment.md`; facts `runs/shared/run_b/facts/facts-b04-c1/tt0112173.facts.json`; tagger `runs/shared/run_b/tags/tags-b03-c1/tt0112173.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether their making fixes the In Vitroes' character and loyalty')
    - `dna_identification`: tagger yes, rule no (basis: no molecular test of identity, ancestry or kinship)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0238552 — Replicant — dossier `runs/shared/run_b/dossiers/tt0238552.md`; enrichment `runs/shared/run_b/dossiers/tt0238552.enrichment.md`; facts `runs/shared/run_b/facts/facts-b01-c1/tt0238552.facts.json`; tagger `runs/shared/run_b/tags/tags-b01-c1/tt0238552.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
- tt0239496 — Jack Frost 2: Revenge of the Mutant Killer Snowman — dossier `runs/shared/run_b/dossiers/tt0239496.md`; enrichment `runs/shared/run_b/dossiers/tt0239496.enrichment.md`; facts `runs/shared/run_b/facts/facts-b01-c1/tt0239496.facts.json`; tagger `runs/shared/run_b/tags/tags-b01-c1/tt0239496.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 none modify{recombination; disease,ability} → JF,SM | not_applicable; action 14 SM damage{none; disease} → JF | protect; participant SM genetic_status disease_variant)
    - `human_experimentation`: tagger no, rule yes (basis: action 4 FB use{molecular_test; whole_genome} → JF | know: subject JF, consent no_one; action 5 FB modify{not_stated; ability} → JF | know: subject JF, consent no_one)
- tt0285331 — 24 — dossier `runs/shared/run_b/dossiers/tt0285331.md`; enrichment `runs/shared/run_b/dossiers/tt0285331.enrichment.md`; facts `runs/shared/run_b/facts/facts-b06-c1/tt0285331.facts.json`; tagger `runs/shared/run_b/tags/tags-b05-c1/tt0285331.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 4 UKR create{engineering; ability} → VIR | weapon; action 8 STAR+JUMA create{engineering; ability} → PRIO | weapon)
    - `human_enhancement`: tagger no, rule yes (basis: action 131 WELT care{not_applicable; none} → WPAL | enhance; action 133 WELT care{not_applicable; none} → WPAL | enhance)
    - `hereditary_disease`: tagger no, rule yes (basis: action 179 MACER care{biologic; disease} → JACK,KIM | heal)
    - `gene_therapy`: tagger no, rule yes (basis: action 162 JACK care{biologic; disease} → JACK | heal; action 179 MACER care{biologic; disease} → JACK,KIM | heal)
- tt0460745 — Chaos Theory — dossier `runs/shared/run_b/dossiers/tt0460745.md`; enrichment `runs/shared/run_b/dossiers/tt0460745.enrichment.md`; facts `runs/shared/run_b/facts/facts-b02-c1/tt0460745.facts.json`; tagger `runs/shared/run_b/tags/tags-b01-c1/tt0460745.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether blood or raising makes Frank Jesse's father')
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 not_stated transmit{natural_reproduction; disease,fertility} → FR | not_applicable; participant FR genetic_status disease_variant)
    - `dna_identification`: tagger yes, rule no (basis: no molecular test of identity, ancestry or kinship)
- tt0487928 — Dante 01 — dossier `runs/shared/run_b/dossiers/tt0487928.md`; enrichment `runs/shared/run_b/dossiers/tt0487928.enrichment.md`; facts `runs/shared/run_b/facts/facts-b02-c1/tt0487928.facts.json`; tagger `runs/shared/run_b/tags/tags-b01-c1/tt0487928.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 4 EL use{engineering; behaviour,disease} → IN,BU,CE | know,reform; action 5 EL modify{engineering; behaviour,disease} → IN,BU,CE | reform,know; action 10 AT halt{engineering; behaviour,disease} → TR,IN,EL | protect)
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
- tt0497532 — Bagi, the Monster of Mighty Nature — dossier `runs/shared/run_b/dossiers/tt0497532.md`; enrichment `runs/shared/run_b/dossiers/tt0497532.enrichment.md`; facts `runs/shared/run_b/facts/facts-b02-c1/tt0497532.facts.json`; tagger `runs/shared/run_b/tags/tags-b01-c1/tt0497532.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 15 YO create{engineering; ability} → RI,RB | weapon (super-soldier))
    - `genetic_discrimination`: tagger no, rule yes (basis: action 11 YO reject{none; whole_genome} → BG,RY | preserve (by_heredity))
    - `human_experimentation`: tagger no, rule yes (basis: action 12 CU use{none; whole_genome} → BG | know,preserve: subject BG, consent overridden, harmed)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime clandestine; access not_applicable)
- tt0827559 — Place of Angels — dossier `runs/shared/run_b/dossiers/tt0827559.md`; enrichment `runs/shared/run_b/dossiers/tt0827559.enrichment.md`; facts `runs/shared/run_b/facts/facts-b02-c1/tt0827559.facts.json`; tagger `runs/shared/run_b/tags/tags-b01-c1/tt0827559.tags.json`
    - a single episode: only what happens in it is coded; what its enrichment says under "The series" is context, not evidence
    - `cloning`: tagger no, rule yes (basis: action 4 MY create{cloning,unexplained; whole_genome} → CC,JC | replicate,weapon)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/shared/run_b/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/shared/run_b/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
