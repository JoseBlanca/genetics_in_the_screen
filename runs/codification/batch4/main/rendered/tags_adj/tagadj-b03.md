You are tags adjudicator tagadj-b03 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0114746 — Twelve Monkeys — dossier `works/dossiers/tt0114746.md`; enrichment `works/dossiers/tt0114746.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b07-c1/tt0114746.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b04-c1/tt0114746.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime clandestine; access imposed)
- tt0138089 — The Sender — dossier `works/dossiers/tt0138089.md`; enrichment `works/dossiers/tt0138089.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b08-c1/tt0138089.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b04-c1/tt0138089.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 4 AN raise{upbringing; ability} → LI | enhance)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 7 MI+RO+LO confine{none; ability} → LI,DA | acquire,control (by_heredity))
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0142032 — Frank Herbert's Dune — dossier `works/dossiers/tt0142032.md`; enrichment `works/dossiers/tt0142032.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b20-c1/tt0142032.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b12-c1/tt0142032.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 BG create{selection,natural_reproduction; ability} → LN | shape_heredity,control; action 2 JM+BG create{selection,natural_reproduction; ability,ancestry} → JE,BH | shape_heredity; action 1 BG create{selection,natural_reproduction; ability} → LN | shape_heredity,control (selection for a population))
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'Paul, bred for a destiny: whether he or his mother can escape what the breeding made')
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime clandestine; access imposed)
- tt0146233 — Repligator — dossier `works/dossiers/tt0146233.md`; enrichment `works/dossiers/tt0146233.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b07-c1/tt0146233.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b04-c1/tt0146233.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 4 FI modify{engineering; sex,appearance,behaviour} → RE,MW,WE,HA,OL | control,enhance)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `gene_therapy`: tagger no, rule yes (basis: action 8 OL modify{engineering; whole_genome} → MW,SO | heal)
    - `evolution`: tagger no, rule yes (basis: action 5 not_stated modify{engineering,evolution; ancestry,appearance} → SO | not_stated)
- tt0213327 — Andromeda — dossier `works/dossiers/tt0213327.md`; enrichment `works/dossiers/tt0213327.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b21-c1/tt0213327.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b13-c1/tt0213327.tags.json`
    - `predictive_testing`: tagger yes, rule no (basis: no molecular test of a trait or risk, no embryo or gamete selection)
    - `evolution`: tagger no, rule yes (basis: action 98 RB transmit{natural_reproduction,evolution; behaviour,intelligence} → MV | not_applicable)
    - `human_experimentation`: tagger no, rule yes (basis: action 59 TC use{biologic; disease} → AL | know,weapon: subject AL, consent coerced, harmed)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime normalised; access universal)
- tt0224772 — Code Name Phoenix — dossier `works/dossiers/tt0224772.md`; enrichment `works/dossiers/tt0224772.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b08-c1/tt0224772.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b04-c1/tt0224772.tags.json`
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt0238552 — Replicant — dossier `works/dossiers/tt0238552.md`; enrichment `works/dossiers/tt0238552.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b09-c1/tt0238552.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b05-c1/tt0238552.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
- tt0260320 — Repli-Kate — dossier `works/dossiers/tt0260320.md`; enrichment `works/dossiers/tt0260320.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b09-c1/tt0260320.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b05-c1/tt0260320.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 8 JF confine{none; identity} → RK,KC | spectacle (by_heredity); social_axis: sex_gender)
- tt0285331 — 24 — dossier `works/dossiers/tt0285331.md`; enrichment `works/dossiers/tt0285331.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b22-c1/tt0285331.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b14-c1/tt0285331.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 1 UK create{engineering; disease} → CO | weapon; action 17 JB+CE halt{engineering; disease} → CA,CE | protect,contain; action 18 SS+SW create{engineering; disease} → PV | weapon,contain; action 27 TA halt{engineering; disease} → PV,SW | protect; action 31 not_stated halt{engineering; disease} → PV,WG | not_stated; action 32 TA+CB+LV use{engineering; disease} → JB | material,weapon)
    - `hereditary_disease`: tagger no, rule yes (basis: action 17 JB+CE halt{engineering; disease} → CA,CE | protect,contain; action 27 TA halt{engineering; disease} → PV,SW | protect; action 28 JB care{biologic; disease} → JB,KB | heal; action 31 not_stated halt{engineering; disease} → PV,WG | not_stated; action 32 TA+CB+LV use{engineering; disease} → JB | material,weapon; action 37 MC care{biologic; disease} → JB,KB | heal)
    - `gene_therapy`: tagger no, rule yes (basis: action 28 JB care{biologic; disease} → JB,KB | heal; action 37 MC care{biologic; disease} → JB,KB | heal)
- tt0286716 — Hulk — dossier `works/dossiers/tt0286716.md`; enrichment `works/dossiers/tt0286716.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b09-c1/tt0286716.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b05-c1/tt0286716.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether the son is damned to become what his father's blood made him')
    - `hereditary_disease`: tagger no, rule yes (basis: action 4 DB care{not_stated; disease} → BB | heal)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 15 RO confine{none; behaviour} → BB | contain,protect (by_heredity); action 19 RO confine{none; ability} → BB | contain (by_heredity))

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch4/main/tags_adj/tagadj-b03/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch4/main/tags_adj/tagadj-b03/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
