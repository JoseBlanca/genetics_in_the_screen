You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0065619 — Deadline — dossier `works/dossiers/tt0065619.md`; enrichment `works/dossiers/tt0065619.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b01-c1/tt0065619.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b01-c1/tt0065619.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0072844 — Darktown Strutters — dossier `works/dossiers/tt0072844.md`; enrichment `works/dossiers/tt0072844.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b01-c1/tt0072844.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b01-c1/tt0072844.tags.json`
    - `donor_conception`: tagger no, rule yes (basis: action 2 SC+FO create{cloning,assisted_reproduction; whole_genome} → CL,DN,MO,LX | replicate,control (third-party source DN))
- tt0075931 — Demon Seed — dossier `works/dossiers/tt0075931.md`; enrichment `works/dossiers/tt0075931.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b01-c1/tt0075931.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b01-c1/tt0075931.tags.json`
    - `donor_conception`: tagger no, rule yes (basis: action 7 PV create{engineering,cloning,assisted_reproduction; whole_genome,identity} → CH,SU,DA | reproduce,mastery (third-party source SU); action 7 PV create{engineering,cloning,assisted_reproduction; whole_genome,identity} → CH,SU,DA | reproduce,mastery (third-party source DA))
- tt0080904 — Humanoids from the Deep — dossier `works/dossiers/tt0080904.md`; enrichment `works/dossiers/tt0080904.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b02-c1/tt0080904.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b01-c1/tt0080904.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `animal_experimentation`: tagger no, rule yes (basis: action 1 DR modify{engineering; appearance} → FR | know,enhance: subject FR, consent no_one; action 2 DR modify{engineering; appearance} → SA | enhance,food: subject SA, consent no_one)
- tt0098193 — The Return of Swamp Thing — dossier `works/dossiers/tt0098193.md`; enrichment `works/dossiers/tt0098193.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b03-c1/tt0098193.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b02-c1/tt0098193.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `predictive_testing`: tagger no, rule yes (basis: action 8 AR discover{molecular_test; lifespan} → KG,AB | know,acquire)
- tt0099387 — The Death of the Incredible Hulk — dossier `works/dossiers/tt0099387.md`; enrichment `works/dossiers/tt0099387.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b03-c1/tt0099387.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b02-c1/tt0099387.tags.json`
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'does Banner's altered nature make him a killer')
    - `hereditary_disease`: tagger no, rule yes (basis: action 7 GL halt{engineering; disease,ability} → PJ,PR | weapon)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 BN modify{mutagenesis; ability,behaviour} → BN | not_stated: subject BN, consent agreed, harmed)
- tt0101029 — Age Unknown — dossier `works/dossiers/tt0101029.md`; enrichment `works/dossiers/tt0101029.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b19-c1/tt0101029.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b11-c1/tt0101029.tags.json`
    - `predictive_testing`: tagger no, rule yes (basis: action 16 MO+HI+HO+HE+WI discover{molecular_test,inference; lifespan} → KN,RE,CL | know,heal)
    - `gene_therapy`: tagger no, rule yes (basis: action 20 WA care{biologic; lifespan} → JB | heal,know)
- tt0112159 — Neon Genesis Evangelion — dossier `works/dossiers/tt0112159.md`; enrichment `works/dossiers/tt0112159.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b20-c1/tt0112159.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b12-c1/tt0112159.tags.json`
    - `dna_identification`: tagger no, rule yes (basis: action 9 RA discover{molecular_test; ancestry} → KA4,A4 | know; action 10 RA reveal{molecular_test; ancestry} → KA4,MI | inform)
- tt0112319 — Alien Nation: Body and Soul — dossier `works/dossiers/tt0112319.md`; enrichment `works/dossiers/tt0112319.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b04-c1/tt0112319.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b02-c1/tt0112319.tags.json`
    - `eugenics`: tagger yes, rule no (basis: no shape_heredity, eugenic prevent or population selection on people)
    - `cloning`: tagger no, rule yes (basis: action 1 CB+TV create{cloning,unexplained; intelligence,ability} → GI,GN | enhance,labour,know; action 2 CB halt{cloning,unexplained; intelligence,ability} → PJ,TV | not_stated; action 3 TV use{cloning,unexplained; intelligence,ability} → GI,GN | know,enhance)
    - `human_enhancement`: tagger yes, rule no (basis: no enhancement of a person, no engineered super-soldier)
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0115123 — The Burning Zone — dossier `works/dossiers/tt0115123.md`; enrichment `works/dossiers/tt0115123.enrichment.md`; facts `runs/codification/batch5/main/facts/facts-b21-c1/tt0115123.facts.json`; tagger `runs/codification/batch5/main/tags/tags-b13-c1/tt0115123.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch5/main/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch5/main/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
