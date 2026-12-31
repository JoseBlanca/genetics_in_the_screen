You are tags adjudicator tagadj-b04 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0390708 — Geneshaft — dossier `works/dossiers/tt0390708.md`; enrichment `works/dossiers/tt0390708.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b23-c1/tt0390708.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b15-c1/tt0390708.tags.json`
    - `predictive_testing`: tagger yes, rule no (basis: no molecular test of a trait or risk, no embryo or gamete selection)
- tt0439533 — Dead Leaves — dossier `works/dossiers/tt0439533.md`; enrichment `works/dossiers/tt0439533.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b09-c1/tt0439533.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b05-c1/tt0439533.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: context social_axis minority_allegory)
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime clandestine; access imposed)
- tt0460745 — Chaos Theory — dossier `works/dossiers/tt0460745.md`; enrichment `works/dossiers/tt0460745.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b10-c1/tt0460745.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b05-c1/tt0460745.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'whether blood or raising makes Frank Jesse's father')
    - `hereditary_disease`: tagger no, rule yes (basis: action 1 not_stated transmit{natural_reproduction; disease,fertility} → FR | not_applicable; participant FR genetic_status disease_variant)
    - `dna_identification`: tagger yes, rule no (basis: no molecular test of identity, ancestry or kinship)
- tt0471589 — Black Jack: Two Doctors in Black — dossier `works/dossiers/tt0471589.md`; enrichment `works/dossiers/tt0471589.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b10-c1/tt0471589.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b05-c1/tt0471589.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 1 CO modify{mutagenesis; not_stated} → IS | not_stated)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0480489 — Elfen Lied — dossier `works/dossiers/tt0480489.md`; enrichment `works/dossiers/tt0480489.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b24-c1/tt0480489.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b16-c1/tt0480489.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: participant FT genetic_status disease_variant)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0497532 — Bagi, the Monster of Mighty Nature — dossier `works/dossiers/tt0497532.md`; enrichment `works/dossiers/tt0497532.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b04-c1/tt0497532.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b02-c1/tt0497532.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 12 YI reject{none; whole_genome} → BA,RI | not_stated (by_heredity))
    - `animal_experimentation`: tagger yes, rule no (basis: no research act on an animal without valid consent or with harm)
    - `dystopia`: tagger yes, rule no (basis: time contemporary; regime clandestine; access imposed)
- tt0553474 — The Silent Killer — dossier `works/dossiers/tt0553474.md`; enrichment `works/dossiers/tt0553474.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b03-c1/tt0553474.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b02-c1/tt0553474.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 10 PB prevent{none; disease} → FC,PB,BO | protect)
- tt0636177 — Unnatural Selection — dossier `works/dossiers/tt0636177.md`; enrichment `works/dossiers/tt0636177.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b08-c1/tt0636177.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b04-c1/tt0636177.tags.json`
    - `hereditary_disease`: tagger no, rule yes (basis: participant DD genetic_status disease_variant)
- tt0638731 — Kill Zone — dossier `works/dossiers/tt0638731.md`; enrichment `works/dossiers/tt0638731.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b05-c1/tt0638731.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b03-c1/tt0638731.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
- tt0649365 — TOD-5 — dossier `works/dossiers/tt0649365.md`; enrichment `works/dossiers/tt0649365.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b01-c1/tt0649365.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b01-c1/tt0649365.tags.json`
    - `human_experimentation`: tagger no, rule yes (basis: action 8 AL use{none; disease} → HL | know: subject HL, consent no_one)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch4/main/tags_adj/tagadj-b04/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch4/main/tags_adj/tagadj-b04/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
