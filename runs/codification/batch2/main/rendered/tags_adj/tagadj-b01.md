You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0070423 — The Mutations — dossier `works/dossiers/tt0070423.md`; enrichment `works/dossiers/tt0070423.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b01-c1/tt0070423.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b01-c1/tt0070423.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 4 NO modify{engineering; whole_genome} → MU | mastery,enhance,know; action 8 NO modify{engineering; whole_genome} → TO | mastery,enhance,know)
    - `hereditary_disease`: tagger no, rule yes (basis: participant PF genetic_status disease_variant)
    - `engineered_pathogens`: tagger no, rule yes (basis: made microbe VI (the new virus meant for Lynch): action 6 NO create{mutagenesis; disease} → VI | heal,reward)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0075859 — The Clones of Bruce Lee — dossier `works/dossiers/tt0075859.md`; enrichment `works/dossiers/tt0075859.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b02-c1/tt0075859.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b01-c1/tt0075859.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0078404 — Tobi — dossier `works/dossiers/tt0078404.md`; enrichment `works/dossiers/tt0078404.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b02-c1/tt0078404.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b01-c1/tt0078404.tags.json`
    - `genetic_discrimination`: tagger no, rule yes (basis: action 12 CH reject{none; appearance} → TO | not_stated (by_heredity); context social_axis minority_allegory)
- tt0084935 — Yor, the Hunter from the Future — dossier `works/dossiers/tt0084935.md`; enrichment `works/dossiers/tt0084935.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b03-c1/tt0084935.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b02-c1/tt0084935.tags.json`
    - `dystopia`: tagger yes, rule no (basis: time far_future; regime exceptional; access imposed)
- tt0087182 — Dune — dossier `works/dossiers/tt0087182.md`; enrichment `works/dossiers/tt0087182.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b04-c1/tt0087182.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b02-c1/tt0087182.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 BG create{selection,natural_reproduction; ability,intelligence} → JE,BA | shape_heredity,control)
- tt0091343 — The Kindred — dossier `works/dossiers/tt0091343.md`; enrichment `works/dossiers/tt0091343.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b04-c1/tt0091343.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b02-c1/tt0091343.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 4 LL+HA modify{not_stated; not_stated} → MU | know,shape_heredity)
    - `evolution`: tagger yes, rule no (basis: no action with technique evolution)
- tt0093066 — G.I. Joe: The Movie — dossier `works/dossiers/tt0093066.md`; enrichment `works/dossiers/tt0093066.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b04-c1/tt0093066.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b03-c1/tt0093066.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `engineered_pathogens`: tagger yes, rule no (basis: no made microbe that harms or is made to harm)
    - `evolution`: tagger no, rule yes (basis: action 5 GO modify{contagion,evolution; whole_genome,appearance,intelligence} → CC | punish; action 7 GO+CL free{contagion,evolution; whole_genome,intelligence} → HU,SP | weapon)
- tt0096584 — First Born — dossier `works/dossiers/tt0096584.md`; enrichment `works/dossiers/tt0096584.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b16-c1/tt0096584.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b09-c1/tt0096584.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 FO create{assisted_reproduction,engineering; whole_genome,intelligence,behaviour} → GOR,MA,FO | mastery,shape_heredity,know)
    - `nature_nurture`: tagger yes, rule no (basis: no AC-H1 entry setting two forces against each other)
    - `hereditary_disease`: tagger no, rule yes (basis: action 24 FO conceal{none; disease,ancestry,kinship} → KN,GOR | contain)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0097368 — The Fly II — dossier `works/dossiers/tt0097368.md`; enrichment `works/dossiers/tt0097368.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b05-c1/tt0097368.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b03-c1/tt0097368.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `predictive_testing`: tagger no, rule yes (basis: action 4 SC discover{molecular_test; disease} → MA,KO,BA | know)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 16 BE+BA confine{none; none} → MA | know,acquire (by_heredity))
- tt0100904 — Watchers II — dossier `works/dossiers/tt0100904.md`; enrichment `works/dossiers/tt0100904.enrichment.md`; facts `runs/codification/batch2/main/facts/facts-b05-c1/tt0100904.facts.json`; tagger `runs/codification/batch2/main/tags/tags-b03-c1/tt0100904.tags.json`
    - `human_enhancement`: tagger no, rule yes (basis: action 1 MC create{engineering; intelligence,ability,behaviour} → EI,AE | weapon,enhance; action 1 MC create{engineering; intelligence,ability,behaviour} → EI,AE | weapon,enhance (super-soldier))

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch2/main/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch2/main/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
