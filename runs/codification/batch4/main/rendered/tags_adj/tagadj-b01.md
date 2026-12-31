You are tags adjudicator tagadj-b01 in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). A tagger has tagged each work below. For some tags, a rule read off the work's fact coding and conflict entries gives a different value: those tags are listed with each work, with the tagger's value, the rule's value and the rule's basis. Decide each listed tag by your own judgement; the other tags keep the tagger's value.

**Read, and read only:**
1. `docs/agent_docs/sheets/B/tags.md` (the tag definitions: read it in full first) and `docs/agent_docs/sheets/B/tags_format.md` (the file format);
2. for each work, the files listed with it: the dossier, the enrichment file (evidence like the dossier; where it corrects the dossier, follow it), the fact coding and the tagger's file. For a series, the episode dossiers in `works/dossiers/episodes/` that the enrichment file's table lists, when a tag turns on an episode.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `source_data/`, not `docs/theory/`, not `docs/rulings.md`, not `docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/`, nothing in `runs/` outside your own folder and the files listed below. Do not search the web or download anything.

**Your works (10), with the tags to decide:**
- tt0060672 — Mars Needs Women — dossier `works/dossiers/tt0060672.md`; enrichment `works/dossiers/tt0060672.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b01-c1/tt0060672.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b01-c1/tt0060672.tags.json`
    - `mutants`: tagger no, rule yes (basis: action 1 none modify{spontaneous; sex,fertility} → MT | not_applicable)
- tt0063465 — Project X — dossier `works/dossiers/tt0063465.md`; enrichment `works/dossiers/tt0063465.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b01-c1/tt0063465.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b01-c1/tt0063465.tags.json`
    - `eugenics`: tagger no, rule yes (basis: action 1 SI create{not_stated; sex} → MB | shape_heredity)
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
- tt0069795 — Blackenstein — dossier `works/dossiers/tt0069795.md`; enrichment `works/dossiers/tt0069795.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b02-c1/tt0069795.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b01-c1/tt0069795.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `human_enhancement`: tagger no, rule yes (basis: action 2 ST modify{biologic; lifespan,appearance} → EL | enhance)
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `evolution`: tagger no, rule yes (basis: action 4 ST modify{biologic,evolution; appearance,ancestry} → BR | heal; action 8 MA modify{biologic,evolution; appearance,behaviour,intelligence,ancestry} → ED | punish)
    - `human_experimentation`: tagger no, rule yes (basis: action 2 ST modify{biologic; lifespan,appearance} → EL | enhance: subject EL, consent not_stated; action 3 ST care{biologic; ability} → BR | heal: subject BR, consent not_stated; action 4 ST modify{biologic,evolution; appearance,ancestry} → BR | heal: subject BR, consent not_stated, harmed; action 16 WI modify{biologic; appearance,behaviour,intelligence} → ED | heal: subject ED, consent no_one)
- tt0070222 — Invasion of the Bee Girls — dossier `works/dossiers/tt0070222.md`; enrichment `works/dossiers/tt0070222.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b02-c1/tt0070222.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b01-c1/tt0070222.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0071336 — The Clones — dossier `works/dossiers/tt0071336.md`; enrichment `works/dossiers/tt0071336.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b02-c1/tt0071336.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b01-c1/tt0071336.tags.json`
    - `genetic_engineering`: tagger no, rule yes (basis: action 2 SW create{cloning,engineering; whole_genome,behaviour,intelligence,appearance} → C1,AP | replicate,labour,weapon; action 3 SW create{cloning,engineering; whole_genome,behaviour,intelligence,appearance} → OC,SO | replicate,labour,weapon; action 9 SW create{cloning,engineering; whole_genome,behaviour,intelligence,appearance} → C2,AP | replicate,labour,weapon; action 17 AP+C1 halt{cloning,engineering; whole_genome,behaviour,intelligence,appearance} → PJ | protect)
    - `human_enhancement`: tagger no, rule yes (basis: action 2 SW create{cloning,engineering; whole_genome,behaviour,intelligence,appearance} → C1,AP | replicate,labour,weapon (super-soldier); action 3 SW create{cloning,engineering; whole_genome,behaviour,intelligence,appearance} → OC,SO | replicate,labour,weapon (super-soldier); action 9 SW create{cloning,engineering; whole_genome,behaviour,intelligence,appearance} → C2,AP | replicate,labour,weapon (super-soldier))
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0075620 — The Bees — dossier `works/dossiers/tt0075620.md`; enrichment `works/dossiers/tt0075620.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b02-c1/tt0075620.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b01-c1/tt0075620.tags.json`
    - `animal_experimentation`: tagger no, rule yes (basis: action 9 NO modify{mutagenesis; behaviour} → KB | know,protect: subject KB, consent no_one)
- tt0076190 — The Incredible Hulk — dossier `works/dossiers/tt0076190.md`; enrichment `works/dossiers/tt0076190.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b02-c1/tt0076190.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b01-c1/tt0076190.tags.json`
    - `nature_nurture`: tagger no, rule yes (basis: AC-H1 'can the altered DNA make David a killer, or does his character hold?')
    - `predictive_testing`: tagger no, rule yes (basis: action 2 DA+EL discover{molecular_test; ability} → KD,SU | know; action 3 EL+DA discover{molecular_test; ability} → KD,DA | know; action 7 EL+DA discover{molecular_test,inference; origin,ability} → KC,DA | know)
    - `human_experimentation`: tagger no, rule yes (basis: action 5 DA modify{mutagenesis; ability,appearance,behaviour} → DA | know,enhance: subject DA, consent agreed, harmed)
- tt0078062 — Parts: The Clonus Horror — dossier `works/dossiers/tt0078062.md`; enrichment `works/dossiers/tt0078062.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b03-c1/tt0078062.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b02-c1/tt0078062.tags.json`
    - `human_experimentation`: tagger yes, rule no (basis: no research act on a person without valid consent or with harm)
- tt0084684 — Silent Rage — dossier `works/dossiers/tt0084684.md`; enrichment `works/dossiers/tt0084684.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b04-c1/tt0084684.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b02-c1/tt0084684.tags.json`
    - `genetic_engineering`: tagger yes, rule no (basis: no action with technique engineering)
    - `gene_therapy`: tagger no, rule yes (basis: action 5 SP+VA modify{biologic; ability,whole_genome} → JK | enhance,heal,know)
- tt0084745 — Swamp Thing — dossier `works/dossiers/tt0084745.md`; enrichment `works/dossiers/tt0084745.enrichment.md`; facts `runs/codification/batch4/main/facts/facts-b04-c1/tt0084745.facts.json`; tagger `runs/codification/batch4/main/tags/tags-b02-c1/tt0084745.tags.json`
    - `mutants`: tagger yes, rule no (basis: no mutagenesis, spontaneous mutation, undesigned modify or new mutation)
    - `genetic_discrimination`: tagger no, rule yes (basis: action 14 AR confine{none; ability} → AH,BR,AC | acquire,control (by_heredity))

**How to decide:** for each listed tag, `yes` or `no` by the tag's definition in `tags.md` and what the story shows. The rule is a guideline: it can be wrong either way (a cure serum counted as gene therapy; a mutation the story talks about but the facts never show as an act). The tagger read the dossier but not the facts. Follow neither against the story.

**Write**, in `runs/codification/batch4/main/tags_adj/tagadj-b01/` only:
- one `<imdb_id>.tags.json` per work: the tagger's file with your decisions applied (every tag once, one evidence line per `yes`, `doubts`), plus a top-level list `settled`: one record per listed tag, `{"tag", "value", "rule": "<rule value>", "hand": "<tagger value>", "reason": "<one sentence from the story>"}`. Check that each file parses.
- `feedback.md`: by tag, how often you kept the rule and how often the tagger; definitions that were hard to apply (under 300 words).

Helper files only in `runs/codification/batch4/main/tags_adj/tagadj-b01/scratch/`. Edit no file outside your folder. Never commit.

**Final message:** in under 150 words: tags decided per work, rule kept / tagger kept, the files you wrote.
