You are tags adjudicator tagadj-b03 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0160979 — Birdy the Mighty — dossier `works/dossiers/tt0160979.md`; enrichment `works/dossiers/tt0160979.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b20-c1/tt0160979.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b12-c1/tt0160979.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `dna_identification`: tagger no, rule yes (basis: action 20 PO discover{molecular_test; identity} → HI,KB | identify)
- tt0172086 — A come Andromeda — dossier `works/dossiers/tt0172086.md`; enrichment `works/dossiers/tt0172086.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b18-c1/tt0172086.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b10-c1/tt0172086.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether Andromeda is only what the machine designed her to be')
- tt0228786 — The Crimson Rivers — dossier `works/dossiers/tt0228786.md`; enrichment `works/dossiers/tt0228786.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b08-c1/tt0228786.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b04-c1/tt0228786.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 1 FAC create{natural_reproduction,selection; intelligence,disease} → UB | shape_heredity,enhance)
- tt0239641 — Mimic 2 — dossier `works/dossiers/tt0239641.md`; enrichment `works/dossiers/tt0239641.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b08-c1/tt0239641.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b04-c1/tt0239641.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
- tt0261463 — Ceres, Celestial Legend — dossier `works/dossiers/tt0261463.md`; enrichment `works/dossiers/tt0261463.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b21-c1/tt0261463.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b13-c1/tt0261463.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'selected genes and instinct, or love and the heart, make people what they are')
- tt0348124 — Stitch! The Movie — dossier `works/dossiers/tt0348124.md`; enrichment `works/dossiers/tt0348124.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b08-c1/tt0348124.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b04-c1/tt0348124.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
- tt0374407 — Mobile Suit Gundam SEED — dossier `works/dossiers/tt0374407.md`; enrichment `works/dossiers/tt0374407.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b23-c1/tt0374407.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b15-c1/tt0374407.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: action 3 PA create{engineering; ability,intelligence,appearance,disease} → CO | enhance)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
    - `dystopia`: tagger no, rule yes (basis: time far_future; regime normalised, access unequal)
- tt0374454 — The SoulTaker — dossier `works/dossiers/tt0374454.md`; enrichment `works/dossiers/tt0374454.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b22-c1/tt0374454.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b14-c1/tt0374454.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 6 AL+DA create{selection,natural_reproduction,engineering; sex,ability,ancestry} → RU,KY,TS,RV | replicate,reproduce,shape_heredity)
    - `cloning`: tagger no, rule yes (basis: action 11 RU create{cloning,unexplained; identity,whole_genome} → FL | not_applicable)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `hereditary_disease`: tagger no, rule yes (basis: action 5 PT transmit{natural_reproduction; disease} → DS | not_applicable; participant DS genetic_status disease_variant)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 15 YU+KI confine{none; identity} → FL | acquire,identify (by_heredity); context social_axis minority_allegory)
- tt0389912 — Deep Evil — dossier `works/dossiers/tt0389912.md`; enrichment `works/dossiers/tt0389912.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b09-c1/tt0389912.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b05-c1/tt0389912.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 18 GV confine{not_applicable; none} → SU | not_stated (by_heredity))
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt0402022 — Æon Flux — dossier `works/dossiers/tt0402022.md`; enrichment `works/dossiers/tt0402022.enrichment.md`; facts `runs/codification/batch3/main/facts/facts-b09-c1/tt0402022.facts.json`; tagger `runs/codification/batch3/main/tags/tags-b05-c1/tt0402022.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 3 OR prevent{none; identity} → AE | control)
    - `mutants`: tagger no, rule yes (basis: action 8 none modify{spontaneous; fertility} → PW | not_applicable)
    - `donor_conception`: tagger no, rule yes (basis: action 2 OG+KE create{cloning,assisted_reproduction; whole_genome} → CI,HU,MC | reproduce,preserve (third-party source HU); action 5 KE create{cloning,assisted_reproduction; identity,whole_genome} → AE,KA,MC | replicate (third-party source KA))
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime clandestine; access imposed)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch3/main/tags_adj/tagadj-b03/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch3/main/tags_adj/tagadj-b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
