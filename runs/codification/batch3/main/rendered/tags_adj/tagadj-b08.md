You are tags adjudicator tagadj-b08 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt32123395 — Altered — dossier `works/dossiers/tt32123395.md`; enrichment `works/dossiers/tt32123395.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b17-c1/tt32123395.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b09-c1/tt32123395.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 1 not_stated modify{mutagenesis; disease} → CN | not_applicable; participant CN variant_origin new_mutation)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt3421246 — Black & White: The Dawn of Justice — dossier `works/dossiers/tt3421246.md`; enrichment `works/dossiers/tt3421246.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b13-c1/tt3421246.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b07-c1/tt3421246.tags.json`
    - `evolution`: tagger no, rule yes (basis: action 6 LX modify{evolution; disease} → VR | weapon)
- tt3462880 — Wiener Dog Internationals — dossier `works/dossiers/tt3462880.md`; enrichment `works/dossiers/tt3462880.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b13-c1/tt3462880.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b07-c1/tt3462880.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'do a champion's genes make a champion')
- tt4343108 — Blood — dossier `works/dossiers/tt4343108.md`; enrichment `works/dossiers/tt4343108.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b29-c1/tt4343108.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b21-c1/tt4343108.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 15 JS+HW create{engineering; disease} → A16 | heal; action 16 JS+HW halt{engineering; disease} → A16 | not_stated; action 17 LJ+SH create{engineering; disease,lifespan} → VX | heal,enhance; action 31 HW create{engineering; disease} → A17 | heal)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Ji-sang's inborn thirst and strength against what he makes of himself')
    - `donor_conception`: tagger no, rule yes (basis: action 10 LJ create{assisted_reproduction; ability} → EM,IF | reproduce,know (third-party source IF))
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt5007434 — Breakdown Forest — dossier `works/dossiers/tt5007434.md`; enrichment `works/dossiers/tt5007434.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b15-c1/tt5007434.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b08-c1/tt5007434.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 8 SM confine{none; none} → SV | acquire (by_heredity))
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt5544224 — Flashburn — dossier `works/dossiers/tt5544224.md`; enrichment `works/dossiers/tt5544224.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b14-c1/tt5544224.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b07-c1/tt5544224.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 1 WE+KJ create{engineering; ability} → BA | heal,protect)
    - `mutants`: tagger no, rule yes (basis: action 2 EB+BA create{recombination,spontaneous; disease,behaviour} → FB | not_applicable)
- tt5605076 — Andover — dossier `works/dossiers/tt5605076.md`; enrichment `works/dossiers/tt5605076.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b14-c1/tt5605076.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b07-c1/tt5605076.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 2 AD+EM create{cloning,engineering; identity,whole_genome,lifespan} → CD,DW | replicate,bond; action 6 AD create{cloning,engineering; identity,whole_genome,lifespan} → CW,DW | replicate,bond; action 19 AD create{cloning,engineering; identity,whole_genome,lifespan} → CF,DW | replicate,bond)
- tt5957644 — Medusa — dossier `works/dossiers/tt5957644.md`; enrichment `works/dossiers/tt5957644.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b14-c1/tt5957644.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b07-c1/tt5957644.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 1 ZE+GU create{engineering; disease,ancestry} → VI | weapon,protect; action 3 LL+CA create{engineering; disease,ancestry} → VE | weapon; action 12 LN halt{engineering; disease,ancestry} → PJ,VE | protect)
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 HH+CA free{biologic; disease,ancestry} → VE,AP,MO | weapon; action 12 LN halt{engineering; disease,ancestry} → PJ,VE | protect; action 13 LL+CA free{biologic; disease,ancestry} → VE,AL | weapon)
- tt8128866 — Triassic World — dossier `works/dossiers/tt8128866.md`; enrichment `works/dossiers/tt8128866.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b14-c1/tt8128866.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b07-c1/tt8128866.tags.json`
    - `cloning`: tagger yes, rule no (basis: no action with technique cloning)
- tt8307814 — Alzur's Legacy — dossier `works/dossiers/tt8307814.md`; enrichment `works/dossiers/tt8307814.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b15-c1/tt8307814.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b08-c1/tt8307814.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch3/main/tags_adj/tagadj-b08/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch3/main/tags_adj/tagadj-b08/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
