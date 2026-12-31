You are tags adjudicator tagadj-b04 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0444723 — Blue Demon — dossier `works/dossiers/tt0444723.md`; enrichment `works/dossiers/tt0444723.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b09-c1/tt0444723.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b05-c1/tt0444723.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 2 MA+NA use{not_applicable; none} → SH,RD | protect,control: subject SH, consent no_one; action 2 MA+NA use{not_applicable; none} → SH,RD | protect,control: subject RD, consent no_one)
- tt0486761 — Leroy & Stitch — dossier `works/dossiers/tt0486761.md`; enrichment `works/dossiers/tt0486761.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b09-c1/tt0486761.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b05-c1/tt0486761.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'experiments made evil can be turned good')
- tt0487928 — Dante 01 — dossier `works/dossiers/tt0487928.md`; enrichment `works/dossiers/tt0487928.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b10-c1/tt0487928.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b05-c1/tt0487928.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'is the criminal mind in the DNA, to be patched there?')
    - `gene_therapy`: tagger yes, rule no (basis: no modify or care by engineering or biologic with purpose heal)
- tt0490240 — Warriors of Terra — dossier `works/dossiers/tt0490240.md`; enrichment `works/dossiers/tt0490240.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b10-c1/tt0490240.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b05-c1/tt0490240.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 WO+CP use{engineering,biologic; disease} → MA,TC | know,heal; action 3 WO modify{engineering,biologic; disease,ability} → MA | heal)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 4 CP confine{none; ability} → MA | know,contain (by_heredity))
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe VE (the weakened Ebola strain carrying the spliced sequences): action 1 WO create{engineering; disease,ability} → VE | heal)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
- tt0502907 — Episode #2.1 — dossier `works/dossiers/tt0502907.md`; enrichment `works/dossiers/tt0502907.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b09-c1/tt0502907.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b05-c1/tt0502907.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 2 LC halt{cloning; disease} → PJ,SI | contain)
- tt0519112 — The DNA Story — dossier `works/dossiers/tt0519112.md`; enrichment `works/dossiers/tt0519112.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b02-c1/tt0519112.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b01-c1/tt0519112.tags.json`
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt0527925 — Payload — dossier `works/dossiers/tt0527925.md`; enrichment `works/dossiers/tt0527925.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b02-c1/tt0527925.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b01-c1/tt0527925.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 LI+SC create{engineering; disease} → EN | protect,heal; action 5 RG halt{engineering; disease} → EN,SC | preserve)
- tt0584450 — Teenage Mutant Leela's Hurdles — dossier `works/dossiers/tt0584450.md`; enrichment `works/dossiers/tt0584450.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b08-c1/tt0584450.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b04-c1/tt0584450.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 1 HE care{not_applicable; none} → FW | enhance)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
    - `human_experimentation`: tagger no, rule yes (basis: action 6 FW care{biologic; lifespan} → CR,FW | heal: subject CR, consent not_stated, harmed; action 6 FW care{biologic; lifespan} → CR,FW | heal: subject FW, consent agreed, harmed)
- tt0644550 — Baby Grobags — dossier `works/dossiers/tt0644550.md`; enrichment `works/dossiers/tt0644550.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b03-c1/tt0644550.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b02-c1/tt0644550.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 2 OV+CF create{cloning,assisted_reproduction,selection; intelligence} → PB,DO | replicate,spectacle (selection for a population))
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 OV+CF create{assisted_reproduction,selection,molecular_test; disease,sex} → HB,HE | reproduce)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0667830 — The Chameleon — dossier `works/dossiers/tt0667830.md`; enrichment `works/dossiers/tt0667830.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b01-c1/tt0667830.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b01-c1/tt0667830.tags.json`
    - `nature_nurture`: tagger yes, rule no (basis: no AC-H1 entry setting two forces against each other)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 9 MA reject{none; identity} → HM | not_stated (by_heredity))
    - `animal_experimentation`: tagger no, rule yes (basis: action 1 TI modify{engineering; ability,appearance} → MK | know,enhance: subject MK, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch5/main/tags_adj/tagadj-b04/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch5/main/tags_adj/tagadj-b04/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
